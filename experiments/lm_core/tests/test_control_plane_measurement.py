"""Focused adversarial controls for the Foundation gate observer."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import selectors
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
FULL_GATE_LABELS = [
    "program-strict", "program-views", "research-hypotheses",
    "research-backlog", "living-mind-status", "lean-build",
    "genviews-axiom", "foundation-tests", "living-mind-tests",
    "n2-regressions", "generated-diff", "cert-r0-value",
    "cert-clr-repulsion", "cert-alpha-readout", "cert-noise-band",
    "cert-bessel-ratios", "cert-lt03-decalibration",
    "cert-annealed-extinction", "cert-binding-verdict",
    "cert-edge-memory-instrument", "cert-edge-verdicts",
]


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

    def new_repository(self) -> Path:
        """Own intentional Git drift outside the enclosing review checkout."""
        repo = (self.new_temporary() / "repository").resolve()
        self.assertFalse(repo.is_relative_to(REPO.resolve()))
        # The observer authenticates audit-event introduction commits. Retain
        # that real history through read-only object alternates, but give the
        # fixture its own Git directory, index, and sparse working files.
        subprocess.run(
            ["git", "clone", "--shared", "--no-checkout", "-q", "--",
             str(REPO), str(repo)],
            check=True, capture_output=True,
        )
        git = [
            "git", "-C", str(repo),
            "-c", "core.hooksPath=/dev/null",
            "-c", "gc.auto=0",
        ]
        for command in (
            ["sparse-checkout", "set", "--no-cone",
             "/generated/registry.yaml",
             "/experiments/lm_core/reconciliation/control_plane_cost_baseline.json",
             "/experiments/lm_core/reconciliation/CONTROL_PLANE_INVARIANT_COST_AUDIT_2026-08-13.md",
             "/program/living_mind/work_registry.json",
             "/program/events/20260814T012514Z-LM-CORE-RIG-decision-f297e2844084.json",
             "/program/events/20260814T013455Z-LM-CORE-RIG-referee-0753d3406e7e.json",
             "/program/events/20260814T013940Z-LM-CORE-RIG-decision-905bb5df88d8.json"],
            ["checkout", "-q", "--detach", "HEAD"],
        ):
            subprocess.run([*git, *command], check=True, capture_output=True)
        self.assertTrue((repo / ".git").is_dir())
        return repo

    def synthetic_verify_run(
        self,
        *,
        with_source: bool = False,
        foundation_additions: tuple[str, ...] = (),
    ) -> tuple[object, dict[str, object]]:
        gate = load_gate_module()
        temporary = self.new_temporary()
        repo = temporary / "candidate"
        output = temporary / "telemetry"
        output.mkdir(mode=0o700)
        foundation_test_id = "test_foundationctl.SyntheticTests.test_one"
        foundation_test_ids = [foundation_test_id, *foundation_additions]
        living_mind_test_id = "test_synthetic.SyntheticTests.test_one"
        baseline_path = (
            repo
            / "experiments/lm_core/reconciliation/control_plane_cost_baseline.json"
        )
        baseline_path.parent.mkdir(parents=True)
        baseline_path.write_text(
            json.dumps(
                {
                    "authority": {
                        "registered_audit_and_measurement_baseline": {
                            "commit": "synthetic"
                        }
                    },
                    "measurement": {
                        "full_receipt": {
                            "tests": [{"test_id": foundation_test_id}]
                        },
                        "exact_summary": {"successful": False},
                        "stale_formal_map_test_failures": [{}, {}],
                    },
                },
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        subprocess.run(["git", "init", "-q", str(repo)], check=True)
        subprocess.run(
            ["git", "-C", str(repo), "config", "user.name", "Synthetic"],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(repo), "config", "user.email", "synthetic@example.invalid"],
            check=True,
        )
        subprocess.run(["git", "-C", str(repo), "add", "."], check=True)
        subprocess.run(
            ["git", "-C", str(repo), "commit", "-qm", "synthetic candidate"],
            check=True,
        )
        head = subprocess.check_output(
            ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
        ).strip()
        tree = subprocess.check_output(
            ["git", "-C", str(repo), "rev-parse", "HEAD^{tree}"], text=True
        ).strip()

        test_module = gate._load_test_measurement_module(PACKAGE)
        foundation_ids, foundation_baseline = test_module.baseline_manifest(repo)
        receipts: dict[str, Path] = {}
        event_paths: dict[str, Path] = {}
        reports: dict[str, Path] = {}
        test_events: dict[str, list[dict]] = {}

        def hashed_event(
            kind: str,
            run_id: str,
            label: str,
            test_id: str,
            pid: int,
            **payload,
        ) -> dict:
            return {
                "schema_version": 1,
                "kind": kind,
                "time_ns": 10,
                "monotonic_ns": 10,
                "pid": pid,
                "ppid": 1,
                "run_id_binding": gate._identity_digest(run_id),
                "gate_label_binding": gate._identity_digest(label),
                "test_id_binding": gate._identity_digest(test_id),
                **payload,
            }

        for sequence, label in enumerate(FULL_GATE_LABELS):
            clock = 1700000000000000000 + sequence
            observer_pid = 4000 + sequence
            root_pid = 5000 + sequence
            run_id = f"{clock}-{observer_pid}-{sequence:03d}-{label}"
            native = label in {
                "lean-build", "genviews-axiom", "research-hypotheses",
                "research-backlog", "generated-diff",
            }
            observations = (
                ["native_root_descendant_launches_unobservable"]
                if native else []
            )

            def raw_root(kind: str, child_pid: int | None, tick: int) -> dict:
                return {
                    "schema_version": 1,
                    "kind": kind,
                    "time_ns": tick,
                    "monotonic_ns": tick,
                    "pid": observer_pid,
                    "ppid": 1,
                    "run_id": run_id,
                    "gate_label": label,
                    "test_id": "__observer__",
                    "observer_owned": True,
                    "child_pid": child_pid,
                    "is_python": False,
                    "is_foundationctl": False,
                    "is_git": False,
                    "observation_blind_spots": observations,
                }

            events = [
                {
                    "schema_version": 1,
                    "kind": "observer_process",
                    "time_ns": 0,
                    "monotonic_ns": 0,
                    "pid": observer_pid,
                    "ppid": 1,
                    "run_id": run_id,
                    "gate_label": label,
                    "test_id": "__observer__",
                    "observer_owned": True,
                    "role": "telemetry_wrapper",
                },
                raw_root("measured_root_spawn_intent", None, 1),
                raw_root("measured_root_spawn", root_pid, 2),
            ]
            if label in {
                "program-strict", "program-views", "research-hypotheses",
                "research-backlog", "living-mind-status",
            }:
                events.append(
                    hashed_event(
                        "subprocess_spawn", run_id, label, "__unattributed__",
                        root_pid, is_python=False, is_foundationctl=False,
                        is_git=True,
                        observation_blind_spots=["opaque_cwd_not_inspected"],
                    )
                )
            suite: str | None = None
            test_ids: list[str] = []
            if label == "foundation-tests":
                suite = "foundation"
                test_ids = foundation_test_ids
            elif label == "living-mind-tests":
                suite = "living-mind"
                test_ids = [living_mind_test_id]
            if suite is not None:
                for test_id in test_ids:
                    events.extend(
                        [
                            hashed_event(
                                "subprocess_spawn", run_id, label, test_id,
                                root_pid, is_python=False,
                                is_foundationctl=False, is_git=True,
                                observation_blind_spots=[
                                    "opaque_cwd_not_inspected"
                                ],
                            ),
                            hashed_event(
                                "test_finished", run_id, label, test_id,
                                root_pid, safe_test_id=test_id,
                                status="success", wall_seconds=0.01,
                                cpu={"total_seconds": 0.01},
                            ),
                        ]
                    )
                if suite == "living-mind":
                    events.append(
                        hashed_event(
                            "subprocess_spawn", run_id, label,
                            "__unattributed__", root_pid, is_python=False,
                            is_foundationctl=False, is_git=True,
                            observation_blind_spots=["opaque_cwd_not_inspected"],
                        )
                    )
                events.append(
                    hashed_event(
                        "test_run_summary", run_id, label,
                        "__unattributed__", root_pid, suite=suite,
                        result_present=True, successful=True,
                        tests_run=len(test_ids), failures=0, errors=0,
                        skipped=0, expected_failures=0,
                        unexpected_successes=0,
                        timing_row_count=len(test_ids), running_row_count=0,
                        unknown_row_count=0, unsafe_test_id_count=0,
                        unpaired_outcome_count=0,
                        strict_wrapper_installed=suite == "foundation",
                        started_monotonic_ns=1,
                        finished_monotonic_ns=10_000_001,
                        cpu={"total_seconds": 0.01 * len(test_ids)},
                    )
                )
                test_events[suite] = events

            stem = f"gate-{sequence:03d}-{label}-{clock}-{observer_pid}"
            event_path = output / f"{stem}.events.ndjson"
            event_payload = b"".join(
                (json.dumps(event, sort_keys=True, separators=(",", ":")) + "\n").encode()
                for event in events
            )
            event_path.write_bytes(event_payload)
            event_path.chmod(0o600)
            accounting = gate.summarize_events(events)
            complete = accounting["instrumentation_blind_spot_count"] == 0
            accounting.update(
                {
                    "complete": complete,
                    "classified_counts_semantics": (
                        "exact_for_observed_process_tree"
                        if complete else "lower_bounds_with_explicit_unknowns"
                    ),
                    "coverage_note": gate.PROCESS_ACCOUNTING_COVERAGE_NOTE,
                    "observer_processes": {
                        "total": 1,
                        "counts": {"telemetry_wrapper": 1},
                        "excluded_from_measured_process_counts": True,
                    },
                }
            )
            per_test = {
                "accounting_complete": True if suite else None,
                "child_received_report_path": False,
                "expected": bool(suite),
                "written_by_parent": bool(suite),
            }
            receipt = {
                "schema_version": 1,
                "artifact_kind": "foundation-creditless-gate-telemetry",
                "run_id": run_id,
                "gate": {"label": label, "sequence": sequence},
                "command": {"argv_binding": {"exact": True}},
                "outcome": {
                    "exit_status": 0, "signal": None, "timed_out": False,
                    "child_streams_complete": True,
                },
                "instrumentation": {
                    "valid": True,
                    "per_test_report": per_test,
                    "spawn_event_transcript": {
                        "bytes": len(event_payload),
                        "sha256": hashlib.sha256(event_payload).hexdigest(),
                        "event_count": len(events), "parse_errors": [],
                        "read_error": False,
                        "path_identity_preserved": True,
                        "descriptor_identity_preserved": True,
                    },
                },
                "process_accounting": accounting,
                "repository": {
                    "clean_precondition_required": True,
                    "clean_precondition_met": True,
                    "head_identity": True, "tree_identity": True,
                    "tracked_status_identity": True,
                    "tracked_file_byte_identity": True,
                    "before": {"head": head, "tree": tree},
                    "after": {"head": head, "tree": tree},
                },
                "lmwork_0052_audit_binding": {
                    "completed_authority": {
                        "causal_checks": {"synthetic_exact_binding": True}
                    }
                },
            }
            receipt_path = output / f"{stem}.json"
            receipt_path.write_text(
                json.dumps(receipt, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )
            receipt_path.chmod(0o600)
            receipts[label] = receipt_path
            event_paths[label] = event_path

        for suite, filename, ids, baseline in (
            ("foundation", "foundation-tests.json", foundation_ids, foundation_baseline),
            ("living-mind", "living-mind-tests.json", None, None),
        ):
            report = test_module.build_attached_test_report(
                events=test_events[suite], suite_name=suite,
                root_pid=5000 + FULL_GATE_LABELS.index(f"{suite}-tests"),
                full_manifest=True, expected_foundation_ids=ids,
                foundation_baseline=baseline, transcript_parse_error_count=0,
            )
            report_path = output / filename
            report_path.write_text(
                json.dumps(report, indent=2, sort_keys=True) + "\n",
                encoding="utf-8",
            )
            report_path.chmod(0o600)
            reports[suite] = report_path

        argv = ["--output-dir", str(output), "--repo", str(repo)]
        for label in FULL_GATE_LABELS:
            argv.extend(("--expected-label", label))
        source: Path | None = None
        if with_source:
            source = temporary / "source-vault"
            source.mkdir(mode=0o700)
            for path in output.iterdir():
                shutil.copy2(path, source / path.name)
            rows = []
            total_bytes = 0
            for path in sorted(source.iterdir()):
                payload = path.read_bytes()
                digest = hashlib.sha256(payload).hexdigest()
                rows.append(f"{digest}  ./{path.name}\n".encode())
                total_bytes += len(payload)
            argv.extend(
                (
                    "--source-vault", str(source),
                    "--source-file-count", "44",
                    "--source-total-bytes", str(total_bytes),
                    "--source-manifest-sha256",
                    hashlib.sha256(b"".join(rows)).hexdigest(),
                )
            )
        return gate, {
            "output": output, "repo": repo, "argv": argv,
            "receipts": receipts, "events": event_paths, "reports": reports,
            "source": source,
        }

    def rewrite_synthetic_events(
        self, gate, fixture: dict[str, object], label: str, events: list[dict]
    ) -> None:
        event_path = fixture["events"][label]
        receipt_path = fixture["receipts"][label]
        payload = b"".join(
            (json.dumps(event, sort_keys=True, separators=(",", ":")) + "\n").encode()
            for event in events
        )
        event_path.write_bytes(payload)
        receipt = json.loads(receipt_path.read_text(encoding="utf-8"))
        transcript = receipt["instrumentation"]["spawn_event_transcript"]
        transcript.update(
            {
                "bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(),
                "event_count": len(events),
            }
        )
        accounting = gate.summarize_events(events)
        complete = accounting["instrumentation_blind_spot_count"] == 0
        accounting.update(
            {
                "complete": complete,
                "classified_counts_semantics": (
                    "exact_for_observed_process_tree"
                    if complete else "lower_bounds_with_explicit_unknowns"
                ),
                "coverage_note": gate.PROCESS_ACCOUNTING_COVERAGE_NOTE,
                "observer_processes": {
                    "total": 1,
                    "counts": {"telemetry_wrapper": 1},
                    "excluded_from_measured_process_counts": True,
                },
            }
        )
        receipt["process_accounting"] = accounting
        receipt_path.write_text(
            json.dumps(receipt, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    def gate_argv(
        self,
        temporary: Path,
        command: list[str],
        *,
        label: str = "fixture-pass",
        heartbeat: float = 0.05,
        timeout: float | None = None,
        repo: Path = REPO,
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
            str(repo),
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
        repo: Path = REPO,
    ) -> tuple[subprocess.CompletedProcess[bytes], dict, Path]:
        temporary = self.new_temporary()
        argv = self.gate_argv(
            temporary,
            command,
            label=label,
            heartbeat=heartbeat,
            timeout=timeout,
            repo=repo,
        )
        completed = subprocess.run(
            argv,
            cwd=repo,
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
        repo: Path = REPO,
    ) -> tuple[subprocess.CompletedProcess[bytes], dict, Path]:
        return self.run_command(
            [str(PYTHON), "-c", code, *extra_argv],
            label=label,
            heartbeat=heartbeat,
            timeout=timeout,
            env=env,
            repo=repo,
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
            "import os,sys;"
            f"os.write(1,{stdout!r});os.write(2,{stderr!r});"
            "sys.exit(0 if os.read(0,1)==b'x' else 17)"
        )
        temporary = self.new_temporary()
        argv = self.gate_argv(
            temporary, [str(PYTHON), "-c", code], label="fixture-binary"
        )
        # Keep the child alive until two frames are actually observed. A fixed
        # sleep cannot guarantee how often the observer is scheduled or how
        # long its synchronous RSS samples take. The bound is a failure guard,
        # not a substitute for observing both heartbeats.
        deadline = time.monotonic() + 10.0
        proc = subprocess.Popen(
            argv, cwd=REPO, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, start_new_session=True,
        )
        streams = {"stdout": bytearray(), "stderr": bytearray()}
        released = False
        finished = False
        try:
            with selectors.DefaultSelector() as selector:
                for name in streams:
                    pipe = getattr(proc, name)
                    self.assertIsNotNone(pipe)
                    os.set_blocking(pipe.fileno(), False)
                    selector.register(pipe, selectors.EVENT_READ, name)
                while selector.get_map() or proc.poll() is None:
                    remaining = deadline - time.monotonic()
                    self.assertGreater(remaining, 0, "heartbeat fixture timed out")
                    for key, _ in selector.select(min(0.05, remaining)):
                        try:
                            block = os.read(key.fd, 65536)
                        except (BlockingIOError, InterruptedError):
                            continue
                        if not block:
                            selector.unregister(key.fileobj)
                            continue
                        streams[key.data].extend(block)
                        self.assertLessEqual(
                            sum(map(len, streams.values())), 1024 * 1024,
                            "heartbeat fixture output exceeded its bound",
                        )
                    if not released and len(FRAME.findall(streams["stderr"])) >= 2:
                        self.assertIsNotNone(proc.stdin)
                        proc.stdin.write(b"x")
                        proc.stdin.flush()
                        proc.stdin.close()
                        released = True
            self.assertTrue(released, "fixture exited before two heartbeat frames")
            completed = subprocess.CompletedProcess(
                argv, proc.wait(timeout=1), bytes(streams["stdout"]),
                bytes(streams["stderr"]),
            )
            finished = True
        finally:
            if not finished:
                # The fixture owns this new process group; failure must not
                # leave the stdin-blocked child or its observer behind.
                try:
                    os.killpg(proc.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                proc.wait(timeout=5)
            for pipe in (proc.stdin, proc.stdout, proc.stderr):
                if pipe is not None:
                    pipe.close()
        receipts = list(temporary.glob("gate-*.json"))
        self.assertEqual(len(receipts), 1, completed.stderr.decode(errors="replace"))
        receipt = json.loads(receipts[0].read_text())
        self.assertEqual(completed.returncode, 0)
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
        # Use the same audited sparse checkout as the descendant test. Prepare
        # it outside the deadline, then time the entire real wrapper invocation.
        repo = self.new_repository()
        started = time.monotonic()
        completed, receipt, _ = self.run_gate(
            "import signal,time;signal.signal(signal.SIGTERM,signal.SIG_IGN);time.sleep(30)",
            label="fixture-timeout",
            timeout=0.15,
            repo=repo,
        )
        self.assertEqual(completed.returncode, 124)
        self.assertLess(time.monotonic() - started, 4.0)
        self.assertTrue(receipt["outcome"]["timed_out"])
        self.assertEqual(receipt["outcome"]["reported_wrapper_exit"], 124)
        # TERM can arrive before the interpreter installs SIG_IGN. Either way,
        # require a reaped child and drained pipes, beyond the wrapper status.
        self.assertIn(receipt["outcome"]["signal"], (signal.SIGTERM, signal.SIGKILL))
        self.assertTrue(receipt["outcome"]["child_streams_complete"])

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
        # Keep the cleanup deadline independent of the growing event archive.
        # The sparse fixture retains the real audit history and observer checks.
        repo = self.new_repository()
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
            repo=repo,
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

    def test_foundation_manifest_reconciliation_allows_only_surfaced_additions(
        self,
    ) -> None:
        gate = load_gate_module()
        measurement = gate._load_test_measurement_module(PACKAGE)
        baseline = [
            "tests.test_alpha.AlphaTests.test_one",
            "tests.test_beta.BetaTests.test_two",
            "tests.test_gamma.GammaTests.test_three",
        ]
        additions = [
            "tests.test_new.NewTests.test_first",
            "tests.test_new.NewTests.test_second",
        ]
        current = [
            baseline[0], additions[0], baseline[1], baseline[2], additions[1]
        ]
        reconciled = measurement.reconcile_foundation_manifest(current, baseline)
        self.assertTrue(reconciled["compatible"])
        self.assertEqual(
            reconciled["relation"], "immutable_baseline_ordered_subsequence"
        )
        self.assertTrue(reconciled["baseline_ids_unique"])
        self.assertTrue(reconciled["current_ids_unique"])
        self.assertTrue(reconciled["baseline_order_preserved"])
        self.assertEqual(reconciled["baseline_count"], len(baseline))
        self.assertEqual(reconciled["current_count"], len(current))
        self.assertEqual(reconciled["addition_count"], len(additions))
        self.assertEqual(
            reconciled["current_count"],
            reconciled["baseline_count"] + reconciled["addition_count"],
        )
        self.assertEqual(reconciled["addition_ids_in_order"], additions)
        self.assertEqual(
            reconciled["addition_ids_sha256"],
            hashlib.sha256("\n".join(additions).encode()).hexdigest(),
        )

        hostile = {
            "missing_baseline_id": (
                [baseline[0], baseline[2]], baseline, "baseline_order_preserved"
            ),
            "reordered_baseline": (
                [baseline[1], baseline[0], baseline[2]],
                baseline,
                "baseline_order_preserved",
            ),
            "duplicate_baseline": (
                baseline,
                [baseline[0], baseline[1], baseline[1], baseline[2]],
                "baseline_ids_unique",
            ),
            "duplicate_current": (
                [baseline[0], additions[0], additions[0], *baseline[1:]],
                baseline,
                "current_ids_unique",
            ),
        }
        for case, (
            hostile_current, hostile_baseline, failed_invariant
        ) in hostile.items():
            with self.subTest(case=case):
                reconciled = measurement.reconcile_foundation_manifest(
                    hostile_current, hostile_baseline
                )
                self.assertFalse(reconciled["compatible"])
                self.assertFalse(reconciled[failed_invariant])

    def test_verify_run_reconstructs_foundation_manifest_addition_metadata(
        self,
    ) -> None:
        additions = (
            "test_foundationctl.SyntheticTests.test_added_one",
            "test_foundationctl.SyntheticTests.test_added_two",
        )
        gate, fixture = self.synthetic_verify_run(
            foundation_additions=additions
        )
        report_path = fixture["reports"]["foundation"]
        report = json.loads(report_path.read_text(encoding="utf-8"))
        compatibility = report["manifest"]["compatibility"]
        self.assertTrue(report["manifest"]["match"])
        self.assertEqual(compatibility["addition_count"], len(additions))
        self.assertEqual(compatibility["addition_ids_in_order"], list(additions))
        self.assertEqual(
            compatibility["addition_ids_sha256"],
            hashlib.sha256("\n".join(additions).encode()).hexdigest(),
        )
        self.assertEqual(gate.verify_run(fixture["argv"]), 0)

        for case in ("count", "list", "digest"):
            with self.subTest(case=case):
                gate, fixture = self.synthetic_verify_run(
                    foundation_additions=additions
                )
                report_path = fixture["reports"]["foundation"]
                report = json.loads(report_path.read_text(encoding="utf-8"))
                compatibility = report["manifest"]["compatibility"]
                if case == "count":
                    compatibility["addition_count"] += 1
                elif case == "list":
                    compatibility["addition_ids_in_order"].reverse()
                else:
                    compatibility["addition_ids_sha256"] = "0" * 64
                report_path.write_text(
                    json.dumps(report, indent=2, sort_keys=True) + "\n",
                    encoding="utf-8",
                )
                with self.assertRaises(gate.TelemetryError):
                    gate.verify_run(fixture["argv"])

    def test_verify_run_accepts_only_transcript_proved_lower_bounds(self) -> None:
        gate, fixture = self.synthetic_verify_run(with_source=True)
        self.assertEqual(gate.verify_run(fixture["argv"]), 0)
        summary = json.loads(
            (fixture["output"] / "run-summary.json").read_text(encoding="utf-8")
        )
        self.assertFalse(summary["process_accounting"]["global_complete"])
        self.assertEqual(summary["process_accounting"]["exact_gate_count"], 11)
        self.assertEqual(
            summary["process_accounting"]["explicit_lower_bound_gate_count"], 10
        )
        self.assertTrue(
            summary["replay_source"]["source_and_destination_distinct"]
        )

    def test_verify_run_rejects_event_and_accounting_drift(self) -> None:
        cases = (
            "empty_incomplete", "bool_count", "cross_gate_reason",
            "missing_attach", "event_digest", "event_count", "malformed_event",
            "cross_gate_identity", "cross_run_digest", "native_unpaired",
            "native_payload_mismatch", "native_order", "native_clock",
            "observer_census", "coverage_note", "binding_total",
        )
        for case in cases:
            with self.subTest(case=case):
                gate, fixture = self.synthetic_verify_run()
                label = "program-strict"
                event_path = fixture["events"][label]
                receipt_path = fixture["receipts"][label]
                events = [json.loads(line) for line in event_path.read_text().splitlines()]
                if case == "empty_incomplete":
                    events[-1]["observation_blind_spots"] = []
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                    receipt = json.loads(receipt_path.read_text())
                    receipt["process_accounting"].update(
                        {
                            "complete": False,
                            "classified_counts_semantics": "lower_bounds_with_explicit_unknowns",
                        }
                    )
                    receipt_path.write_text(json.dumps(receipt))
                elif case == "bool_count":
                    receipt = json.loads(receipt_path.read_text())
                    receipt["process_accounting"]["instrumentation_blind_spot_count"] = True
                    receipt_path.write_text(json.dumps(receipt))
                elif case == "cross_gate_reason":
                    events[-1]["observation_blind_spots"].append(
                        "telemetry_event_path_not_propagated"
                    )
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "missing_attach":
                    events[-1].update(
                        {"is_python": True, "instrumentation_propagated": True,
                         "child_pid": 99999}
                    )
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "event_digest":
                    event_path.write_bytes(event_path.read_bytes() + b" ")
                elif case == "event_count":
                    receipt = json.loads(receipt_path.read_text())
                    receipt["instrumentation"]["spawn_event_transcript"]["event_count"] += 1
                    receipt_path.write_text(json.dumps(receipt))
                elif case == "malformed_event":
                    payload = event_path.read_bytes() + b"{\n"
                    event_path.write_bytes(payload)
                    receipt = json.loads(receipt_path.read_text())
                    receipt["instrumentation"]["spawn_event_transcript"].update(
                        {"bytes": len(payload), "sha256": hashlib.sha256(payload).hexdigest(),
                         "event_count": len(events) + 1}
                    )
                    receipt_path.write_text(json.dumps(receipt))
                elif case == "cross_gate_identity":
                    events[0]["gate_label"] = "program-views"
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "cross_run_digest":
                    events[-1]["run_id_binding"]["sha256"] = "0" * 64
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "native_unpaired":
                    label = "lean-build"
                    event_path = fixture["events"][label]
                    events = [json.loads(line) for line in event_path.read_text().splitlines()]
                    events = [
                        event for event in events
                        if event["kind"] != "measured_root_spawn_intent"
                    ]
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "native_payload_mismatch":
                    label = "lean-build"
                    event_path = fixture["events"][label]
                    events = [json.loads(line) for line in event_path.read_text().splitlines()]
                    next(
                        event for event in events
                        if event["kind"] == "measured_root_spawn_intent"
                    )["forged"] = True
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case in {"native_order", "native_clock"}:
                    label = "lean-build"
                    event_path = fixture["events"][label]
                    events = [json.loads(line) for line in event_path.read_text().splitlines()]
                    intent_index = next(
                        index for index, event in enumerate(events)
                        if event["kind"] == "measured_root_spawn_intent"
                    )
                    spawn_index = next(
                        index for index, event in enumerate(events)
                        if event["kind"] == "measured_root_spawn"
                    )
                    if case == "native_order":
                        events[intent_index], events[spawn_index] = (
                            events[spawn_index], events[intent_index]
                        )
                    else:
                        events[intent_index]["time_ns"] = 100
                        events[intent_index]["monotonic_ns"] = 100
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "observer_census":
                    events[0]["role"] = "hidden_observer"
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "coverage_note":
                    receipt = json.loads(receipt_path.read_text())
                    receipt["process_accounting"]["coverage_note"] = "complete"
                    receipt_path.write_text(json.dumps(receipt))
                elif case == "binding_total":
                    receipt = json.loads(receipt_path.read_text())
                    bindings = receipt["process_accounting"][
                        "instrumentation_blind_spot_test_binding_counts"
                    ]["opaque_cwd_not_inspected"]
                    bindings[next(iter(bindings))] += 1
                    receipt_path.write_text(json.dumps(receipt))
                with self.assertRaises((gate.TelemetryError, json.JSONDecodeError)):
                    gate.verify_run(fixture["argv"])

    def test_verify_run_rejects_report_binding_census_and_source_drift(self) -> None:
        cases = (
            "binding_bytes", "test_finished_transplant", "literal_reserved",
            "reserved_wrong_reason", "report_timing", "contradictory_status",
            "duplicate_report_id", "bool_exit", "integer_timeout",
            "truthy_repo_flag", "before_after", "instrumentation",
            "extra_file", "wrong_mode", "report_symlink", "dirty_repo",
            "preexisting_summary", "source_is_output", "source_mutation",
            "coherent_substitution", "hardlinked_copy",
        )
        for case in cases:
            with self.subTest(case=case):
                with_source = case in {
                    "source_is_output", "source_mutation", "coherent_substitution",
                    "hardlinked_copy",
                }
                gate, fixture = self.synthetic_verify_run(with_source=with_source)
                label = "living-mind-tests"
                event_path = fixture["events"][label]
                receipt_path = fixture["receipts"][label]
                report_path = fixture["reports"]["living-mind"]
                events = [json.loads(line) for line in event_path.read_text().splitlines()]
                if case == "binding_bytes":
                    next(
                        event for event in events
                        if event["kind"] == "test_finished"
                    )["test_id_binding"]["bytes"] += 1
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "test_finished_transplant":
                    finished = next(
                        event for event in events
                        if event["kind"] == "test_finished"
                    )
                    finished["test_id_binding"] = gate._identity_digest(
                        "__unattributed__"
                    )
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "literal_reserved":
                    reserved = next(
                        event for event in events
                        if event["kind"] == "subprocess_spawn"
                        and event["test_id_binding"]["sha256"]
                        == gate.UNATTRIBUTED_TEST_ID_SHA256
                    )
                    reserved["test_id_binding"]["sha256"] = "__unattributed__"
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "reserved_wrong_reason":
                    reserved = next(
                        event for event in events
                        if event["kind"] == "subprocess_spawn"
                        and event["test_id_binding"]["sha256"]
                        == gate.UNATTRIBUTED_TEST_ID_SHA256
                    )
                    reserved["observation_blind_spots"] = [
                        "telemetry_event_path_not_propagated"
                    ]
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                elif case == "report_timing":
                    report = json.loads(report_path.read_text())
                    report["tests"][0]["wall_seconds"] += 1
                    report_path.write_text(json.dumps(report))
                elif case == "contradictory_status":
                    next(
                        event for event in events if event["kind"] == "test_finished"
                    )["status"] = "failure"
                    self.rewrite_synthetic_events(gate, fixture, label, events)
                    report = json.loads(report_path.read_text())
                    report["tests"][0]["status"] = "failure"
                    report_path.write_text(json.dumps(report))
                elif case == "duplicate_report_id":
                    report = json.loads(report_path.read_text())
                    report["manifest"]["ids_in_order"] *= 2
                    report["tests"] *= 2
                    report_path.write_text(json.dumps(report))
                elif case in {"bool_exit", "integer_timeout"}:
                    receipt = json.loads(receipt_path.read_text())
                    if case == "bool_exit":
                        receipt["outcome"]["exit_status"] = False
                    else:
                        receipt["outcome"]["timed_out"] = 0
                    receipt_path.write_text(json.dumps(receipt))
                elif case in {"truthy_repo_flag", "before_after"}:
                    receipt = json.loads(receipt_path.read_text())
                    if case == "truthy_repo_flag":
                        receipt["repository"]["head_identity"] = 1
                    else:
                        receipt["repository"]["after"]["tree"] = "0" * 40
                    receipt_path.write_text(json.dumps(receipt))
                elif case == "instrumentation":
                    receipt = json.loads(receipt_path.read_text())
                    receipt["instrumentation"]["valid"] = False
                    receipt_path.write_text(json.dumps(receipt))
                elif case == "extra_file":
                    (fixture["output"] / "extra").write_text("x")
                    (fixture["output"] / "extra").chmod(0o600)
                elif case == "wrong_mode":
                    event_path.chmod(0o644)
                elif case == "report_symlink":
                    payload = report_path.read_bytes()
                    target = fixture["output"].parent / "outside-report.json"
                    target.write_bytes(payload)
                    report_path.unlink()
                    report_path.symlink_to(target)
                elif case == "dirty_repo":
                    (fixture["repo"] / "untracked").write_text("x")
                elif case == "preexisting_summary":
                    summary = fixture["output"] / "run-summary.json"
                    summary.write_text("{}\n")
                    summary.chmod(0o600)
                elif case == "source_is_output":
                    argv = fixture["argv"]
                    argv[argv.index("--source-vault") + 1] = str(fixture["output"])
                elif case == "source_mutation":
                    source_report = fixture["source"] / "living-mind-tests.json"
                    source_report.write_bytes(source_report.read_bytes() + b" ")
                elif case == "coherent_substitution":
                    source_report = fixture["source"] / "living-mind-tests.json"
                    for path in (source_report, report_path):
                        payload = bytearray(path.read_bytes())
                        payload[-2] = ord(" ")
                        path.write_bytes(payload)
                elif case == "hardlinked_copy":
                    for destination in list(fixture["output"].iterdir()):
                        source = fixture["source"] / destination.name
                        destination.unlink()
                        os.link(source, destination)
                with self.assertRaises((gate.TelemetryError, json.JSONDecodeError)):
                    gate.verify_run(fixture["argv"])

    def test_verify_run_directory_swap_cannot_redirect_summary(self) -> None:
        gate, fixture = self.synthetic_verify_run()
        output = fixture["output"]
        moved = output.with_name("held-telemetry")
        original_git_verify = gate._git_verify
        swapped = False

        def swap_then_git(repo, *arguments):
            nonlocal swapped
            if not swapped:
                swapped = True
                output.rename(moved)
                output.mkdir(mode=0o700)
            return original_git_verify(repo, *arguments)

        with mock.patch.object(gate, "_git_verify", side_effect=swap_then_git):
            with self.assertRaises(gate.TelemetryError):
                gate.verify_run(fixture["argv"])
        self.assertFalse((output / "run-summary.json").exists())
        self.assertFalse((moved / "run-summary.json").exists())

    def test_verify_run_rechecks_both_vaults_after_summary_write(self) -> None:
        for case in ("late_extra", "output_swap", "source_swap"):
            with self.subTest(case=case):
                gate, fixture = self.synthetic_verify_run(with_source=True)
                original_write = gate._exclusive_json_at

                def write_then_mutate(descriptor, filename, payload):
                    original_write(descriptor, filename, payload)
                    if case == "late_extra":
                        extra = fixture["output"] / "late-extra"
                        extra.write_text("x")
                        extra.chmod(0o600)
                    else:
                        target = fixture[
                            "output" if case == "output_swap" else "source"
                        ]
                        moved = target.with_name(f"{target.name}-moved")
                        target.rename(moved)
                        target.mkdir(mode=0o700)

                with mock.patch.object(
                    gate, "_exclusive_json_at", side_effect=write_then_mutate
                ):
                    with self.assertRaises(gate.TelemetryError):
                        gate.verify_run(fixture["argv"])
                self.assertEqual(
                    list(fixture["output"].parent.rglob("run-summary.json")), []
                )
                self.assertEqual(
                    list(fixture["output"].parent.rglob(".run-summary.*.pending")), []
                )

    def test_ci_preserves_gate_argv_order_and_generated_diff_failure_path(self) -> None:
        script = (REPO / "ci/check.sh").read_text(encoding="utf-8")
        expected_labels = [
            "program-strict", "program-views", "research-hypotheses",
            "research-backlog", "living-mind-status", "lean-build",
            "genviews-axiom", "foundation-tests", "living-mind-tests",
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
            "run_gate lean-build lake --no-cache build",
            "run_gate genviews-axiom lake env lean --run Tools/GenViews.lean",
            "run_gate program-strict ./foundationctl check --strict",
            "run_gate program-views ./foundationctl render --check",
            "run_gate research-hypotheses ./researchctl hypotheses --check --json",
            "run_gate research-backlog ./researchctl backlog check --json",
            'run_gate foundation-tests "$CERT_PYTHON" -m unittest discover -s tests -p \'test_foundationctl*.py\'',
            'run_gate living-mind-tests "$CERT_PYTHON" ci/run_living_mind_unittest.py discover -s experiments/lm_core/tests -p \'test_*.py\'',
        )
        for command in exact_commands:
            self.assertIn(command, script)
        self.assertLess(
            script.index("run_gate program-strict ./foundationctl check --strict"),
            script.index("run_gate lean-build lake --no-cache build"),
        )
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

    def test_living_mind_gate_binds_only_split_runtime_launcher(self) -> None:
        gate = load_gate_module()
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary)
            exact = [
                str(PYTHON),
                "ci/run_living_mind_unittest.py",
                "discover",
                "-s",
                "experiments/lm_core/tests",
                "-p",
                "test_*.py",
            ]
            binding = gate.safe_root_argv_binding(
                "living-mind-tests", exact, REPO, output_dir
            )
            self.assertTrue(binding["exact"])
            self.assertEqual(binding["template_id"], "living-mind-tests")
            hostiles = (
                [
                    str(PYTHON), "-m", "unittest", "discover", "-s",
                    "experiments/lm_core/tests", "-p", "test_*.py",
                ],
                [*exact[:2], "direct", *exact[3:]],
                [*exact[:-1], "test_scientific_result_publisher.py"],
            )
            for argv in hostiles:
                with self.subTest(argv=argv), self.assertRaises(
                    gate.TelemetryError
                ):
                    gate.safe_root_argv_binding(
                        "living-mind-tests", argv, REPO, output_dir
                    )

    def test_lean_build_root_binding_requires_no_cache_argv(self) -> None:
        gate = load_gate_module()
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary)
            binding = gate.safe_root_argv_binding(
                "lean-build",
                ["lake", "--no-cache", "build"],
                REPO,
                output_dir,
            )
            self.assertTrue(binding["exact"])
            self.assertEqual(binding["argc"], 3)
            with self.assertRaises(gate.TelemetryError):
                gate.safe_root_argv_binding(
                    "lean-build", ["lake", "build"], REPO, output_dir
                )

    def test_research_gate_labels_bind_only_exact_ci_roots(self) -> None:
        gate = load_gate_module()
        roots = {
            "research-hypotheses": [
                "./researchctl", "hypotheses", "--check", "--json",
            ],
            "research-backlog": [
                "./researchctl", "backlog", "check", "--json",
            ],
        }
        with tempfile.TemporaryDirectory() as temporary:
            output_dir = Path(temporary)
            for label, argv in roots.items():
                with self.subTest(label=label):
                    self.assertEqual(gate.validate_public_label(label), label)
                    binding = gate.safe_root_argv_binding(
                        label, argv, REPO, output_dir
                    )
                    self.assertTrue(binding["exact"])
                    self.assertEqual(binding["template_id"], label)
                    self.assertEqual(binding["argc"], 4)

                    wrong_root = [str(REPO / "researchctl"), *argv[1:]]
                    with self.assertRaises(gate.TelemetryError):
                        gate.safe_root_argv_binding(
                            label, wrong_root, REPO, output_dir
                        )

                    wrong_argv = [*argv[:-1], "--jsonl"]
                    with self.assertRaises(gate.TelemetryError):
                        gate.safe_root_argv_binding(
                            label, wrong_argv, REPO, output_dir
                        )

        for label in ("research-hypothesis", "research-backlogs"):
            with self.subTest(unregistered_label=label):
                with self.assertRaises(gate.TelemetryError):
                    gate.validate_public_label(label)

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

    def test_explicit_repository_binds_observer_and_child(self) -> None:
        repo = self.new_repository()
        head = subprocess.check_output(
            ["git", "-C", str(repo), "rev-parse", "HEAD"], text=True
        ).strip()
        completed, receipt, _ = self.run_gate(
            "from pathlib import Path;print(Path.cwd())", repo=repo,
        )
        self.assertEqual(completed.returncode, 0, completed.stderr)
        self.assertEqual(completed.stdout, os.fsencode(str(repo)) + b"\n")
        encoded = os.fsencode(str(repo))
        self.assertEqual(
            receipt["repository"]["root_binding"],
            {
                "bytes": len(encoded),
                "sha256": hashlib.sha256(encoded).hexdigest(),
                "relation": "unclassified",
                "raw_value_persisted": False,
            },
        )
        self.assertEqual(receipt["repository"]["before"]["head"], head)
        self.assertEqual(receipt["repository"]["after"]["head"], head)
        self.assertTrue(receipt["repository"]["clean_precondition_met"])
        self.assertTrue(receipt["instrumentation"]["valid"])

    def test_output_directory_must_be_precreated_external_and_private(self) -> None:
        repo = self.new_repository()
        repo_local = repo / ".lmwork0056-telemetry-must-not-be-created"
        child_marker = self.new_temporary() / "child-ran"
        completed = subprocess.run(
            self.gate_argv(
                repo_local,
                [
                    str(PYTHON), "-c",
                    "open(__import__('sys').argv[1],'w').write('x')",
                    str(child_marker),
                ],
                repo=repo,
            ),
            cwd=repo,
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
            self.gate_argv(
                public, [str(PYTHON), "-c", "raise SystemExit(0)"], repo=repo,
            ),
            cwd=repo,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            check=False,
        )
        self.assertEqual(completed.returncode, 86)
        self.assertFalse(list(public.glob("gate-*.json")))

    def test_repository_drift_is_integrity_failure_without_rewriting_child(self) -> None:
        repo = self.new_repository()
        untracked = repo / ".lmwork0056-untracked-drift-fixture"
        self.addCleanup(lambda: untracked.unlink(missing_ok=True))
        completed, receipt, _ = self.run_gate(
            "from pathlib import Path;Path('.lmwork0056-untracked-drift-fixture').write_text('x')",
            label="fixture-pass",
            repo=repo,
        )
        self.assertEqual(completed.returncode, 0)
        self.assertFalse(receipt["instrumentation"]["valid"])
        self.assertFalse(receipt["repository"]["tracked_status_identity"])
        untracked.unlink()

        tracked = repo / "generated/registry.yaml"
        original = tracked.read_bytes()
        try:
            completed, receipt, _ = self.run_gate(
                "from pathlib import Path;p=Path('generated/registry.yaml');"
                "p.write_bytes(p.read_bytes()+b'\\n')",
                label="fixture-pass",
                repo=repo,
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

"""Actual bounded subprocesses; exact accepted quiescence check on closure."""
from pathlib import Path
import os
import selectors
import sys
import time

from experiments.lm_core.substrate_hybrid.sh06.process_harness import Worker as BaseWorker, Budget
from experiments.lm_core.substrate_hybrid.rr01_runtime_repair_v1.process_control import finish_group
from experiments.lm_core.substrate_hybrid.sh06 import wire
from . import model_records

SOURCE = "experiments/lm_core/substrate_hybrid/rr02_hybrid_learning_v1"


class Worker(BaseWorker):
    def finish(self):
        # Retain bounded drain/reap without invoking the old killpg(0) probe.
        deadline = min(self.budget.deadline, time.monotonic() + 10)
        self.process.stdin.close()
        with selectors.DefaultSelector() as selector:
            selector.register(self.process.stdout, selectors.EVENT_READ, "stdout")
            selector.register(self.process.stderr, selectors.EVENT_READ, "stderr")
            while selector.get_map():
                self.budget.check()
                if time.monotonic() >= deadline:
                    raise TimeoutError("worker graceful close deadline")
                for key, _ in selector.select(.05):
                    chunk = os.read(key.fileobj.fileno(), 65536)
                    if not chunk:
                        selector.unregister(key.fileobj)
                        continue
                    self.stream_bytes[key.data] += len(chunk)
                    if self.stream_bytes[key.data] > 16 * 1024**2:
                        raise RuntimeError("worker terminal stream ceiling")
                    if key.data == "stdout":
                        raise ValueError("unexpected trailing worker response")
                    self.stderr.write(chunk)
        if self.process.wait(timeout=max(.001, deadline - time.monotonic())) != 0:
            raise RuntimeError("worker did not exit cleanly")
        self.quiescence = finish_group(self.process, terminate=False)
        self._closed()

    def abort(self):
        self.quiescence = finish_group(self.process, terminate=True)
        self._closed()

    def accounting(self):
        return dict(super().accounting(), quiescence=getattr(self, "quiescence", None))


class Backend:
    def __init__(self, root, scratch, budget, python, directory):
        self.root, self.scratch, self.budget = Path(root), Path(scratch), budget
        self.workers, self.history, self.serial = {}, [], 0
        self.calls, self.forwards = 0, dict(full=0, reference=0, greedy=0)
        self.model_seconds = 0.0
        self.transformer = Worker([str(python), "-I", "-B", str(self.root / SOURCE / "model_worker.py"),
            "--model-dir", str(directory)], budget=budget, cwd=root,
            rss_limit=32 * 1024**3, stderr_path=self.scratch / "model.stderr", message_seconds=900)
        ready = self.transformer.ready
        wire.fields(ready, {"kind", "parameters", "model_id", "revision"})
        if (ready["kind"] != "ready" or ready["model_id"] != "Qwen/Qwen3-4B-Instruct-2507" or
                ready["revision"] != "cdbee75f17c01a7cc42f958dc650907174af0554" or
                ready["parameters"] != "01efc526bb3e473631f2273e6e9173c8c145192a3d771c761009729a9e67fb8e"):
            raise ValueError("qualified model identity changed")
        self.parameters = ready["parameters"]

    def start(self, arm, checkpoint=None):
        if arm in self.workers:
            raise ValueError("duplicate active memory worker")
        self.serial += 1
        argv = [sys.executable, "-I", "-B", str(self.root / SOURCE / "memory_worker.py"), "--kind", arm]
        restore = None
        if checkpoint is not None:
            argv.append("--restore-current")
            restore = dict(kind="restore_current", bytes=checkpoint)
        worker = Worker(argv, budget=self.budget, cwd=self.root, rss_limit=256 * 1024**2,
                        stderr_path=self.scratch / f"memory-{self.serial:04d}.stderr", restore=restore)
        worker.segment = self.serial
        self.workers[arm] = worker
        return dict(worker.ready, pid=worker.process.pid, segment=worker.segment)

    def memory(self, arm, message):
        value = self.workers[arm].exchange(message)
        expected = {"kind", "readout", "checkpoint", "snapshot", "seconds"}
        if arm == "attention" and message["kind"] in {"read", "query"}:
            expected.add("attention")
        wire.fields(value, expected)
        if value["kind"] != message["kind"]:
            raise ValueError("memory response operation drift")
        model_records.finite(value["seconds"])
        return value

    def finish_memory(self, arm):
        worker = self.workers[arm]
        worker.finish()
        record = dict(arm=arm, segment=worker.segment, **worker.accounting())
        self.history.append(record)
        del self.workers[arm]
        return record

    def model(self, context):
        value = self.transformer.exchange(dict(kind="infer", context=context))
        wire.fields(value, {"kind", "row", "call", "seconds"})
        if value["kind"] != "inference" or type(value["call"]) is not int or value["call"] != self.calls + 1:
            raise ValueError("actual model call identity")
        model_records.validate_row(value["row"], context, enforce_reference=self.calls >= 74)
        self.calls += 1
        self.model_seconds += model_records.finite(value["seconds"])
        for key in self.forwards:
            self.forwards[key] += value["row"]["forward_counts"][key]
        return value

    def close(self):
        if self.workers:
            raise ValueError("memory workers still live")
        value = self.transformer.exchange(dict(kind="close"))
        if value != dict(kind="closed", parameters=self.parameters, calls=self.calls, forwards=self.forwards):
            raise ValueError("final model counts/frozen state mismatch")
        self.transformer.finish()
        return dict(parameters_before=self.parameters, parameters_after=value["parameters"],
            model_calls=self.calls, model_forwards=self.forwards, model_seconds=self.model_seconds,
            model_worker=self.transformer.accounting(), memory_workers=self.history,
            peak_observed_total_rss=self.budget.peak_observed_total_rss)

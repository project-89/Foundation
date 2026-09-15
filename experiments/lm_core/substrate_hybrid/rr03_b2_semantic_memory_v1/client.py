"""Restart-only trusted client. This is not a hostile security sandbox."""
import base64
from hashlib import sha256
from pathlib import Path
import sys
import tempfile

from . import schema as S
from .memory import Memory
from .semantics import validate_command
from .worker import WIRE_LIMIT
from experiments.lm_core.substrate_hybrid.rr01_runtime_repair_v1.process_control import Budget, run_bounded

ROOT = Path(__file__).resolve().parents[4]
BOOTSTRAP = ("import os,sys;os.chdir(sys.argv[2]);sys.path.insert(0,sys.argv[1]);"
             "from experiments.lm_core.substrate_hybrid.rr03_b2_semantic_memory_v1.worker import main;main()")


class Client:
    def __init__(self, checkpoint):
        Memory.restore(checkpoint)
        self.checkpoint = checkpoint
        self.audits = []  # evaluator-side only; never sent to any worker

    def call(self, command):
        validate_command(command)
        before = self.checkpoint
        payload = S.canonical({"checkpoint": base64.b64encode(before).decode("ascii"), "command": command})
        if len(payload) > WIRE_LIMIT:
            raise ValueError("request transport ceiling")
        budget = Budget(seconds=60, stream_bytes=WIRE_LIMIT)
        with tempfile.TemporaryDirectory(prefix="rr03-b2-worker-") as cwd:
            # Fixed minimal environment at exec; no HOME, corpus paths, world seeds or labels.
            argv = ["/usr/bin/env", "-i", "PATH=/usr/bin:/bin", "LANG=C", "PYTHONDONTWRITEBYTECODE=1",
                    sys.executable, "-I", "-B", "-c", BOOTSTRAP, str(ROOT), cwd]
            raw = run_bounded(argv, budget, payload).encode("utf-8")
        response = S.loads(raw, WIRE_LIMIT)
        S.fields(response, ("checkpoint", "result", "audit"))
        after = base64.b64decode(response["checkpoint"], validate=True)
        restored = Memory.restore(after)
        previous = Memory.restore(before)
        if restored.config != previous.config:
            raise ValueError("worker changed config")
        audit = response["audit"]
        if (audit["restored_sha256"] != sha256(before).hexdigest()
                or audit["checkpoint_sha256"] != sha256(after).hexdigest()
                or audit["checkpoint_bytes"] != len(after)
                or audit["request_bytes"] != len(payload)
                or any(row["pid"] == audit["pid"] for row in self.audits)):
            raise ValueError("restart custody mismatch or reused PID")
        S.integer(audit["pid"], 1)
        audit.update({"response_bytes": len(raw), "request_sha256": sha256(payload).hexdigest(),
                      "response_sha256": sha256(raw).hexdigest(),
                      "supervisor_peak_observed_rss_bytes": budget.peak_observed_rss,
                      "reaped_with_two_empty_censuses": True})
        # run_bounded returns only after the accepted supervisor has reaped/quiesced.
        self.checkpoint = after
        self.audits.append(audit)
        return response["result"]

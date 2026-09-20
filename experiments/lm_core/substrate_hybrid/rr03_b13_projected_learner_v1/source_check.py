"""Registered engineering gate: planted fixtures, never evaluation or Lean."""
import json
import shutil
import signal
import time
import unittest
from unittest.mock import patch

from . import learner as L, controls as C, experiment as E


def main():
    if shutil.disk_usage(".").free < 5 * 1024**3:
        raise RuntimeError("source disk floor")
    started = time.monotonic()
    real_cue, real_events = L.cue, E.events

    def fixture_cue(domain, *args, **kwargs):
        if domain != L.DOMAINS[0]:
            raise RuntimeError("evaluation geometry forbidden during source qualification")
        return real_cue(domain, *args, **kwargs)

    def fixture_events(domain, *args, **kwargs):
        if domain != L.DOMAINS[0]:
            raise RuntimeError("evaluation labels forbidden during source qualification")
        return real_events(domain, *args, **kwargs)

    def timeout(signum, _):
        raise TimeoutError(f"source budget signal{signum}; no retry")

    previous = signal.signal(signal.SIGALRM, timeout)
    signal.alarm(270)
    try:
        with patch.object(L, "cue", side_effect=fixture_cue), patch.object(E, "events", side_effect=fixture_events), \
             patch.object(C.D.Tapes, "tape", side_effect=RuntimeError("no sampler tapes in source gate")), \
             patch.object(C.C, "read", side_effect=RuntimeError("no sampled read in source gate")), \
             patch.object(C.C, "observe", side_effect=RuntimeError("no sampled training in source gate")):
            suite = unittest.defaultTestLoader.loadTestsFromName(
                "experiments.lm_core.substrate_hybrid.rr03_b13_projected_learner_v1.test_source")
            result = unittest.TextTestRunner(verbosity=2).run(suite)
        print(json.dumps({"source_fixtures": result.testsRun, "errors": len(result.errors),
            "failures": len(result.failures), "seconds": time.monotonic() - started,
            "evaluation_executed": False, "sampler_executed": False, "compiler_executed": False}), flush=True)
        if result.testsRun != 28 or not result.wasSuccessful():
            raise RuntimeError("source fixtures failed; no automatic retry")
        if shutil.disk_usage(".").free < 5 * 1024**3 or time.monotonic() - started > 270:
            raise RuntimeError("source final budget")
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)

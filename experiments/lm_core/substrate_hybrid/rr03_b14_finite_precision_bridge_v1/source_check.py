"""One registered source execution; thirty planted fixtures, no evaluation."""
import json
import shutil
import signal
import time
import unittest
from unittest.mock import patch
from . import learner as L, controls as C, experiment as E


def main():
    from ..rr01_runtime_repair_v1 import process_control as pc
    old_limits = pc.FREE_BYTES, pc.RSS_BYTES
    pc.FREE_BYTES, pc.RSS_BYTES = 5*1024**3, 2*1024**3
    budget = pc.Budget(seconds=270)
    budget.check()
    real_cue, exact_cue, real_events = L.cue, C.R.cue, E.events

    def guarded(function):
        def wrapper(domain, *args, **kwargs):
            if domain != L.DOMAINS[0]:
                raise RuntimeError("evaluation forbidden during source qualification")
            return function(domain, *args, **kwargs)
        return wrapper

    def timeout(signum, _):
        raise TimeoutError(f"source signal{signum}; no retry")

    previous = signal.signal(signal.SIGALRM, timeout)
    signal.alarm(270)
    try:
        with patch.object(L, "cue", side_effect=guarded(real_cue)), \
             patch.object(C.R, "cue", side_effect=guarded(exact_cue)), \
             patch.object(E, "events", side_effect=guarded(real_events)), \
             patch.object(C.B.D.Tapes, "tape", side_effect=RuntimeError("no sampler")), \
             patch.object(C.B.C, "read", side_effect=RuntimeError("no sampled read")), \
             patch.object(C.B.C, "observe", side_effect=RuntimeError("no sampled training")):
            suite = unittest.defaultTestLoader.loadTestsFromName(
                "experiments.lm_core.substrate_hybrid.rr03_b14_finite_precision_bridge_v1.test_source")
            result = unittest.TextTestRunner(verbosity=2).run(suite)
        budget.check()
        print(json.dumps({"source_fixtures": result.testsRun, "errors": len(result.errors),
            "failures": len(result.failures), "seconds": time.monotonic()-budget.started,
            "evaluation_executed": False, "sampler_executed": False, "compiler_executed": False}), flush=True)
        if result.testsRun != 30 or not result.wasSuccessful():
            raise RuntimeError("source fixture failure; no automatic retry")
    finally:
        signal.alarm(0); signal.signal(signal.SIGALRM, previous)
        pc.FREE_BYTES, pc.RSS_BYTES = old_limits

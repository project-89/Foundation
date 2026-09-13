"""Sole newly authorized RR01 pass; no fallback build or proof edits."""
import hashlib
import json
from pathlib import Path
import signal
import time

from ..reliable_readout_v1.formal_check import audit_input, parse_axioms
from .cache import LAKE, LEAN, PREFLIGHT, restore_supplement
from .process_control import Budget, FREE_BYTES, RSS_BYTES, STREAM_BYTES, run_bounded

SOURCE_SHA256 = "e759a241ca2cdcee9d1a7037558902e11d402636a6667f120aaa2927efe3bf2a"
AUDITOR_SHA256 = "8fa4e658fb43f423e5536c0778329e196a18ff000edf80d3b0de2ca7553ecae4"


def main():
    old = Path(__file__).parent.parent / "reliable_readout_v1"
    raw = (old / "Reliability.lean").read_bytes()
    if (hashlib.sha256(raw).hexdigest() != SOURCE_SHA256
            or hashlib.sha256((old / "formal_check.py").read_bytes()).hexdigest() != AUDITOR_SHA256):
        raise ValueError("frozen theorem source/auditor drift")
    audit = audit_input(raw.decode("utf-8"))
    budget = Budget()
    complete = False
    error = None
    def interrupted(signum, _frame):
        raise InterruptedError(f"interrupted by signal {signum}; no retry")
    previous = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    try:
        budget.phase = "authenticated_cache_restore"
        budget.check()
        restore_supplement(Path.cwd().resolve(), budget)
        budget.phase = "no_build_dependency_preflight"
        run_bounded(PREFLIGHT, budget)
        print("RR01 bounded 21-declaration Lean audit starting", flush=True)
        budget.phase = "owned_lean_audit"
        stdout = run_bounded([LAKE, "env", LEAN, "--memory=4096", "--threads=1", "--stdin"],
                             budget, audit.encode())
        results = parse_axioms(stdout)
        budget.check()
        complete = True
    except BaseException as exc:
        error = repr(exc)
        raise
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
        print(json.dumps({"rr01_formal_accounting": {"completed": complete, "error": error,
            "phase": budget.phase, "elapsed_seconds": time.monotonic() - budget.started,
            "peak_observed_rss_bytes": budget.peak_observed_rss, "stream_bytes": budget.stream_bytes,
            "rss_ceiling_bytes": RSS_BYTES, "free_disk_floor_bytes": FREE_BYTES,
            "per_stream_ceiling_bytes": STREAM_BYTES, "seconds_limit": 1800,
            "lean_memory_mib": 4096, "lean_threads": 1,
            "measurement": "sampled checker plus cooperative process-group RSS; not instantaneous OS limit"}}, sort_keys=True), flush=True)
    print(json.dumps({"source_sha256": SOURCE_SHA256,
        "audit_input_sha256": hashlib.sha256(audit.encode()).hexdigest(),
        "owned_axioms": results, "registry_promotion": False}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

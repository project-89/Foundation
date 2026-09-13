"""One user-approved 8 GiB / 12 GiB pass; unchanged RR01 proof and audit input."""
import hashlib
import json
from pathlib import Path
import signal
import time

from experiments.lm_core.substrate_hybrid.rr01_runtime_repair_v1 import formal_check as prior
from experiments.lm_core.substrate_hybrid.rr01_runtime_repair_v1 import process_control as process
from experiments.lm_core.substrate_hybrid.rr01_runtime_repair_v1.cache import (
    LAKE, LEAN, PREFLIGHT, restore_supplement,
)

LEAN_MEMORY_MIB = 8192
RSS_BYTES = 12 * 1024**3
CHECKER_SECONDS = 1770
OUTER_SECONDS = 1800
AUDIT_INPUT_SHA256 = "9498c27fec63365364baa7eb3b1e6cbbc75c06d261fdc7cb836d7d69bfbde03c"
OWNED_ARGV = [LAKE, "env", LEAN, f"--memory={LEAN_MEMORY_MIB}", "--threads=1", "--stdin"]


def main():
    root = Path.cwd().resolve()
    old = root / "experiments/lm_core/substrate_hybrid/reliable_readout_v1"
    raw = (old / "Reliability.lean").read_bytes()
    if (hashlib.sha256(raw).hexdigest() != prior.SOURCE_SHA256
            or hashlib.sha256((old / "formal_check.py").read_bytes()).hexdigest() != prior.AUDITOR_SHA256):
        raise ValueError("frozen theorem source/auditor drift")
    audit = prior.audit_input(raw.decode("utf-8"))
    if hashlib.sha256(audit.encode()).hexdigest() != AUDIT_INPUT_SHA256:
        raise ValueError("unchanged audit input drift")
    budget = process.Budget(seconds=CHECKER_SECONDS)
    complete = False
    error = None
    # Budget.check reads this module global dynamically. This setting belongs
    # only to the isolated checker process; no accepted helper file is edited.
    previous_rss = process.RSS_BYTES
    if previous_rss != 6 * 1024**3:
        raise ValueError("unexpected inherited RSS setting")

    def interrupted(signum, _frame):
        raise InterruptedError(f"interrupted by signal {signum}; no retry")

    previous = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    process.RSS_BYTES = RSS_BYTES
    try:
        print(json.dumps({"rr01_effective_limits": {
            "effective_checker_seconds": CHECKER_SECONDS, "outer_seconds": OUTER_SECONDS,
            "lean_memory_mib": LEAN_MEMORY_MIB, "rss_ceiling_bytes": process.RSS_BYTES,
            "free_disk_floor_bytes": process.FREE_BYTES,
            "per_stream_ceiling_bytes": process.STREAM_BYTES,
            "audit_input_sha256": hashlib.sha256(audit.encode()).hexdigest(),
            "owned_argv": OWNED_ARGV, "proof_source_unchanged": True}}, sort_keys=True), flush=True)
        budget.phase = "authenticated_cache_restore"
        budget.check()
        restore_supplement(root, budget)
        budget.phase = "no_build_dependency_preflight"
        process.run_bounded(PREFLIGHT, budget)
        print("RR01 unchanged 21-declaration Lean audit starting; memory 8192 MiB", flush=True)
        budget.phase = "owned_lean_audit"
        stdout = process.run_bounded(OWNED_ARGV, budget, audit.encode())
        results = prior.parse_axioms(stdout)
        budget.check()
        complete = True
    except BaseException as exc:
        error = repr(exc)
        raise
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
        process.RSS_BYTES = previous_rss
        print(json.dumps({"rr01_formal_accounting": {
            "completed": complete, "error": error, "phase": budget.phase,
            "elapsed_seconds": time.monotonic() - budget.started,
            "peak_observed_rss_bytes": budget.peak_observed_rss,
            "stream_bytes": budget.stream_bytes, "rss_ceiling_bytes": RSS_BYTES,
            "free_disk_floor_bytes": process.FREE_BYTES,
            "per_stream_ceiling_bytes": process.STREAM_BYTES,
            "seconds_limit": CHECKER_SECONDS, "outer_seconds_limit": OUTER_SECONDS,
            "lean_memory_mib": LEAN_MEMORY_MIB, "lean_threads": 1,
            "measurement": "sampled checker plus cooperative process-group RSS; not instantaneous OS limit"
        }}, sort_keys=True), flush=True)
    print(json.dumps({"source_sha256": prior.SOURCE_SHA256,
        "audit_input_sha256": hashlib.sha256(audit.encode()).hexdigest(),
        "owned_axioms": results, "registry_promotion": False}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

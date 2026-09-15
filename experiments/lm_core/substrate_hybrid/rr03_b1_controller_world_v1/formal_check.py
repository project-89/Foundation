"""One separately registered B1 formal check; no fallback build or proof edit."""
import hashlib
import json
from pathlib import Path
import re
import signal
import time

from ..rr01_runtime_repair_v1.cache import LAKE, LEAN, PREFLIGHT, restore_supplement
from ..rr01_runtime_repair_v1.process_control import Budget, run_bounded

NAMESPACE = "Foundation.Rung0.RR03BankController"
OWNED = ("local_initial", "proposal_bounded", "zero_support_locality",
         "disjoint_active_coordinates", "one_hot_positive_refinement", "disabled_identity",
         "step_bounded", "run_bounded", "disabled_run_identity", "unseen_acquires",
         "abstention_reacquires", "agreement_holds", "disagreement_revises",
         "proposal_round_bound", "agreement_zero_proposals",
         "identical_cue_opposite_label_obstruction")


def source_check(source):
    if re.search(r"\b(sorry|admit|native_decide|sorryAx)\b|^\s*(axiom|opaque|unsafe|partial)\b", source, re.M):
        raise ValueError("forbidden proof escape")
    if tuple(re.findall(r"^theorem ([A-Za-z_][A-Za-z_0-9]*)", source, re.M)) != OWNED:
        raise ValueError("theorem inventory")
    if tuple(re.findall(r"^#print axioms ([A-Za-z_][A-Za-z_0-9]*)$", source, re.M)) != OWNED:
        raise ValueError("axiom command inventory")
    return source.encode("utf-8")


def parse_axioms(stdout):
    allow = {"propext", "Classical.choice", "Quot.sound"}
    results = {}
    for name in OWNED:
        full = NAMESPACE + "." + name
        matches = re.findall(r"'" + re.escape(full) + r"' depends on axioms: \[([^\]]*)\]", stdout, re.S)
        empty = stdout.count(f"'{full}' does not depend on any axioms")
        if len(matches) + empty != 1:
            raise ValueError("missing or duplicate axiom result: " + full)
        axioms = {a.strip() for a in matches[0].split(",") if a.strip()} if matches else set()
        if not axioms <= allow:
            raise ValueError("disallowed axioms: " + full)
        results[full] = sorted(axioms)
    return results


def main(expected_source_sha256):
    raw = Path(__file__).with_name("BankController.lean").read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected_source_sha256:
        raise ValueError("frozen B1 theorem source drift")
    audit = source_check(raw.decode("utf-8"))
    budget = Budget(seconds=870)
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
        budget.phase = "owned_lean_audit"
        stdout = run_bounded([LAKE, "env", LEAN, "--memory=4096", "--threads=1", "--stdin"],
                             budget, audit)
        results = parse_axioms(stdout)
        budget.check()
        complete = True
    except BaseException as exc:
        error = repr(exc)
        raise
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
        print(json.dumps({"rr03_b1_formal_accounting": {
            "completed": complete, "error": error, "phase": budget.phase,
            "elapsed_seconds": time.monotonic() - budget.started,
            "peak_observed_rss_bytes": budget.peak_observed_rss,
            "stream_bytes": budget.stream_bytes, "seconds_limit": 870,
            "lean_memory_mib": 4096, "lean_threads": 1,
            "measurement": "sampled cooperative process group; not OS confinement"}}, sort_keys=True), flush=True)
    print(json.dumps({"source_sha256": expected_source_sha256,
                      "owned_axioms": results, "registry_promotion": False}, sort_keys=True), flush=True)

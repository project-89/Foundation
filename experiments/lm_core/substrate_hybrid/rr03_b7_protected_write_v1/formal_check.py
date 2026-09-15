"""Frozen B7 source assembly and one registered focused Lean qualification.

Source tests use synthetic axiom output, never a compiler or cache operation.
Only main() enters the separately authorized native formal run.
"""
import hashlib
import json
from pathlib import Path
import re
import signal
import time

from ..rr03_b3_read_margin_v1 import formal_check as B3
B1 = B3.B1

NAMESPACE = "Foundation.Rung0.RR03ProtectedAdmission"
IMPORT = "import experiments.lm_core.substrate_hybrid.rr03_b3_read_margin_v1.ReadMargin\n"
B1_PATH = "experiments/lm_core/substrate_hybrid/rr03_b1_controller_world_v1/BankController.lean"
B1_SHA = "c93576d21cad431040be454301bafc4b8b8fb0d6b74cca8ce65de4bcf01867c3"
B3_PATH = "experiments/lm_core/substrate_hybrid/rr03_b3_read_margin_v1/ReadMargin.lean"
B3_SHA = "d2645fc1fc5c4dae7048f90dae2b4660a29e4464f5e8c3635b3d5f374fda03f7"
OWNED = ("measured_before_displacement", "admitted_true_preserves", "admitted_false_preserves",
         "rejected_exact", "admitted_exact", "positive_slack_admits_true", "positive_slack_admits_false",
         "finite_damage_composes", "all_protected_preserved", "incompatible_guard_labels",
         "guarded_example_nonempty", "retained_history_length", "admitted_history_no_eviction",
         "zero_horizon_empty", "rejected_history_no_append", "accepted_history_with_room")


def source_check(source):
    if not source.startswith(IMPORT) or source.count("\nimport "):
        raise ValueError("source import boundary")
    if re.search(r"\b(sorry|admit|native_decide|sorryAx)\b|^\s*(axiom|opaque|unsafe|partial)\b", source, re.M):
        raise ValueError("forbidden proof escape")
    if tuple(re.findall(r"^theorem ([A-Za-z_][A-Za-z_0-9]*)", source, re.M)) != OWNED:
        raise ValueError("theorem inventory")
    if tuple(re.findall(r"^#print axioms ([A-Za-z_][A-Za-z_0-9]*)$", source, re.M)) != OWNED:
        raise ValueError("axiom command inventory")
    if any(not line.startswith("#print axioms ") for line in source.splitlines()
           if line.lstrip().startswith("#")):
        raise ValueError("unexpected Lean command")
    return source.encode("utf-8")


def assemble(b1_raw, b3_raw, b7_raw):
    if hashlib.sha256(b3_raw).hexdigest() != B3_SHA:
        raise ValueError("inherited B3 source drift")
    prefix, inherited = B3.assemble(b1_raw, b3_raw)
    text = source_check(b7_raw.decode())[len(IMPORT.encode()):].decode()
    pattern = r"^(?=(?:abbrev|def|theorem|structure|inductive) ([A-Za-z_][A-Za-z_0-9]*))"
    names = re.findall(pattern, text, re.M)
    if len(set(inherited + names)) != len(inherited + names):
        raise ValueError("ambiguous marker")
    def marker(name):
        return '#eval do\n  let s ← IO.getStderr\n  s.putStrLn "RR03_B7_BEGIN ' + name + '"\n  s.flush\n\n'
    marked = re.sub(pattern, lambda m: marker(m[1]), text, flags=re.M)
    inverse = marked
    for name in names:
        if inverse.count(marker(name)) != 1:
            raise ValueError("marker census")
        inverse = inverse.replace(marker(name), "", 1)
    if inverse != text:
        raise ValueError("marker inverse")
    return prefix + b"\n" + marked.encode(), inherited + names


def parse_axioms(stdout):
    results = B3.parse_axioms(stdout)
    allow = {"propext", "Classical.choice", "Quot.sound"}
    for name in OWNED:
        full = NAMESPACE + "." + name
        found = re.findall(r"'" + re.escape(full) + r"' depends on axioms: \[([^\]]*)\]", stdout, re.S)
        empty = stdout.count(f"'{full}' does not depend on any axioms")
        if len(found) + empty != 1:
            raise ValueError("missing/duplicate axiom result: " + full)
        axioms = {a.strip() for a in found[0].split(",") if a.strip()} if found else set()
        if not axioms <= allow:
            raise ValueError("disallowed axioms: " + full)
        results[full] = sorted(axioms)
    return results


def main(source_sha256, stdin_sha256):
    from ..rr01_runtime_repair_v1.cache import LAKE, LEAN, PREFLIGHT, restore_supplement
    from ..rr01_runtime_repair_v1 import process_control as pc
    root = Path.cwd().resolve()
    raw = Path(__file__).with_name("ProtectedAdmission.lean").read_bytes()
    if hashlib.sha256(raw).hexdigest() != source_sha256:
        raise ValueError("frozen B7 source drift")
    audit, names = assemble((root / B1_PATH).read_bytes(), (root / B3_PATH).read_bytes(), raw)
    if hashlib.sha256(audit).hexdigest() != stdin_sha256:
        raise ValueError("frozen B7 stdin drift")
    if (pc.RSS_BYTES, pc.FREE_BYTES, pc.STREAM_BYTES) != (6*1024**3, 20*1024**3, 16*1024**2):
        raise ValueError("inherited limits drift")
    old_rss = pc.RSS_BYTES
    pc.RSS_BYTES = 24*1024**3
    budget = pc.Budget(seconds=870)
    complete = False
    error = None

    def interrupted(signum, _frame):
        raise InterruptedError(f"interrupted {signum}; no retry")

    previous = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    try:
        print(json.dumps({"rr03_b7_input": {"source_sha256": source_sha256,
            "stdin_sha256": stdin_sha256, "declaration_markers": names,
            "expected_b1_axioms": len(B1.OWNED), "expected_b3_axioms": len(B3.OWNED), "expected_b7_axioms": len(OWNED),
            "lean_memory_mib": 16384, "rss_ceiling_bytes": pc.RSS_BYTES}}, sort_keys=True), flush=True)
        budget.phase = "authenticated_cache_restore"
        budget.check()
        restore_supplement(root, budget)
        budget.phase = "no_build_dependency_preflight"
        pc.run_bounded(PREFLIGHT, budget)
        budget.phase = "owned_lean_audit"
        out = pc.run_bounded([LAKE, "env", LEAN, "--memory=16384", "--threads=1",
                              "-DElab.async=false", "-DstderrAsMessages=false", "--stdin"], budget, audit)
        results = parse_axioms(out)
        budget.check()
        complete = True
    except BaseException as exc:
        error = repr(exc)
        raise
    finally:
        for sig, handler in previous.items():
            signal.signal(sig, handler)
        pc.RSS_BYTES = old_rss
        print(json.dumps({"rr03_b7_accounting": {"completed": complete, "error": error,
            "phase": budget.phase, "elapsed_seconds": time.monotonic() - budget.started,
            "peak_observed_rss_bytes": budget.peak_observed_rss, "stream_bytes": budget.stream_bytes,
            "seconds_limit": 870, "lean_memory_mib": 16384, "rss_ceiling_bytes": 24*1024**3,
            "measurement": "sampled cooperative process group; not OS containment"}}, sort_keys=True), flush=True)
    print(json.dumps({"source_sha256": source_sha256, "stdin_sha256": stdin_sha256,
                      "owned_axioms": results, "registry_promotion": False}, sort_keys=True), flush=True)

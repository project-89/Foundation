"""Frozen B3 source assembly and one registered focused Lean qualification.

Source tests use synthetic axiom output, never a compiler or cache operation.
Only main() enters the separately authorized native formal run.
"""
import hashlib
import json
from pathlib import Path
import re
import signal
import time

from ..rr03_b1_controller_world_v1 import formal_check as B1

NAMESPACE = "Foundation.Rung0.RR03ReadMargin"
IMPORT = "import experiments.lm_core.substrate_hybrid.rr03_b1_controller_world_v1.BankController\n"
B1_PATH = "experiments/lm_core/substrate_hybrid/rr03_b1_controller_world_v1/BankController.lean"
B1_SHA = "c93576d21cad431040be454301bafc4b8b8fb0d6b74cca8ce65de4bcf01867c3"
OWNED = ("argument_bound", "positive_sample_refines", "positive_mean_formula",
         "positive_mean_is_actual_readout", "coordinate_cutoff_displacement",
         "mean_displacement_bound", "same_coordinates_same_mean", "disjoint_proposal_mean",
         "proposal_overlap_displacement", "step_mean_displacement", "run_mean_displacement",
         "cumulative_nonnegative", "same_tape_cutoff_identity", "zero_mean",
         "classify_true_iff", "classify_false_iff", "true_margin_preserved",
         "false_margin_preserved", "run_true_margin_preserved", "run_false_margin_preserved",
         "identical_population_opposite_margin_obstruction")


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


def assemble(b1_raw, b3_raw):
    if hashlib.sha256(b1_raw).hexdigest() != B1_SHA:
        raise ValueError("inherited B1 source drift")
    if B1.source_check(b1_raw.decode()) != b1_raw or source_check(b3_raw.decode()) != b3_raw:
        raise ValueError("source encoding")
    raw = b1_raw + b"\n" + b3_raw[len(IMPORT.encode()):]
    text = raw.decode()
    pattern = r"^(?=(?:abbrev|def|theorem|structure|inductive) ([A-Za-z_][A-Za-z_0-9]*))"
    names = re.findall(pattern, text, re.M)
    if len(names) != len(set(names)):
        raise ValueError("ambiguous declaration marker")

    def marker(name):
        return ('#eval do\n  let s ← IO.getStderr\n  s.putStrLn "RR03_B3_BEGIN ' +
                name + '"\n  s.flush\n\n')

    marked = re.sub(pattern, lambda m: marker(m[1]), text, flags=re.M)
    inverse = marked
    for name in names:
        block = marker(name)
        if inverse.count(block) != 1:
            raise ValueError("marker census")
        inverse = inverse.replace(block, "", 1)
    if inverse != text:
        raise ValueError("assembly inverse mismatch")
    return marked.encode(), names


def parse_axioms(stdout):
    results = B1.parse_axioms(stdout)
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
    raw = Path(__file__).with_name("ReadMargin.lean").read_bytes()
    if hashlib.sha256(raw).hexdigest() != source_sha256:
        raise ValueError("frozen B3 source drift")
    audit, names = assemble((root / B1_PATH).read_bytes(), raw)
    if hashlib.sha256(audit).hexdigest() != stdin_sha256:
        raise ValueError("frozen B3 stdin drift")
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
        print(json.dumps({"rr03_b3_input": {"source_sha256": source_sha256,
            "stdin_sha256": stdin_sha256, "declaration_markers": names,
            "expected_b1_axioms": len(B1.OWNED), "expected_b3_axioms": len(OWNED),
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
        print(json.dumps({"rr03_b3_accounting": {"completed": complete, "error": error,
            "phase": budget.phase, "elapsed_seconds": time.monotonic() - budget.started,
            "peak_observed_rss_bytes": budget.peak_observed_rss, "stream_bytes": budget.stream_bytes,
            "seconds_limit": 870, "lean_memory_mib": 16384, "rss_ceiling_bytes": 24*1024**3,
            "measurement": "sampled cooperative process group; not OS containment"}}, sort_keys=True), flush=True)
    print(json.dumps({"source_sha256": source_sha256, "stdin_sha256": stdin_sha256,
                      "owned_axioms": results, "registry_promotion": False}, sort_keys=True), flush=True)

"""One registered finite-rational Lean audit; source tests use synthetic output."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import time

NAMESPACE = "Foundation.Rung0.RR03ProjectedLearner"
OWNED = ("dot_comm", "dot_update", "certified_target", "certified_retention", "strict_progress",
    "truth_preserved", "latest_truth_step", "coordinate_headroom", "zero_direction", "conflicting_labels",
    "gain_bound", "acquired_true", "acquired_false", "live_not_future", "expired_not_live",
    "live_ages_bounded", "slot_bounded", "same_slot_live_unique", "expired_stays_expired",
    "shared_nonorthogonal_witness", "two_dual_certificates", "two_state_readouts", "two_state_bound",
    "two_state_revision")


def source_check(source):
    if not source.startswith("import Mathlib\n") or re.findall(r"^import .*", source, re.M) != ["import Mathlib"]:
        raise ValueError("import boundary")
    if re.search(r"\b(sorry|admit|native_decide|sorryAx)\b|^\s*(axiom|opaque|unsafe|partial)\b", source, re.M):
        raise ValueError("proof escape")
    if tuple(re.findall(r"^theorem ([A-Za-z_][A-Za-z_0-9]*)", source, re.M)) != OWNED:
        raise ValueError("theorem inventory")
    if tuple(re.findall(r"^#print axioms ([A-Za-z_][A-Za-z_0-9]*)$", source, re.M)) != OWNED:
        raise ValueError("axiom inventory")
    if any(not line.startswith("#print axioms ") for line in source.splitlines() if line.lstrip().startswith("#")):
        raise ValueError("unexpected command")
    return source.encode()


def assemble(source):
    raw = source_check(source)
    pattern = r"^(?=(?:abbrev|def|theorem) ([A-Za-z_][A-Za-z_0-9]*))"
    names = re.findall(pattern, source, re.M)
    if len(set(names)) != len(names):
        raise ValueError("duplicate declaration")
    def marker(name):
        return ('#eval do\n  let s ← IO.getStderr\n  s.putStrLn "RR03_B13_BEGIN ' + name +
                '"\n  s.flush\n\n')
    marked = re.sub(pattern, lambda match: marker(match[1]), source, flags=re.M)
    reverse = marked
    for name in names:
        if reverse.count(marker(name)) != 1:
            raise ValueError("marker count")
        reverse = reverse.replace(marker(name), "", 1)
    if reverse.encode() != raw:
        raise ValueError("nonreversible source assembly")
    return marked.encode(), names


def parse_axioms(stdout):
    allow = {"propext", "Classical.choice", "Quot.sound"}
    result = {}
    for name in OWNED:
        full = NAMESPACE + "." + name
        matches = re.findall(r"'" + re.escape(full) + r"' depends on axioms: \[([^\]]*)\]", stdout, re.S)
        empty = stdout.count(f"'{full}' does not depend on any axioms")
        if len(matches) + empty != 1:
            raise ValueError("missing/duplicate axiom result: " + full)
        axioms = {x.strip() for x in matches[0].split(",") if x.strip()} if matches else set()
        if not axioms <= allow:
            raise ValueError("disallowed axiom: " + full)
        result[full] = sorted(axioms)
    return result


def main(source_sha, assembly_sha):
    from ci import lean_cache
    from ..rr01_runtime_repair_v1 import cache, process_control as pc
    raw = Path(__file__).with_name("ProjectedLearner.lean").read_bytes()
    if sha256(raw).hexdigest() != source_sha:
        raise ValueError("formal source drift")
    audit, names = assemble(raw.decode())
    if sha256(audit).hexdigest() != assembly_sha:
        raise ValueError("formal assembly drift")
    old = pc.FREE_BYTES, pc.RSS_BYTES
    pc.FREE_BYTES, pc.RSS_BYTES = 5*1024**3, 24*1024**3
    budget = pc.Budget(seconds=870)
    complete, error = False, None

    def interrupted(signum, _):
        raise InterruptedError(f"signal {signum}; no automatic retry")

    previous = {sig: signal.signal(sig, interrupted) for sig in (signal.SIGINT, signal.SIGTERM)}
    try:
        budget.check()
        if any(k.startswith(("LEAN_", "LAKE_", "DYLD_")) or k == "ELAN_TOOLCHAIN" for k in os.environ):
            raise ValueError("unexpected toolchain/loader override")
        manifest, _ = cache.read_manifest()
        cache.authenticate(cache.TOOLCHAIN_ROOT, manifest["toolchain"])
        budget.phase = "authenticated_mathlib_no_build_preflight"
        def runner(argv, *, cwd, check):
            if tuple(argv) != lean_cache.PREFLIGHT_ARGV or Path(cwd).resolve() != Path.cwd().resolve() or check:
                raise ValueError("unexpected preflight")
            pc.run_bounded([cache.LAKE, *argv[1:]], budget)
            return subprocess.CompletedProcess(argv, 0)
        receipt = lean_cache.verify(Path.cwd().resolve(), runner=runner)
        print(json.dumps({"cache_identity": receipt["identity"], "foundation_supplement_needed": False,
                          "source_sha256": source_sha, "stdin_sha256": assembly_sha, "markers": names}), flush=True)
        budget.phase = "owned_lean_audit"
        stdout = pc.run_bounded([cache.LAKE, "env", cache.LEAN, "--memory=16384", "--threads=1",
            "-DElab.async=false", "-DstderrAsMessages=false", "--stdin"], budget, audit)
        axioms = parse_axioms(stdout)
        budget.check()
        complete = True
        print(json.dumps({"owned_axioms": axioms, "source_sha256": source_sha,
                          "registry_promotion": False, "oscillator_realization": False}), flush=True)
    except BaseException as exc:
        error = repr(exc)
        raise
    finally:
        for sig, handler in previous.items(): signal.signal(sig, handler)
        pc.FREE_BYTES, pc.RSS_BYTES = old
        print(json.dumps({"completed": complete, "error": error, "phase": budget.phase,
            "seconds": time.monotonic() - budget.started, "peak_observed_rss_bytes": budget.peak_observed_rss,
            "stream_bytes": budget.stream_bytes, "measurement": "cooperative process-group sampling"}), flush=True)

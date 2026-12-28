"""Ordinary change checks. Integration still requires the independent review gate."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
TRACKS = ("math", "governance", "living-mind")
VIEWS = ("generated/registry.yaml", "generated/bridge_audit.json", "generated/BRIDGE_AUDIT.md")
MATH_INPUTS = ("Foundation.lean", "lean-toolchain", "lakefile.toml", "lake-manifest.json",
               "AXIOM_ALLOWLIST.txt", "ci/check_math_views.py", *VIEWS)
# These exact outputs are checked by foundationctl render and the formal map
# builder. A routine proof handoff refreshes them without changing a runtime.
GOVERNANCE_VIEWS = (
    "generated/living_mind_status.md",
    "generated/living_mind_inventory.json",
    "experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json",
    "experiments/lm_core/reconciliation/formal_map/formal_declaration_map.tsv",
    "experiments/lm_core/reconciliation/FORMAL_DECLARATION_MAP_2026-08-07.md",
)
SHARED_CONTROLS = ("researchctl", "foundationctl", "governancectl", "foundation-hermes-adapter",
                   "ci/review_gate.py", "ci/review_smoke.py")
SHARED_AREAS = ("experiments/lm_core/command_center/", "experiments/lm_core/reconciliation/",
                "experiments/lm_core/tests/test_review_gate", "program/living_mind/", "generated/living_mind_")
PYTHON = sys.executable



# A scoped review is possible only for known, single-domain changes. Never use
# the topic, branch name, diff size or a caller-supplied list of changed files.
def integration_profile(repo, base, tip, packet_id=None):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=repo)

    if subprocess.run(["git", "merge-base", "--is-ancestor", base, tip], cwd=repo).returncode:
        return "full"
    raw = git("diff", "--raw", "--no-renames", "-z", base, tip, "--").split(b"\0")
    changes = {}
    for header, raw_path in zip(raw[:-1:2], raw[1::2], strict=True):
        old, new, _, _, status = header[1:].split()
        if (old, new) != (b"100755", b"100755") and {old, new} - {b"100644", b"000000"}:
            return "full"
        changes[raw_path.decode()] = status
    if not changes or "program/policy.json" in changes:
        return "full"
    if not git("ls-tree", base, "--", "program/policy.json"):
        return "full"
    policy = json.loads(git("show", base + ":program/policy.json")).get("certification", {})
    if policy.get("version") != 1:
        return "full"

    # The only program changes that can accompany scoped work are its own
    # registration, append-only handoffs and the exact recomputed views.
    packets = [p for p in changes if p.startswith("program/packets/")]
    if len(packets) > 1:
        return "full"
    if packets:
        path = packets[0]
        if changes[path] == b"D":
            return "full"
        packet = json.loads(git("show", tip + ":" + path))
        if (packet.get("stage") != "proposed" or packet.get("id") != Path(path).stem
                or (packet_id and packet_id != packet["id"])):
            return "full"
        packet_id = packet["id"]
        if changes[path] != b"A":
            prior = json.loads(git("show", base + ":" + path))
            mutable = {"history", "stage", "next_action"}
            if (prior.get("stage") != "scout" or
                    {k: v for k, v in prior.items() if k not in mutable} !=
                    {k: v for k, v in packet.items() if k not in mutable}):
                return "full"
    domains = set()
    for path, status in changes.items():
        if path in packets or path in GOVERNANCE_VIEWS or path in (
                "generated/program_status.md", "generated/program_graph.json"):
            continue
        if path.startswith("program/events/") and status == b"A" and path.endswith(".json"):
            event = json.loads(git("show", tip + ":" + path))
            if event.get("packet") == "OPS-INTAKE" and event.get("kind") == "handoff":
                continue
            if packet_id and event.get("packet") == packet_id:
                kind = event.get("kind")
                payload = event.get("payload", {})
                if (kind == "handoff" or
                        (kind == "decision" and payload.get("action") == "packet-created") or
                        (kind == "transition" and payload.get("to") == "proposed")):
                    continue
            return "full"
        if path in policy["guides"] or (path.startswith("docs/guides/") and path.endswith(".md")):
            domains.add("documentation" if status == b"M" else "organization")
        elif path in policy["navigation"]:
            domains.add("organization")
        elif path in VIEWS or path == "Foundation.lean" or (
                path.startswith("Foundation/Rung") and path.endswith(".lean")):
            domains.add("math")
        elif path.startswith("experiments/lm_core/organism/") and path.endswith(".py"):
            domains.add("living-mind")
        else:
            return "full"
    if "math" in domains:
        # These three files also feed a runtime adapter. Editing a linked
        # source requires its numerical checks, even with no Python diff.
        binding = "experiments/lm_core/adapters/u1_body_binding.json"
        if not git("ls-tree", base, "--", binding):
            return "full"
        basis = json.loads(git("show", base + ":" + binding))["formal_basis"]
        if any(row["path"] in changes for row in basis):
            return "full"
    if "organization" in domains:
        domains.discard("documentation")
    return domains.pop() if len(domains) == 1 else "full"


def integration_jobs(base, repo=ROOT):
    # A force push, initial push or unavailable base never earns reuse.
    if not base or subprocess.run(["git", "cat-file", "-e", base + "^{commit}"],
                                  cwd=repo, stderr=subprocess.DEVNULL).returncode:
        return ["integration"]
    profile = integration_profile(repo, base, "HEAD")
    if profile == "full":
        return ["integration"]
    return [profile, "currentness"]


def select(paths):
    selected = set()
    policy = json.loads((ROOT / "program/policy.json").read_bytes())["certification"]
    paths = set(paths)
    if paths.intersection((*SHARED_CONTROLS, "program/policy.json")):
        return list(TRACKS)
    if paths and all(p in policy["guides"] or p in policy["navigation"] or
                     (p.startswith("docs/guides/") and p.endswith(".md")) for p in paths):
        return ["organization"]
    for path in paths:
        if path == "Tools/OpaqueDefinitionAudit.lean":
            selected.update(("math", "living-mind"))
        elif path in MATH_INPUTS or path.startswith(("Foundation/", "Tools/")):
            selected.add("math")
        elif path in GOVERNANCE_VIEWS:
            selected.add("governance")
        elif path in SHARED_CONTROLS or path.startswith(SHARED_AREAS):
            selected.update(("governance", "living-mind"))
        elif path.startswith(("program/", "tests/", "generated/program_", "docs/referee_transcripts/")):
            selected.add("governance")
        elif path.startswith(("experiments/", "certs/")) or path == "docs/research/LIVING_MIND.md":
            selected.add("living-mind")
        else:
            # Shared CI, new top-level areas and unknown files fail towards more checks.
            return list(TRACKS)
    return [name for name in TRACKS if name in selected] or list(TRACKS)


def changed_paths(base, repo=ROOT):
    def git(*args):
        return subprocess.check_output(["git", *args], cwd=repo)

    revision = git("rev-parse", "--verify", "--end-of-options", base + "^{commit}").strip().decode()
    # Treat a rename as deletion plus addition, including across track boundaries.
    names = git("diff", "--name-only", "-z", "--no-renames", revision + "...HEAD", "--")
    names += git("diff", "--name-only", "-z", "--no-renames", "HEAD", "--")
    names += git("ls-files", "-z", "--others", "--exclude-standard")
    return {os.fsdecode(path) for path in names.split(b"\0") if path}


def commands(track, *, native=False):
    if track in ("documentation", "organization"):
        return [(PYTHON, "-I", "-B", "ci/verify_docs.py", track)]
    if track == "currentness":
        return [("./foundationctl", "check", "--strict"),
                ("./foundationctl", "render", "--check"),
                (PYTHON, "-I", "-B", "experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py", "--check")]
    if track == "math":
        # Refresh a warm native executable through Lake before using it. A
        # checkout with only oleans can run the same source without C builds.
        return [
            ("git", "ls-files", "--error-unmatch", "--", *VIEWS),
            (PYTHON, "-I", "-S", "ci/lean_cache.py", "verify"),
            ("lake", "--no-cache", "build"),
            ("lake", "env", "lean", "Tools/OpaqueDefinitionAudit.lean"),
            *([("lake", "--no-cache", "build", "gen_views")] if native else []),
            ("lake", "env", PYTHON, "-I", "-S", "ci/check_math_views.py",
             *(["--native"] if native else [])),
        ]
    if track == "governance":
        return [
            (PYTHON, "-m", "unittest", "experiments.lm_core.tests.test_review_gate"),
            ("./foundationctl", "check", "--strict"),
            ("./foundationctl", "render", "--check"),
            ("./researchctl", "hypotheses", "--check", "--json"),
            ("./researchctl", "backlog", "check", "--json"),
            (PYTHON, "-I", "-B", "experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py", "--check"),
            (PYTHON, "-m", "unittest", "discover", "-s", "tests", "-p", "test_foundationctl*.py"),
        ]
    if track == "living-mind":
        return [
            ("experiments/lm_core/run_exact_python.sh", "-c", "pass"),
            (PYTHON, "experiments/lm_core/render_status.py", "--check"),
            (PYTHON, "ci/run_living_mind_unittest.py", "discover", "-s", "experiments/lm_core/tests", "-p", "test_*.py"),
            *((PYTHON, "certs/" + script) for script in (
                "n2_strict_minima/test_checker.py", "R0_value/r0_cert.py", "clr_repulsion/repel_cert.py",
                "alpha_readout/alpha_cert.py", "noise_band/noise_band_cert.py", "bessel_ratios/bessel_ratios_cert.py",
                "lt03_decalibration/decalibration_cert.py", "annealed_extinction/annealed_extinction_cert.py",
                "binding_verdict/verdict_record_cert.py", "edge_memory_instrument/instrument_cert.py",
                "edge_verdicts/verdict_record_cert.py",
            )),
        ]
    raise ValueError(track)


def run(track):
    start = time.monotonic()
    native = track == "math" and (ROOT / ".lake/build/bin/gen_views").is_file()
    for argv in commands(track, native=native):
        print(f"[{track}] {' '.join(argv)}", flush=True)
        before = time.monotonic()
        subprocess.run(argv, check=True, cwd=ROOT, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
        print(f"[{track}] {time.monotonic() - before:.1f}s", flush=True)
    print(f"{track} checks passed in {time.monotonic() - start:.1f}s. No certification issued.", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--track", choices=(*TRACKS, "documentation", "organization", "currentness"))
    source.add_argument("--integration-base", help="Print the push job matrix for this exact main update")
    source.add_argument("--base", help="Compare with the merge base, including local changes")
    parser.add_argument("--plan", action="store_true", help="Print selected tracks as JSON without running them")
    args = parser.parse_args()
    if args.integration_base is not None:
        print(json.dumps(integration_jobs(args.integration_base)))
        return 0
    if args.track:
        tracks = [args.track]
    else:
        paths = changed_paths(args.base)
        tracks = select(paths)
        # A clean PR may include the narrowly defined packet and generated
        # files accompanying an ordinary guide edit. Do not drop local edits.
        if not subprocess.check_output(["git", "status", "--porcelain", "-z"], cwd=ROOT):
            base = subprocess.check_output(["git", "merge-base", args.base, "HEAD"],
                                           cwd=ROOT, text=True).strip()
            profile = integration_profile(ROOT, base, "HEAD")
            if profile in ("documentation", "organization"):
                tracks = [profile, "currentness"]
    if args.plan:
        print(json.dumps(tracks))
        return
    for track in tracks:
        run(track)


if __name__ == "__main__":
    try:
        main()
    except subprocess.CalledProcessError as exc:
        sys.exit(f"Verification stopped: {exc}")

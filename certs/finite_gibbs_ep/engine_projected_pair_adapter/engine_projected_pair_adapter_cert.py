#!/usr/bin/env python3
"""Certify an apply-ready projected-pair adapter candidate, not production integration.

The certificate pins the unified patch and clean runtime object identities, requires
the compiled harness's candidate method and EP helper to occur byte-for-byte in the
patch additions, compares rustc opt0/opt3 outputs, and kills ten source mutants in
both profiles. Full-crate clean-archive test results are recorded as a separate local
observation; this portable certificate does not possess or modify the parent runtime.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


SCHEMA = "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-CANDIDATE-V1"
PASS_TOKEN = "ENGINE-PROJECTED-PAIR-ADAPTER-CANDIDATE-PASS"

BASE_COMMIT = "8fead7f0ab1a9170225e3b14f7ad38b9bba31f72"
BASE_TREE = "dbb0c371259e40b00e7e48ab98c400bc6f7f0294"
FIELDS_BLOB = "514a5eedcd4de3828f1ef80b5e885c7a591224d3"
FIELDS_BASE_SHA256 = "64509012a9c4616d7778aa10f4fc8d8a99a3f2151cf24a6ce0c27dfd867a677d"
PARALLEL_BLOB = "ac62d4f34fec3fa35c73f3fa70432061d57e97bb"
PARALLEL_BASE_SHA256 = "93850e14c2cb0fa3198329ced06dd3af451f56ab202a5c46d31efc48b93837ec"
GRAPH_BLOB = "2f2f3010a0837edf1df23d2ded9bb70e7f7ab739"
GRAPH_BASE_SHA256 = "1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06"

PATCH_SHA256 = "0d3d43794c4311ba5e84393ba185a495f46b5349383ddd070d9054272eb292a1"
HARNESS_SHA256 = "f87b896be38e7dd8e9fb0377b38ee39a6b9139a29a18d96050b7778fba1f3eb5"
FIELDS_CANDIDATE_SHA256 = "15a576015c1a81e599c4c6c05e5b7e85617d44477251cd0bbc173c2fa72c5e1e"
PARALLEL_CANDIDATE_SHA256 = "a2298732c3a304a015128c660f12403de265587ffe0d9678a71f834eacb90edc"

METHOD_BEGIN = b"// FOUNDATION-PAIR-ADAPTER-METHOD-BEGIN\n"
METHOD_END = b"// FOUNDATION-PAIR-ADAPTER-METHOD-END"
HELPER_BEGIN = b"// FOUNDATION-PAIR-ADAPTER-HELPER-BEGIN\n"
HELPER_END = b"// FOUNDATION-PAIR-ADAPTER-HELPER-END"

EXPECTED_STDOUT = (
    "PAIR-ADAPTER-WITNESS-V1 "
    "safe=C:2:2 "
    "safe_fast=3ec00000,3ec00000,3f800000,3f800000 "
    "unchanged=U:1 "
    "rail=R:FastAsymmetry:1 "
    "slow=R:SlowAsymmetry "
    "delta=R:DeltaAsymmetry "
    "signed_zero=R:DeltaAsymmetry "
    "late=R:NonFiniteInput:1 "
    "stored_nan=R:NonFiniteInput:1 "
    "overflow=R:NonFiniteIntermediate:1 "
    "reverse=R:ReverseMap "
    "shape=R:Shape "
    "bounds=R:Bounds "
    "write_set=1 "
    "telemetry_reject=R:NonFiniteInput:0:0:1 "
    "telemetry_apply=C:1:1:1:1:1:3ec00000,3ec00000\n"
).encode("ascii")


class CertificateFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CertificateFailure(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_marked(source: bytes, begin: bytes, end: bytes, label: str) -> bytes:
    require(source.count(begin) == 1, f"{label}: begin marker drift")
    require(source.count(end) == 1, f"{label}: end marker drift")
    start = source.index(begin) + len(begin)
    stop = source.index(end, start)
    return source[start:stop]


def patch_additions(patch_text: str) -> dict[str, str]:
    additions: dict[str, list[str]] = {}
    current: str | None = None
    for line in patch_text.splitlines(keepends=True):
        if line.startswith("+++ b/"):
            current = line[len("+++ b/") :].strip()
            additions.setdefault(current, [])
            continue
        if line.startswith("--- a/") or line.startswith("@@"):
            continue
        if current is not None and line.startswith("+"):
            additions[current].append(line[1:])
    return {path: "".join(lines) for path, lines in additions.items()}


def verify_patch(patch: bytes, harness: bytes) -> dict[str, str]:
    require(sha256(patch) == PATCH_SHA256, "apply-ready patch hash drift")
    require(sha256(harness) == HARNESS_SHA256, "harness hash drift")
    text = patch.decode("utf-8")
    require(
        text.count("--- a/src/fields.rs") == 1
        and text.count("+++ b/src/fields.rs") == 1
        and text.count("--- a/src/parallel.rs") == 1
        and text.count("+++ b/src/parallel.rs") == 1,
        "patch target set drift",
    )
    require(text.count("\n--- a/src/") == 1, "patch modifies more than two source files")
    additions = patch_additions(text)
    require(set(additions) == {"src/fields.rs", "src/parallel.rs"}, "added-path set drift")

    method = extract_marked(harness, METHOD_BEGIN, METHOD_END, "candidate method")
    helper = extract_marked(harness, HELPER_BEGIN, HELPER_END, "EP helper")
    enum_start = harness.index(b"#[derive(Clone, Copy, Debug, PartialEq, Eq)]\npub enum ProjectedPairReject")
    enum_stop = harness.index(b"#[derive(Clone)]\nstruct CouplingField", enum_start)
    enums = harness[enum_start:enum_stop]
    require(method.decode("utf-8") in additions["src/fields.rs"], "method differs from patch")
    require(enums.decode("utf-8") in additions["src/fields.rs"], "disposition enums differ")
    # The helper's final brace is an unchanged context line in the unified
    # patch, so compare every added byte and then pin that exact context seam.
    helper_added = helper.removesuffix(b"    }\n")
    require(helper_added != helper, "EP helper closing-brace shape drift")
    require(helper_added.decode("utf-8") in additions["src/parallel.rs"], "EP helper differs from patch")
    require("+        disposition\n     }\n" in text, "EP helper context closure drift")

    for sentinel in (
        "+    ep_write_rejections: u64,",
        "+    ep_last_write_disposition: Option<ProjectedPairDisposition>,",
        "+        self.ep_last_write_disposition = None;",
        "+            .take(ne)",
        "+        self.ep_commit_projected_deltas(&deltas);",
        "-            self.coupling.apply_dk_fast(e, dk);",
        "-            self.ep_fired_edge[e] = true;",
    ):
        require(sentinel in text, f"missing callsite sentinel: {sentinel}")
    require(
        "-            self.coupling.apply_dk_fast(e, dk);" in text
        and "+            self.coupling.apply_dk_fast(e, dk);" not in text,
        "old scalar EP call survived patch",
    )
    return {
        "method_sha256": sha256(method),
        "helper_sha256": sha256(helper),
        "enum_sha256": sha256(enums),
    }


def run(command: list[str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def compile_and_run(source: bytes, optimization: int, directory: Path, name: str) -> bytes:
    source_path = directory / f"{name}.rs"
    binary_path = directory / name
    source_path.write_bytes(source)
    compiled = run(
        [
            "rustc",
            str(source_path),
            "--edition=2021",
            "-C",
            f"opt-level={optimization}",
            "-C",
            "debuginfo=0",
            "-o",
            str(binary_path),
        ]
    )
    require(compiled.returncode == 0, f"{name} opt{optimization} failed to compile")
    executed = run([str(binary_path)])
    require(executed.returncode == 0, f"{name} opt{optimization} failed to execute")
    require(not executed.stderr, f"{name} opt{optimization} wrote stderr")
    return executed.stdout


MUTATIONS: tuple[tuple[str, bytes, bytes], ...] = (
    (
        "slow-asymmetry-guard-disabled",
        b"if slow.to_bits() != reverse_slow.to_bits() {",
        b"if false {",
    ),
    (
        "fast-asymmetry-guard-disabled",
        b"if fast.to_bits() != reverse_fast.to_bits() {",
        b"if false {",
    ),
    (
        "delta-asymmetry-guard-disabled",
        b"if delta.to_bits() != reverse_delta.to_bits() {",
        b"if false {",
    ),
    (
        "total-clamp-disabled",
        b"let projected_total = raw_total.clamp(self.k_min, self.k_max);",
        b"let projected_total = raw_total;",
    ),
    (
        "overflow-guard-disabled",
        b"if !updated_fast.is_finite() || !raw_total.is_finite() {",
        b"if false {",
    ),
    (
        "early-partial-commit",
        b"plans.push((edge, reverse_edge, planned_fast, changed));",
        b"self.k_fast[edge] = planned_fast;\n            self.k_fast[reverse_edge] = planned_fast;\n            plans.push((edge, reverse_edge, planned_fast, changed));",
    ),
    (
        "one-sided-commit",
        b"self.k_fast[reverse_edge] = planned_fast;",
        b"let _ = reverse_edge;",
    ),
    (
        "invocation-means-fired",
        b"if disposition.applied() {",
        b"if true {",
    ),
    (
        "changed-disposition-always-unchanged",
        b"if changed_pairs == 0 {",
        b"if true {",
    ),
    (
        "finite-input-preflight-disabled",
        b"""if !slow.is_finite()
                || !reverse_slow.is_finite()
                || !fast.is_finite()
                || !reverse_fast.is_finite()
                || !delta.is_finite()
                || !reverse_delta.is_finite()
            {
                return Rejected(NonFiniteInput);
            }""",
        b"""if false {
                return Rejected(NonFiniteInput);
            }""",
    ),
)


def verify_mutants(harness: bytes, directory: Path) -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for mutation_id, old, new in MUTATIONS:
        require(harness.count(old) == 1, f"{mutation_id}: mutation sentinel drift")
        mutant = harness.replace(old, new, 1)
        profile_results: dict[str, str] = {}
        for optimization in (0, 3):
            stdout = compile_and_run(
                mutant,
                optimization,
                directory,
                f"mutant-{mutation_id}-opt{optimization}",
            )
            require(stdout != EXPECTED_STDOUT, f"{mutation_id}: survived opt{optimization}")
            profile_results[f"opt{optimization}"] = sha256(stdout)
        records.append(
            {
                "id": mutation_id,
                "mutant_sha256": sha256(mutant),
                "killed_output_sha256": profile_results,
            }
        )
    return records


def parse_witness(stdout: bytes) -> dict[str, str]:
    tokens = stdout.decode("ascii").strip().split()
    require(tokens and tokens[0] == "PAIR-ADAPTER-WITNESS-V1", "witness schema drift")
    fields: dict[str, str] = {}
    for token in tokens[1:]:
        require(token.count("=") == 1, f"malformed witness token: {token}")
        key, value = token.split("=", 1)
        require(key not in fields, f"duplicate witness key: {key}")
        fields[key] = value
    expected_keys = {
        "safe",
        "safe_fast",
        "unchanged",
        "rail",
        "slow",
        "delta",
        "signed_zero",
        "late",
        "stored_nan",
        "overflow",
        "reverse",
        "shape",
        "bounds",
        "write_set",
        "telemetry_reject",
        "telemetry_apply",
    }
    require(set(fields) == expected_keys, "witness key-set drift")
    return fields


def main() -> int:
    directory = Path(__file__).resolve().parent
    patch_path = directory / "engine_projected_pair_adapter.patch"
    harness_path = directory / "engine_projected_pair_adapter_harness.rs"
    patch = patch_path.read_bytes()
    harness = harness_path.read_bytes()
    block_hashes = verify_patch(patch, harness)

    rustc = run(["rustc", "-vV"])
    require(rustc.returncode == 0, "rustc unavailable")
    rustc_identity = rustc.stdout.decode("ascii").strip().splitlines()

    with tempfile.TemporaryDirectory(prefix="foundation-pair-adapter-cert-") as temporary:
        temp = Path(temporary)
        opt0 = compile_and_run(harness, 0, temp, "adapter-opt0")
        opt3 = compile_and_run(harness, 3, temp, "adapter-opt3")
        require(opt0 == opt3, "opt0/opt3 witness bytes differ")
        require(opt0 == EXPECTED_STDOUT, "candidate witness drift")
        mutants = verify_mutants(harness, temp)

    witness = parse_witness(opt0)
    record = {
        "schema": SCHEMA,
        "verdict": "apply-ready-candidate-not-production-integration",
        "base_runtime": {
            "commit": BASE_COMMIT,
            "tree": BASE_TREE,
            "fields": {"git_blob": FIELDS_BLOB, "sha256": FIELDS_BASE_SHA256},
            "parallel": {"git_blob": PARALLEL_BLOB, "sha256": PARALLEL_BASE_SHA256},
            "graph": {"git_blob": GRAPH_BLOB, "sha256": GRAPH_BASE_SHA256},
        },
        "candidate": {
            "patch_sha256": sha256(patch),
            "harness_sha256": sha256(harness),
            "fields_after_patch_sha256": FIELDS_CANDIDATE_SHA256,
            "parallel_after_patch_sha256": PARALLEL_CANDIDATE_SHA256,
            **block_hashes,
        },
        "compiler": rustc_identity,
        "optimization_profiles": [0, 3],
        "outputs_byte_identical": True,
        "witness": witness,
        "mutants_killed_in_both_profiles": mutants,
        "clean_archive_validation": {
            "status": "locally-observed; not replayed by this portable certificate",
            "command": "cargo test --locked --no-default-features --lib",
            "focused_projected_pair_tests": {"passed": 5, "failed": 0},
            "full_library_tests": {"passed": 432, "failed": 0},
            "existing_warnings": 14,
        },
        "scope_limits": [
            "patch is not applied to or merged into the production runtime",
            "full-crate result comes from a temporary clean git archive on this host",
            "portable certificate compiles the exact cross-checked candidate blocks in a minimal carrier",
            "no finite-depth gradient, retention, language, architecture-rung, or living-mind claim",
        ],
    }
    print(json.dumps(record, sort_keys=True, separators=(",", ":")))
    print(PASS_TOKEN)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CertificateFailure, OSError) as error:
        print(f"ENGINE-PROJECTED-PAIR-ADAPTER-CANDIDATE-FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)

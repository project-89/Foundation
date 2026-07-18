#!/usr/bin/env python3
"""Reject the pinned clean engine scalar writer as a reciprocal transaction.

This certificate is intentionally negative evidence.  It compiles the exact
`apply_dk_fast` excerpt embedded in the sibling Rust harness at optimization levels 0
and 3, requires byte-identical output, and checks four concrete unsafe witnesses plus
one silent-skip observation.  A strict pair-preflight rescue control must reject all
four unsafe inputs while accepting one ordinary reciprocal input, preventing an
always-reject oracle from passing.

The certificate does not build the parent runtime, prove IEEE-754 in Lean, or claim
that the whole engine is invalid.  Its verdict is only that this exact scalar method
cannot serve as the projected reciprocal transaction specified by Foundation.
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path


SCHEMA = "FOUNDATION-ENGINE-PROJECTED-WRITER-REJECTION-V1"
PASS_TOKEN = "CURRENT-ENGINE-PROJECTED-WRITER-REJECTED-PASS"

# Clean Git-object provenance observed read-only in the parent wayfaring repository.
# The content-addressed blob and byte hashes, rather than a moving branch name, define
# the audited source object.
FIELDS_GIT_BLOB = "514a5eedcd4de3828f1ef80b5e885c7a591224d3"
FIELDS_BLOB_SHA256 = (
    "64509012a9c4616d7778aa10f4fc8d8a99a3f2151cf24a6ce0c27dfd867a677d"
)
PARALLEL_GIT_BLOB = "ac62d4f34fec3fa35c73f3fa70432061d57e97bb"
PARALLEL_BLOB_SHA256 = (
    "93850e14c2cb0fa3198329ced06dd3af451f56ab202a5c46d31efc48b93837ec"
)
EXCERPT_SHA256 = "ede73871604ff138fe4eb079189f15d38c4b06dd649cf15eaa7e66709f1621e6"
BEGIN = b"// FOUNDATION-PINNED-ENGINE-EXCERPT-BEGIN\n"
END = b"// FOUNDATION-PINNED-ENGINE-EXCERPT-END"
CALLSITE_SHA256 = "1b5bf7aeaed091442afb53cf0707bbd396d923adaf34e9967bd894da3d2fa67b"
CALLSITE_BEGIN = b"/* FOUNDATION-PINNED-EP-CALLSITE-BEGIN\n"
CALLSITE_END = b"FOUNDATION-PINNED-EP-CALLSITE-END */"


class CertificateFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CertificateFailure(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def extract_pinned_excerpt(source: bytes) -> bytes:
    require(source.count(BEGIN) == 1, "missing or repeated excerpt begin marker")
    require(source.count(END) == 1, "missing or repeated excerpt end marker")
    start = source.index(BEGIN) + len(BEGIN)
    stop = source.index(END, start)
    excerpt = source[start:stop]
    require(sha256(excerpt) == EXCERPT_SHA256, "pinned engine excerpt hash drift")
    require(b"if dk.is_finite()" in excerpt, "finite-delta guard missing")
    require(b"self.k_fast[e] += dk;" in excerpt, "scalar write missing")
    require(b"silently skip" in excerpt, "silent-skip source marker missing")
    signature = next(line for line in excerpt.splitlines() if b"fn apply_dk_fast" in line)
    require(b"->" not in signature, "method unexpectedly acquired a disposition return")

    # Planted byte-drift control: changing the admission predicate must invalidate the
    # content pin.  This checks that the hash gate is live rather than tautological.
    drifted = excerpt.replace(b"if dk.is_finite()", b"if true", 1)
    require(drifted != excerpt, "byte-drift control did not mutate source")
    require(sha256(drifted) != EXCERPT_SHA256, "byte-drift control escaped hash pin")
    return excerpt


def extract_pinned_callsite(source: bytes) -> bytes:
    require(source.count(CALLSITE_BEGIN) == 1, "missing or repeated callsite begin marker")
    require(source.count(CALLSITE_END) == 1, "missing or repeated callsite end marker")
    start = source.index(CALLSITE_BEGIN) + len(CALLSITE_BEGIN)
    stop = source.index(CALLSITE_END, start)
    callsite = source[start:stop]
    require(sha256(callsite) == CALLSITE_SHA256, "pinned ep_window callsite hash drift")
    require(b"for e in 0..ne" in callsite, "independent half-edge loop missing")
    require(b"self.ep_fired_edge[e] = true;" in callsite, "fired marker missing")
    require(b"self.ep_updates += 1;" in callsite, "update telemetry marker missing")
    drifted = callsite.replace(b"self.ep_fired_edge[e] = true;", b"/* disposition required */", 1)
    require(drifted != callsite, "callsite byte-drift control did not mutate source")
    require(sha256(drifted) != CALLSITE_SHA256, "callsite byte drift escaped hash pin")
    return callsite


def run_checked(command: list[str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def compile_and_run(source_path: Path, optimization: int, output_path: Path) -> bytes:
    run_checked(
        [
            "rustc",
            str(source_path),
            "--edition=2021",
            "-C",
            f"opt-level={optimization}",
            "-C",
            "debuginfo=0",
            "-o",
            str(output_path),
        ]
    )
    completed = run_checked([str(output_path)])
    require(not completed.stderr, f"opt{optimization} witness wrote stderr")
    return completed.stdout


def parse_witness(stdout: bytes) -> dict[str, str]:
    try:
        tokens = stdout.decode("ascii").strip().split()
    except UnicodeDecodeError as error:
        raise CertificateFailure("witness output is not ASCII") from error
    require(tokens and tokens[0] == "ENGINE-PROJECTED-WRITER-WITNESS-V1", "schema drift")
    result: dict[str, str] = {}
    for token in tokens[1:]:
        require(token.count("=") == 1, f"malformed witness token: {token}")
        key, value = token.split("=", 1)
        require(key not in result, f"duplicate witness key: {key}")
        result[key] = value
    require(
        set(result)
        == {
            "rail_pre",
            "rail_post",
            "partial_post",
            "stored_nan",
            "overflow_post",
            "silent_post",
        },
        "witness field set drift",
    )
    return result


def bits(value: float) -> int:
    return struct.unpack(">I", struct.pack(">f", value))[0]


def f32(value: float) -> float:
    try:
        return struct.unpack(">f", struct.pack(">f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def strict_pair_accepts(
    slow: tuple[float, float],
    fast: tuple[float, float],
    delta: tuple[float, float],
    lower: float,
    upper: float,
) -> bool:
    """Tiny independent rescue oracle for total-preflight, pair-once admission."""

    scalars = (*slow, *fast, *delta, lower, upper)
    if not all(math.isfinite(value) for value in scalars) or not lower < upper:
        return False
    if bits(slow[0]) != bits(slow[1]):
        return False
    if bits(fast[0]) != bits(fast[1]):
        return False
    if bits(delta[0]) != bits(delta[1]):
        return False

    planned: list[float] = []
    for edge in range(2):
        updated_fast = f32(fast[edge] + delta[edge])
        raw_total = f32(slow[edge] + updated_fast)
        if not math.isfinite(updated_fast) or not math.isfinite(raw_total):
            return False
        projected = max(lower, min(upper, raw_total))
        residual = f32(projected - slow[edge])
        post_total = f32(slow[edge] + residual)
        if not math.isfinite(residual) or not math.isfinite(post_total):
            return False
        planned.append(residual)
    return bits(planned[0]) == bits(planned[1])


def check_witness(result: dict[str, str]) -> dict[str, object]:
    expected = {
        "rail_pre": "41200000,41200000",
        "rail_post": "40a00000,41200000",
        "partial_post": "3ec00000,3f000000",
        "stored_nan": "1",
        "overflow_post": "41200000",
        "silent_post": "3e800000",
    }
    require(result == expected, f"binary32 witness drift: {result!r}")

    rescue_rejections = {
        "rail_hidden_components": not strict_pair_accepts(
            (0.0, 0.0), (20.0, 30.0), (-15.0, -15.0), 0.0, 10.0
        ),
        "partial_nonfinite_delta": not strict_pair_accepts(
            (0.0, 0.0), (0.5, 0.5), (-0.125, math.nan), 0.0, 1.0
        ),
        "stored_nonfinite": not strict_pair_accepts(
            (0.0, 0.0), (math.nan, math.nan), (0.0, 0.0), 0.0, 1.0
        ),
        "finite_operand_overflow": not strict_pair_accepts(
            (0.0, 0.0), (f32(float.fromhex("0x1.fffffep127")),) * 2,
            (f32(float.fromhex("0x1.fffffep127")),) * 2, 0.0, 10.0
        ),
    }
    require(all(rescue_rejections.values()), "strict rescue oracle admitted unsafe control")
    rescue_accepts_safe = strict_pair_accepts(
        (0.0, 0.0), (0.5, 0.5), (-0.125, -0.125), 0.0, 1.0
    )
    require(rescue_accepts_safe, "strict rescue oracle rejects every input")
    return {
        "unsafe_witnesses": 4,
        "silent_no_disposition_observations": 1,
        "rescue_rejections": rescue_rejections,
        "rescue_accepts_safe_pair": rescue_accepts_safe,
    }


def main() -> int:
    source_path = Path(__file__).with_name("engine_projected_update_rejection.rs")
    source = source_path.read_bytes()
    excerpt = extract_pinned_excerpt(source)
    callsite = extract_pinned_callsite(source)
    require(shutil.which("rustc") is not None, "rustc not found")
    rustc_version = run_checked(["rustc", "--version"]).stdout.decode("ascii").strip()

    with tempfile.TemporaryDirectory(prefix="foundation-engine-writer-rejection-") as tmp:
        tmp_path = Path(tmp)
        opt0 = compile_and_run(source_path, 0, tmp_path / "witness-opt0")
        opt3 = compile_and_run(source_path, 3, tmp_path / "witness-opt3")

    require(opt0 == opt3, "opt0 and opt3 witness bytes differ")
    result = parse_witness(opt0)
    controls = check_witness(result)
    record = {
        "schema": SCHEMA,
        "verdict": "reject-current-scalar-writer-as-projected-reciprocal-transaction",
        "pinned_source": {
            "fields_git_blob": FIELDS_GIT_BLOB,
            "fields_blob_sha256": FIELDS_BLOB_SHA256,
            "parallel_git_blob": PARALLEL_GIT_BLOB,
            "parallel_blob_sha256": PARALLEL_BLOB_SHA256,
            "method_excerpt_sha256": sha256(excerpt),
            "ep_window_callsite_sha256": sha256(callsite),
            "harness_sha256": sha256(source),
        },
        "rustc": rustc_version,
        "optimization_profiles": [0, 3],
        "outputs_byte_identical": True,
        "witness": result,
        "controls": controls,
        "scope_limits": [
            "exact method excerpt compiled in a self-contained carrier",
            "ep_window callsite bytes are hash-checked but the full parent crate is not compiled here",
            "Lean counterexamples use exact reals rather than an f32 semantics",
            "negative evidence does not establish that the whole engine is invalid",
        ],
    }
    print(json.dumps(record, sort_keys=True, separators=(",", ":")))
    print(PASS_TOKEN)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CertificateFailure, OSError, subprocess.CalledProcessError) as error:
        print(f"CURRENT-ENGINE-PROJECTED-WRITER-REJECTED-FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)

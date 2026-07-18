#!/usr/bin/env python3
"""Independent fixed-domain certificate for the standalone projected f32 writer.

The Rust source beside this file is compiled directly with ``rustc`` at optimization
levels 0 and 3.  Both binaries must produce the same complete receipt for a dyadic
fixture covering an interior write, both rails, reciprocal halves, and an inactive
canary.  Python replays every binary32 operation in the declared source order and
compares raw words, topology, disposition, and frozen-block witnesses.

This certifies only these content-addressed standalone bytes on this finite fixture and
negative-control domain.  It is not a Lean proof of IEEE-754, a production-engine test,
or evidence that the measured contrast is a correct loss gradient.
"""

from __future__ import annotations

from dataclasses import dataclass
import copy
import hashlib
import json
import math
from pathlib import Path
import shutil
import struct
import subprocess
import tempfile
from typing import Callable


INPUT_SCHEMA = "FOUNDATION-PRU-F32-V1"
OUTPUT_SCHEMA = "FOUNDATION-PRU-F32-RECEIPT-V1"
PASS_TOKEN = "PROJECTED-RECIPROCAL-F32-PASS"
FROZEN_NAMES = ("overlay", "successor", "omega", "target", "readout")
NAN_BITS = 0x7FC00000
INF_BITS = 0x7F800000
MAX_BITS = 0x7F7FFFFF


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(payload: bytes) -> str:
    return hashlib.sha256(payload).hexdigest()


def hex32(word: int) -> str:
    return f"{word:08x}"


def from_bits(word: int) -> float:
    return struct.unpack(">f", struct.pack(">I", word))[0]


def f32(value: float) -> float:
    try:
        return struct.unpack(">f", struct.pack(">f", value))[0]
    except OverflowError:
        return math.copysign(math.inf, value)


def to_bits(value: float) -> int:
    return struct.unpack(">I", struct.pack(">f", f32(value)))[0]


def fadd(left: float, right: float) -> float:
    return f32(left + right)


def fsub(left: float, right: float) -> float:
    return f32(left - right)


def fmul(left: float, right: float) -> float:
    return f32(left * right)


def fdiv(left: float, right: float) -> float:
    return f32(left / right)


def fclamp(value: float, lower: float, upper: float) -> float:
    if value < lower:
        return lower
    if value > upper:
        return upper
    return value


@dataclass
class Edge:
    src: int
    dst: int
    reverse: int
    active: int
    slow: int
    fast: int
    minus: int
    plus: int


@dataclass
class Fixture:
    node_count: int
    beta: int
    eta: int
    lower: int
    upper: int
    frozen: list[str]
    edges: list[Edge]


def bits(value: float) -> int:
    return to_bits(value)


def acceptance_fixture() -> Fixture:
    src = [0, 1, 1, 2, 2, 3, 3, 4]
    dst = [1, 0, 2, 1, 3, 2, 4, 3]
    reverse = [1, 0, 3, 2, 5, 4, 7, 6]
    active = [1, 1, 1, 1, 1, 1, 0, 0]
    slow = [0.25, 0.25, 0.75, 0.75, 0.25, 0.25, 0.5, 0.5]
    fast = [0.5, 0.5, 0.125, 0.125, -0.125, -0.125, 0.0625, 0.0625]
    minus = [0.75, 0.75, 0.0, 0.0, 1.0, 1.0, 0.5, 0.5]
    plus = [0.25, 0.25, 1.0, 1.0, 0.0, 0.0, -0.5, -0.5]
    edges = [
        Edge(
            src[index],
            dst[index],
            reverse[index],
            active[index],
            bits(slow[index]),
            bits(fast[index]),
            bits(minus[index]),
            bits(plus[index]),
        )
        for index in range(len(src))
    ]
    frozen = [sha256(f"foundation-frozen:{name}:v1".encode()) for name in FROZEN_NAMES]
    return Fixture(
        node_count=5,
        beta=bits(0.25),
        eta=bits(0.125),
        lower=bits(0.0),
        upper=bits(1.0),
        frozen=frozen,
        edges=edges,
    )


def encode_fixture(fixture: Fixture) -> str:
    header = " ".join(
        [
            INPUT_SCHEMA,
            str(len(fixture.edges)),
            str(fixture.node_count),
            hex32(fixture.beta),
            hex32(fixture.eta),
            hex32(fixture.lower),
            hex32(fixture.upper),
            *fixture.frozen,
        ]
    )
    rows = [
        " ".join(
            [
                str(edge.src),
                str(edge.dst),
                str(edge.reverse),
                str(edge.active),
                hex32(edge.slow),
                hex32(edge.fast),
                hex32(edge.minus),
                hex32(edge.plus),
            ]
        )
        for edge in fixture.edges
    ]
    return "\n".join([header, *rows]) + "\n"


@dataclass(frozen=True)
class RunResult:
    returncode: int
    stdout: str
    stderr: str
    input_sha256_before: str
    input_sha256_after: str


def run_binary(binary: Path, payload: str, directory: Path, label: str) -> RunResult:
    input_path = directory / f"{label}.txt"
    input_path.write_text(payload, encoding="ascii")
    before = sha256(input_path.read_bytes())
    completed = subprocess.run(
        [str(binary), str(input_path)],
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    after = sha256(input_path.read_bytes())
    require(before == after, f"{label}: candidate mutated its input file")
    return RunResult(completed.returncode, completed.stdout, completed.stderr, before, after)


def compile_source(source: Path, output: Path, opt_level: int) -> None:
    completed = subprocess.run(
        [
            "rustc",
            "--edition=2021",
            "-C",
            f"opt-level={opt_level}",
            "-C",
            "debuginfo=0",
            "-o",
            str(output),
            str(source),
        ],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    require(completed.returncode == 0, f"rustc opt{opt_level} failed:\n{completed.stderr}")


ROW_FIELDS = (
    "index",
    "src",
    "dst",
    "reverse",
    "active",
    "slow",
    "fast",
    "minus",
    "plus",
    "gradient",
    "delta",
    "raw_fast",
    "raw_total",
    "projected_total",
    "planned_fast",
    "committed_fast",
    "visible_post_total",
    "applied",
    "changed",
)
HEX_FIELDS = {
    "slow",
    "fast",
    "minus",
    "plus",
    "gradient",
    "delta",
    "raw_fast",
    "raw_total",
    "projected_total",
    "planned_fast",
    "committed_fast",
    "visible_post_total",
}


def parse_receipt(text: str) -> tuple[list[str], list[dict[str, int]]]:
    require(text.endswith("\n"), "receipt must end in one newline")
    lines = text.rstrip("\n").splitlines()
    require(bool(lines), "empty receipt")
    header = lines[0].split()
    require(len(header) == 9, f"bad receipt header width: {header}")
    require(header[0] == OUTPUT_SCHEMA and header[1] == "APPLIED", "bad receipt schema")
    edge_count = int(header[2])
    require(len(lines) == edge_count + 1, "receipt row count mismatch")
    frozen = header[4:]
    require(len(frozen) == len(FROZEN_NAMES), "frozen witness count mismatch")
    rows: list[dict[str, int]] = []
    for expected_index, line in enumerate(lines[1:]):
        tokens = line.split()
        require(len(tokens) == 20 and tokens[0] == "ROW", f"malformed row: {line}")
        row: dict[str, int] = {}
        for name, token in zip(ROW_FIELDS, tokens[1:]):
            row[name] = int(token, 16) if name in HEX_FIELDS else int(token)
        require(row["index"] == expected_index, "non-canonical row order")
        rows.append(row)
    return frozen, rows


def oracle_row(fixture: Fixture, edge: Edge) -> dict[str, int]:
    beta = from_bits(fixture.beta)
    eta = from_bits(fixture.eta)
    lower = from_bits(fixture.lower)
    upper = from_bits(fixture.upper)
    slow = from_bits(edge.slow)
    fast = from_bits(edge.fast)
    minus = from_bits(edge.minus)
    plus = from_bits(edge.plus)
    denominator = fmul(2.0, beta)
    numerator = fsub(minus, plus)
    gradient = fmul(fdiv(numerator, denominator), 1.0)
    delta = fmul(f32(-eta), gradient)
    raw_fast = fadd(fast, delta)
    raw_total = fadd(slow, raw_fast)
    projected = fclamp(raw_total, lower, upper)
    planned_fast = fsub(projected, slow)
    committed_fast = planned_fast if edge.active else fast
    visible_post_total = fclamp(fadd(slow, committed_fast), lower, upper)
    return {
        "gradient": to_bits(gradient),
        "delta": to_bits(delta),
        "raw_fast": to_bits(raw_fast),
        "raw_total": to_bits(raw_total),
        "projected_total": to_bits(projected),
        "planned_fast": to_bits(planned_fast),
        "committed_fast": to_bits(committed_fast),
        "visible_post_total": to_bits(visible_post_total),
        "applied": edge.active,
        "changed": int(committed_fast != fast),
    }


def verify_acceptance(fixture: Fixture, stdout: str) -> list[dict[str, object]]:
    frozen, rows = parse_receipt(stdout)
    require(frozen == fixture.frozen, "frozen-block receipt changed")
    require(len(rows) == len(fixture.edges), "edge receipt count drift")
    trace: list[dict[str, object]] = []
    for index, (edge, row) in enumerate(zip(fixture.edges, rows)):
        require(
            (row["src"], row["dst"], row["reverse"], row["active"])
            == (edge.src, edge.dst, edge.reverse, edge.active),
            f"edge {index}: topology/activity write-set violation",
        )
        for field in ("slow", "fast", "minus", "plus"):
            require(row[field] == getattr(edge, field), f"edge {index}: {field} receipt drift")
        expected = oracle_row(fixture, edge)
        for field, word in expected.items():
            require(row[field] == word, f"edge {index}: {field} word mismatch")
        reverse = rows[edge.reverse]
        if edge.active:
            require(
                row["committed_fast"] == reverse["committed_fast"],
                f"edge {index}: post fast field is not bit reciprocal",
            )
        else:
            require(row["committed_fast"] == edge.fast, f"edge {index}: inactive write")
        if index < edge.reverse:
            trace.append(
                {
                    "pair": [index, edge.reverse],
                    "active": bool(edge.active),
                    "gradient": hex32(row["gradient"]),
                    "delta": hex32(row["delta"]),
                    "raw_total": hex32(row["raw_total"]),
                    "projected_total": hex32(row["projected_total"]),
                    "committed_fast": hex32(row["committed_fast"]),
                    "visible_post_total": hex32(row["visible_post_total"]),
                }
            )

    require(rows[0]["committed_fast"] == 0x3EC00000, "interior fixture drift")
    require(rows[2]["projected_total"] == fixture.upper, "upper-rail fixture drift")
    require(rows[4]["projected_total"] == fixture.lower, "lower-rail fixture drift")
    require(rows[6]["committed_fast"] == fixture.edges[6].fast, "inactive canary drift")
    return trace


def expect_reject(
    binaries: dict[str, Path], payload: str, directory: Path, name: str
) -> dict[str, str]:
    outcomes: dict[str, str] = {}
    for profile, binary in binaries.items():
        result = run_binary(binary, payload, directory, f"reject-{name}-{profile}")
        require(result.returncode != 0, f"{name}/{profile}: invalid input was accepted")
        require(result.stdout == "", f"{name}/{profile}: rejection leaked a partial receipt")
        prefix = f"{OUTPUT_SCHEMA} REJECTED "
        require(result.stderr.startswith(prefix), f"{name}/{profile}: untyped rejection")
        outcomes[profile] = result.stderr.strip().removeprefix(prefix)
    return outcomes


def changed_fixture(base: Fixture, change: Callable[[Fixture], None]) -> str:
    fixture = copy.deepcopy(base)
    change(fixture)
    return encode_fixture(fixture)


def negative_controls(base: Fixture) -> list[tuple[str, str]]:
    controls: list[tuple[str, str]] = []

    def add(name: str, change: Callable[[Fixture], None]) -> None:
        controls.append((name, changed_fixture(base, change)))

    add("beta-zero", lambda f: setattr(f, "beta", bits(0.0)))
    add("beta-negative", lambda f: setattr(f, "beta", bits(-0.25)))
    add("beta-nan", lambda f: setattr(f, "beta", NAN_BITS))
    add("beta-infinity", lambda f: setattr(f, "beta", INF_BITS))
    add("denominator-overflow", lambda f: setattr(f, "beta", MAX_BITS))
    add("eta-zero", lambda f: setattr(f, "eta", bits(0.0)))
    add("eta-negative", lambda f: setattr(f, "eta", bits(-0.125)))
    add("eta-nan", lambda f: setattr(f, "eta", NAN_BITS))
    add("eta-infinity", lambda f: setattr(f, "eta", INF_BITS))
    add("bounds-equal", lambda f: setattr(f, "upper", f.lower))
    add("bounds-reversed", lambda f: (setattr(f, "lower", bits(2.0)), setattr(f, "upper", bits(1.0))))
    add("lower-nan", lambda f: setattr(f, "lower", NAN_BITS))
    add("upper-infinity", lambda f: setattr(f, "upper", INF_BITS))
    add("slow-nan", lambda f: setattr(f.edges[0], "slow", NAN_BITS))
    add("fast-infinity", lambda f: setattr(f.edges[0], "fast", INF_BITS))
    add("minus-nan", lambda f: setattr(f.edges[0], "minus", NAN_BITS))
    add("plus-out-of-range", lambda f: setattr(f.edges[0], "plus", bits(1.5)))
    add("reverse-out-of-range", lambda f: setattr(f.edges[0], "reverse", 99))
    add("reverse-fixed-point", lambda f: setattr(f.edges[0], "reverse", 0))
    add("reverse-non-involutive", lambda f: setattr(f.edges[0], "reverse", 3))
    add("active-mismatch", lambda f: setattr(f.edges[1], "active", 0))
    add("reverse-endpoint-mismatch", lambda f: (setattr(f.edges[1], "src", 2), setattr(f.edges[1], "dst", 0)))
    add("duplicate-ordered-edge", lambda f: (setattr(f.edges[2], "src", 0), setattr(f.edges[2], "dst", 1)))
    add("self-edge", lambda f: setattr(f.edges[0], "dst", f.edges[0].src))
    add("endpoint-out-of-range", lambda f: setattr(f.edges[0], "src", f.node_count))
    add("slow-reciprocity", lambda f: setattr(f.edges[1], "slow", bits(0.5)))
    add("fast-reciprocity", lambda f: setattr(f.edges[1], "fast", bits(0.75)))
    add("minus-reciprocity", lambda f: setattr(f.edges[1], "minus", bits(0.5)))
    add("plus-reciprocity", lambda f: setattr(f.edges[1], "plus", bits(0.0)))

    def rail_hidden_asymmetry(fixture: Fixture) -> None:
        fixture.edges[0].slow = bits(0.0)
        fixture.edges[1].slow = bits(0.0)
        fixture.edges[0].fast = bits(20.0)
        fixture.edges[1].fast = bits(30.0)

    add("rail-hidden-fast-asymmetry", rail_hidden_asymmetry)

    def gradient_overflow(fixture: Fixture) -> None:
        fixture.beta = 0x00000001

    add("gradient-overflow", gradient_overflow)

    def delta_overflow(fixture: Fixture) -> None:
        fixture.eta = MAX_BITS

    add("delta-overflow", delta_overflow)

    raw = encode_fixture(base)
    controls.append(("extra-token", raw + "EXTRA\n"))
    controls.append(("truncated", " ".join(raw.split()[:-1]) + "\n"))
    controls.append(("bad-schema", raw.replace(INPUT_SCHEMA, "FOUNDATION-PRU-F32-V0", 1)))
    controls.append(("uppercase-hex", raw.replace(hex32(base.beta), hex32(base.beta).upper(), 1)))
    return controls


MUTATIONS = {
    "gradient-sign": (
        "const GRADIENT_SIGN: f32 = 1.0;",
        "const GRADIENT_SIGN: f32 = -1.0;",
    ),
    "missing-factor-two": (
        "const DENOMINATOR_FACTOR: f32 = 2.0;",
        "const DENOMINATOR_FACTOR: f32 = 1.0;",
    ),
    "total-clamp-disabled": (
        "const ENABLE_TOTAL_CLAMP: bool = true;",
        "const ENABLE_TOTAL_CLAMP: bool = false;",
    ),
    "stores-total-not-residual": (
        "const STORE_FAST_RESIDUAL: bool = true;",
        "const STORE_FAST_RESIDUAL: bool = false;",
    ),
    "one-sided-pair-write": (
        "const WRITE_REVERSE_HALF: bool = true;",
        "const WRITE_REVERSE_HALF: bool = false;",
    ),
    "updates-inactive": (
        "const UPDATE_INACTIVE: bool = false;",
        "const UPDATE_INACTIVE: bool = true;",
    ),
    "mutates-frozen-receipt": (
        "const MUTATE_FROZEN_RECEIPT: bool = false;",
        "const MUTATE_FROZEN_RECEIPT: bool = true;",
    ),
}


def kill_mutants(
    source_text: str, base: Fixture, directory: Path
) -> list[dict[str, object]]:
    payload = encode_fixture(base)
    killed: list[dict[str, object]] = []
    for name, (needle, replacement) in MUTATIONS.items():
        require(source_text.count(needle) == 1, f"mutation sentinel drift: {name}")
        mutant_source = directory / f"mutant-{name}.rs"
        mutant_source.write_text(source_text.replace(needle, replacement), encoding="utf-8")
        profile_reasons: dict[str, str] = {}
        for opt_level in (0, 3):
            binary = directory / f"mutant-{name}-o{opt_level}"
            compile_source(mutant_source, binary, opt_level)
            result = run_binary(binary, payload, directory, f"mutant-{name}-o{opt_level}")
            try:
                require(result.returncode == 0, f"mutant rejected: {result.stderr.strip()}")
                verify_acceptance(base, result.stdout)
            except AssertionError as error:
                profile_reasons[f"opt{opt_level}"] = str(error)
            else:
                raise AssertionError(f"mutant survived at opt{opt_level}: {name}")
        killed.append(
            {
                "id": name,
                "mutant_source_sha256": sha256(mutant_source.read_bytes()),
                "killed": profile_reasons,
            }
        )
    return killed


def main() -> None:
    cert_path = Path(__file__).resolve()
    source = cert_path.with_name("projected_reciprocal_update.rs")
    repo = cert_path.parents[3]
    require(source.is_file(), "standalone Rust source is missing")
    require(shutil.which("rustc") is not None, "rustc is not on PATH")

    source_before = source.read_bytes()
    source_hash = sha256(source_before)
    cert_hash_before = sha256(cert_path.read_bytes())
    rustc = subprocess.run(
        ["rustc", "-Vv"], capture_output=True, text=True, timeout=30, check=False
    )
    require(rustc.returncode == 0, "could not read rustc version")
    base = acceptance_fixture()
    payload = encode_fixture(base)

    with tempfile.TemporaryDirectory(prefix="foundation-pru-") as temporary:
        directory = Path(temporary)
        binaries = {"opt0": directory / "candidate-o0", "opt3": directory / "candidate-o3"}
        compile_source(source, binaries["opt0"], 0)
        compile_source(source, binaries["opt3"], 3)

        positive: dict[str, RunResult] = {}
        traces: dict[str, list[dict[str, object]]] = {}
        for profile, binary in binaries.items():
            result = run_binary(binary, payload, directory, f"accept-{profile}")
            require(result.returncode == 0, f"{profile}: candidate rejected: {result.stderr}")
            require(result.stderr == "", f"{profile}: successful run wrote stderr")
            traces[profile] = verify_acceptance(base, result.stdout)
            positive[profile] = result
        require(
            positive["opt0"].stdout == positive["opt3"].stdout,
            "optimization profiles produced different receipts",
        )

        rejected: list[dict[str, object]] = []
        for name, invalid_payload in negative_controls(base):
            rejected.append(
                {
                    "id": name,
                    "codes": expect_reject(binaries, invalid_payload, directory, name),
                }
            )
        mutants = kill_mutants(source_before.decode("utf-8"), base, directory)

    require(source.read_bytes() == source_before, "Rust source changed during certificate run")
    require(sha256(cert_path.read_bytes()) == cert_hash_before, "certificate changed during run")

    report = {
        "schema": "foundation.projected-reciprocal-f32-certificate.v1",
        "object_identity": (
            "Foundation-owned standalone projected reciprocal transaction reference; "
            "not lattice_engine or a settle/learning proof"
        ),
        "repo": str(repo),
        "source_sha256": source_hash,
        "certificate_sha256": cert_hash_before,
        "rustc": rustc.stdout.strip().splitlines(),
        "operation_order": [
            "denominator=round32(2*beta)",
            "numerator=round32(minus-plus)",
            "gradient=round32(numerator/denominator)",
            "delta=round32((-eta)*gradient)",
            "raw_fast=round32(fast+delta)",
            "raw_total=round32(slow+raw_fast)",
            "projected_total=clamp(raw_total)",
            "planned_fast=round32(projected_total-slow)",
            "visible_post_total=clamp(round32(slow+committed_fast))",
        ],
        "acceptance": {
            "input_sha256": sha256(payload.encode("ascii")),
            "receipt_sha256": sha256(positive["opt0"].stdout.encode("ascii")),
            "optimization_profiles_equal": True,
            "pair_traces": traces["opt0"],
        },
        "negative_controls": rejected,
        "mutants": mutants,
        "counts": {
            "accepted_fixtures": 1,
            "rejected_controls": len(rejected),
            "mutants_killed_in_both_profiles": len(mutants),
        },
        "limits": [
            "fixed finite dyadic fixture domain",
            "Python binary32 replay is an independent executable oracle, not a Lean IEEE proof",
            "rustc version is recorded but not repository-pinned",
            "no production engine linkage, settle correctness, gradient validity, or rung closure",
        ],
    }
    print(json.dumps(report, sort_keys=True, indent=2))
    print(PASS_TOKEN)


if __name__ == "__main__":
    main()

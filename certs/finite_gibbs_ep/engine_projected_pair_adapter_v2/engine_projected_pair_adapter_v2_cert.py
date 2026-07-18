#!/usr/bin/env python3
"""Certify the versioned EP projected-pair adapter v2 candidate.

This portable certificate pins the clean runtime base and the unified patch,
cross-checks the exact transaction/counter/clear/commit blocks against a Rust
harness, audits the seeded no-default library entropy surface, compares four
optimization/overflow profiles, and kills direct defect mutants. It certifies
an apply-ready Foundation candidate only, never production integration.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path


SCHEMA = "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-CANDIDATE-V2"
PASS_TOKEN = "ENGINE-PROJECTED-PAIR-ADAPTER-CANDIDATE-V2-PASS"

BASE_COMMIT = "8fead7f0ab1a9170225e3b14f7ad38b9bba31f72"
BASE_TREE = "dbb0c371259e40b00e7e48ab98c400bc6f7f0294"
PATCH_SHA256 = "084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa"
HARNESS_SHA256 = "ee49e1bce4d6685981ab8bbc726019ffaa147ab5fdbe1a31d32358cdc2237144"

BASE_OBJECTS = {
    "Cargo.toml": ("3a2529fa90a184fb85a32d24985b06a5ffe9efa8", "9d4d89cc64ac25997fa47462c58acd5b21299dc6611ebc5f6aaf6d240b57f2f2"),
    "Cargo.lock": ("643cbba0abdaf97cd15eb0adb9d36bfcdbfc1da1", "83ae7b6606a79324e7973e2b7fdda5c9da4f9021a2f0a9315d3ace0a4a7bbbdd"),
    "src/em.rs": ("60eddf2c0aecbeb4b56a8e82bda68bd67f35bcd4", "c6ef8e107b4505c43072c6d3bf8e1438f038ce81ecd01be48f7fcf81b7aef0d6"),
    "src/fields.rs": ("514a5eedcd4de3828f1ef80b5e885c7a591224d3", "64509012a9c4616d7778aa10f4fc8d8a99a3f2151cf24a6ce0c27dfd867a677d"),
    "src/flash.rs": ("e82b117322ff8ecc7dcad008fa2ce3f03c8ee443", "aa005d80b2f27c5c37d8194fdb641fddc4800aa9429d7aed9450e70436d121a7"),
    "src/frame.rs": ("7179dc17be53e4fbe974747e3d0d7b436b4c85f5", "b580058e8e159e3da8d19c439464ec06a1bf4e5cd45c4d2bfa7a46fb139f558c"),
    "src/gauge_clr.rs": ("8825fa36067c8146f2b2eec1bdbd7194c8014d8b", "1cc8d7176da86e6c7286aa28e29eb502bca7fe467e44a4ba80586ea5698679bf"),
    "src/gauge_ext.rs": ("a3542f46d6784e27ad26970ff7d30a5c482901a9", "a4d915e54fd361bc8b9d8b309b7812f8dba977cfe24518d942eef9b58cc87107"),
    "src/graph.rs": ("2f2f3010a0837edf1df23d2ded9bb70e7f7ab739", "1d1aa871868319da866f27c357b1c91256924bc2e904cf8bef2f0e9fa1f87b06"),
    "src/kuramoto.rs": ("181507a0723591cfeb75ebeeca32b530a13e4799", "81c02df67fdb8c02cb0d1f52f5c5fedd744c36b79250b6f65620fcf5dc07c4e6"),
    "src/lib.rs": ("69a550feed1191879d3b93aa9adee18378670e17", "8d958d6483d05d1cd04b228695aeff28996259bd87d42ff4d76e3e8542021084"),
    "src/living_step.rs": ("c1b93c2709a11aef11c9e255043d68ad8c138a24", "a217193b78ff010380301bfb10adabdd30bcf8d2929824f405caaf9f94b2941d"),
    "src/living_step_fast.rs": ("6fa14d191fca32dbdf9132a58988fc098eda5a41", "7b28fe8821b73675820831f4e68b1fae74d49dde4a88df7fb0dda6ae367cf8d4"),
    "src/metrics.rs": ("ec8abfe38f20845bdbcc368b00fce895ec20a89a", "1e008ebb41240e334f11b0e7a44271d4eef7529dde0282dcb50fb33d14414d21"),
    "src/parallel.rs": ("ac62d4f34fec3fa35c73f3fa70432061d57e97bb", "93850e14c2cb0fa3198329ced06dd3af451f56ab202a5c46d31efc48b93837ec"),
    "src/transformer.rs": ("6c5582e6e631dcb1f3ca4c1e439d5a529ed82688", "3ad635d7097b449736d19c9a11901ab85ef8a376596f9f1e243722f0c15181de"),
}

CANDIDATE_SHA256 = {
    "rust-toolchain.toml": "9cbde07377abdce69bc9580adb0315d52e2a09d6494a2005550a7e6733d9688b",
    "src/em.rs": "f494d52e898f592a53f7fcc0e157f48cd4a42b37f8354957ed81ec9549657f54",
    "src/fields.rs": "3791ef39497f37b047075e705f06023c0705ad1b794b7f79229a0e929c5ae780",
    "src/flash.rs": "42575d4a500c74ae5fa301c298db01fb82d0778d9af6cc6e506f64dcf6759656",
    "src/frame.rs": "8870643456358e633e8efd202ccb804ae4ce7cec6daf004dfce2d71b8019f6bf",
    "src/gauge_clr.rs": "847e5fd2727613615897f54ac03178ef1c12af089736fbf4aec48eba176df71e",
    "src/gauge_ext.rs": "e48ddb8d4423b31879ce775639cc06c64ed6a8e702565187cd6611d8293e203d",
    "src/kuramoto.rs": "0c44a5c3788f8907ce4e93c8aa94feaa160005bbe0b7e521072264669f1d6d24",
    "src/lib.rs": "bd380d239eaa1aae40da10c47d5a9c453b3800d414ad38a7ed366001bf57226e",
    "src/living_step.rs": "426f207da27fd8692ea8f4075121da91816e3c87eab953d3d7fa2897849e1a96",
    "src/living_step_fast.rs": "4b367c472cbb102bdb9fae024b9251bf8a2b49511b0e24987f132d7cef1c9396",
    "src/metrics.rs": "dfab92a5a48fe10c253dba3c8d6b7b96f1e7bbffb1ae89e94857d8e67b6f666a",
    "src/parallel.rs": "c8689a68506c1b07329fe9a8618318e579c898bf557ebab41c1b32277d5294b9",
    "src/transformer.rs": "3d1301e604930574281a46b83fd80b27dc9d1f62b7c142098de0f3afb1a45374",
}

TARGETS = set(CANDIDATE_SHA256)
METHOD_BEGIN = b"// FOUNDATION-PAIR-ADAPTER-METHOD-BEGIN\n"
METHOD_END = b"// FOUNDATION-PAIR-ADAPTER-METHOD-END"
COUNTER_BEGIN = b"// FOUNDATION-PAIR-ADAPTER-V2-COUNTER-BEGIN\n"
COUNTER_END = b"// FOUNDATION-PAIR-ADAPTER-V2-COUNTER-END"
CLEAR_BEGIN = b"// FOUNDATION-PAIR-ADAPTER-V2-CLEAR-BEGIN\n"
CLEAR_END = b"// FOUNDATION-PAIR-ADAPTER-V2-CLEAR-END"
COMMIT_BEGIN = b"// FOUNDATION-PAIR-ADAPTER-V2-COMMIT-BEGIN\n"
COMMIT_END = b"// FOUNDATION-PAIR-ADAPTER-V2-COMMIT-END"

EXPECTED_STDOUT = (
    "PAIR-ADAPTER-WITNESS-V2 safe=C:2:2 safe_fast=3ec00000,3ec00000,3f800000,3f800000 "
    "unchanged=U:1 huge=R:VisibleTotalOutOfRails:1 late_huge=R:VisibleTotalOutOfRails:1 "
    "lower=C:1:1:3f000000,3f000000 upper=C:1:1:3f800000,3f800000 "
    "in_rail=R:ResidualNotRepresentable:1 rail=R:FastAsymmetry:1 slow=R:SlowAsymmetry "
    "delta=R:DeltaAsymmetry signed_zero=R:DeltaAsymmetry late=R:NonFiniteInput:1 "
    "stored_nan=R:NonFiniteInput:1 overflow=R:NonFiniteIntermediate:1 reverse=R:ReverseMap "
    "shape=R:Shape bounds=R:Bounds write_set=1 telemetry_reject=R:NonFiniteInput:0:0:1 "
    "telemetry_apply=C:1:1:1:1:1:3ec00000,3ec00000 early_disabled=0:1:1 "
    "early_phase=0:1:1:1 early_gate=0:1:1:1 "
    "counter_update=1:18446744073709551615:1:18446744073709551615:1 "
    "counter_rejection=1:18446744073709551615:1:18446744073709551615:1 "
    "counter_phase=18446744073709551615:18446744073709551615:1 "
    "counter_gate=18446744073709551615:18446744073709551615:1\n"
).encode("ascii")

PROFILES = (
    ("opt0-overflow-on", 0, "yes"),
    ("opt0-overflow-off", 0, "no"),
    ("opt3-overflow-on", 3, "yes"),
    ("opt3-overflow-off", 3, "no"),
)


class CertificateFailure(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CertificateFailure(message)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def run(command: list[str]) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def extract_marked(source: bytes, begin: bytes, end: bytes, label: str) -> bytes:
    require(source.count(begin) == 1, f"{label}: begin marker drift")
    require(source.count(end) == 1, f"{label}: end marker drift")
    start = source.index(begin) + len(begin)
    return source[start : source.index(end, start)]


def patch_additions(text: str) -> dict[str, str]:
    additions: dict[str, list[str]] = {}
    current: str | None = None
    for line in text.splitlines(keepends=True):
        if line.startswith("+++ b/"):
            current = line[len("+++ b/") :].strip()
            additions.setdefault(current, [])
        elif line.startswith("--- a/") or line.startswith("@@"):
            continue
        elif current is not None and line.startswith("+"):
            additions[current].append(line[1:])
    return {path: "".join(lines) for path, lines in additions.items()}


def verify_entropy_surface(additions: dict[str, str]) -> None:
    lib = additions["src/lib.rs"]
    require("#[cfg(test)]\nmacro_rules! foundation_test_rng" in lib, "test RNG macro missing")
    require("#[cfg(not(test))]\nmacro_rules! foundation_test_rng" in lib, "production RNG branch missing")
    require("rand_xoshiro::Xoshiro256PlusPlus::seed_from_u64" in lib, "seeded test RNG missing")
    require(lib.count("rand::thread_rng()") == 1, "production entropy seam drift")

    site_counts = {
        "src/em.rs": 1,
        "src/fields.rs": 2,
        "src/flash.rs": 1,
        "src/frame.rs": 2,
        "src/gauge_clr.rs": 3,
        "src/gauge_ext.rs": 2,
        "src/kuramoto.rs": 2,
        "src/living_step.rs": 2,
        "src/living_step_fast.rs": 3,
        "src/metrics.rs": 1,
        "src/parallel.rs": 2,
        "src/transformer.rs": 1,
    }
    for path, count in site_counts.items():
        require(additions[path].count("crate::foundation_test_rng!") == count, f"{path}: seeded site count drift")
        require("rand::thread_rng()" not in additions[path], f"{path}: ambient entropy restored")

    parallel = additions["src/parallel.rs"]
    require(
        "HighPerfLattice::new_cubic_seeded(3, 0x4550_5632_414c_5048)" in parallel,
        "known 431/432 path is not explicitly seeded",
    )
    require("pub fn from_graph_seeded(graph: SparseGraph, seed: u64)" in parallel, "seeded graph constructor missing")
    require("Self::from_graph_with_phase_seed(graph, Some(seed))" in parallel, "seeded path reaches wrong constructor")
    require(
        additions["rust-toolchain.toml"] == '[toolchain]\nchannel = "1.90.0"\nprofile = "minimal"\n',
        "toolchain pin drift",
    )


def verify_static_mutants(additions: dict[str, str]) -> list[dict[str, str]]:
    records: list[dict[str, str]] = []
    mutants = []

    unseeded = dict(additions)
    unseeded["src/parallel.rs"] = unseeded["src/parallel.rs"].replace(
        "HighPerfLattice::new_cubic_seeded(3, 0x4550_5632_414c_5048)",
        "HighPerfLattice::new_cubic(3)",
        1,
    )
    mutants.append(("known-flake-unseeded", unseeded))

    entropy = dict(additions)
    entropy["src/em.rs"] = entropy["src/em.rs"].replace(
        "crate::foundation_test_rng!(0x454d_0000_0000_0001)", "rand::thread_rng()", 1
    )
    mutants.append(("ambient-entropy-restored", entropy))

    toolchain = dict(additions)
    toolchain["rust-toolchain.toml"] = toolchain["rust-toolchain.toml"].replace("1.90.0", "stable")
    mutants.append(("toolchain-floating", toolchain))

    for mutation_id, mutant in mutants:
        try:
            verify_entropy_surface(mutant)
        except CertificateFailure as error:
            records.append({"id": mutation_id, "killed_by": str(error)})
        else:
            raise CertificateFailure(f"{mutation_id}: static mutant survived")
    return records


def verify_patch(patch: bytes, harness: bytes) -> dict[str, object]:
    require(sha256(patch) == PATCH_SHA256, "v2 patch hash drift")
    require(sha256(harness) == HARNESS_SHA256, "v2 harness hash drift")
    text = patch.decode("utf-8")
    additions = patch_additions(text)
    require(set(additions) == TARGETS, "v2 patch target set drift")
    require(text.count("diff --git a/") == len(TARGETS), "duplicate or missing patch target")
    require("src/metal_transformer.rs" not in additions, "native-metal source entered no-default patch")
    require("src/candle_transformer.rs" not in additions, "candle source entered no-default patch")
    require(not any(path.startswith("src/bin/") for path in additions), "binary source entered --lib patch")

    method = extract_marked(harness, METHOD_BEGIN, METHOD_END, "pair transaction")
    counter = extract_marked(harness, COUNTER_BEGIN, COUNTER_END, "u64 successor")
    clear = extract_marked(harness, CLEAR_BEGIN, CLEAR_END, "current-fire clear")
    commit = extract_marked(harness, COMMIT_BEGIN, COMMIT_END, "EP commit")
    enum_start = harness.index(b"#[derive(Clone, Copy, Debug, PartialEq, Eq)]\npub enum ProjectedPairReject")
    enum_stop = harness.index(b"#[derive(Clone)]\nstruct CouplingField", enum_start)
    enums = harness[enum_start:enum_stop]
    require(method.decode() in additions["src/fields.rs"], "transaction differs from patch")
    require(enums.decode() in additions["src/fields.rs"], "typed dispositions differ from patch")
    require(counter.decode() in additions["src/parallel.rs"], "counter successor differs from patch")
    require(clear.decode() in additions["src/parallel.rs"], "clear helper differs from patch")
    require(commit.decode() in additions["src/parallel.rs"], "commit helper differs from patch")

    parallel = additions["src/parallel.rs"]
    for sentinel in (
        "self.ep_clear_current_fire();\n        self.ep_last_write_disposition = None;",
        "let next_phase_skips = ep_counter_next(self.ep_skips_phase);",
        "let next_gate_skips = ep_counter_next(self.ep_skips_gate);",
        "let next_updates = ep_counter_next(self.ep_updates);",
        "let next_write_rejections = ep_counter_next(self.ep_write_rejections);",
        "VisibleTotalOutOfRails",
        "ResidualNotRepresentable",
    ):
        source = additions["src/fields.rs"] if sentinel.startswith("Visible") or sentinel.startswith("Residual") else parallel
        require(sentinel in source, f"missing v2 source sentinel: {sentinel}")
    for forbidden in (
        "self.ep_updates += 1",
        "self.ep_write_rejections += 1",
        "self.ep_skips_phase += 1",
        "self.ep_skips_gate += 1",
    ):
        require(forbidden not in parallel, f"partial counter arithmetic survived: {forbidden}")
    require("-            self.coupling.apply_dk_fast(e, dk);" in text, "old scalar writer removal missing")

    verify_entropy_surface(additions)
    return {
        "block_sha256": {
            "method": sha256(method),
            "enums": sha256(enums),
            "counter": sha256(counter),
            "clear": sha256(clear),
            "commit": sha256(commit),
        },
        "static_mutants": verify_static_mutants(additions),
    }


def compile_and_run(
    source: bytes,
    directory: Path,
    name: str,
    optimization: int,
    overflow_checks: str,
) -> tuple[subprocess.CompletedProcess[bytes], subprocess.CompletedProcess[bytes] | None]:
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
            f"overflow-checks={overflow_checks}",
            "-C",
            "debuginfo=0",
            "-o",
            str(binary_path),
        ]
    )
    if compiled.returncode != 0:
        return compiled, None
    return compiled, run([str(binary_path)])


MUTATIONS: tuple[tuple[str, bytes, bytes], ...] = (
    ("visible-rail-guard-disabled", b"if visible_post_total < self.k_min || visible_post_total > self.k_max {", b"if false {"),
    ("visible-rail-checks-projected", b"if visible_post_total < self.k_min || visible_post_total > self.k_max {", b"if projected_total < self.k_min || projected_total > self.k_max {"),
    ("representability-guard-disabled", b"if visible_post_total.to_bits() != projected_total.to_bits() {", b"if false {"),
    ("current-mask-clear-disabled", b"self.ep_fired_edge[..ne].fill(false);", b"let _ = ne;"),
    ("current-aggregate-clear-disabled", b"self.ep_fired_this_step = false;", b"let _ = self.ep_fired_this_step;"),
    ("counter-wraps", b"value.saturating_add(1)", b"value.wrapping_add(1)"),
    ("counter-panics-or-wraps", b"value.saturating_add(1)", b"value + 1"),
    ("counter-checked-unwrap", b"value.saturating_add(1)", b"value.checked_add(1).unwrap()"),
    ("update-counts-rejection", b"self.ep_updates = next_updates;", b"self.ep_write_rejections = next_updates;"),
    ("rejection-counts-update", b"self.ep_write_rejections = next_write_rejections;", b"self.ep_updates = next_write_rejections;"),
    ("phase-counts-gate", b"self.ep_skips_phase = next_phase_skips;", b"self.ep_skips_gate = next_phase_skips;"),
    ("gate-counts-phase", b"self.ep_skips_gate = next_gate_skips;", b"self.ep_skips_phase = next_gate_skips;"),
    ("one-sided-commit", b"self.k_fast[reverse_edge] = planned_fast;", b"let _ = reverse_edge;"),
    ("early-partial-commit", b"plans.push((edge, reverse_edge, planned_fast, changed));", b"self.k_fast[edge] = planned_fast;\n            self.k_fast[reverse_edge] = planned_fast;\n            plans.push((edge, reverse_edge, planned_fast, changed));"),
    ("invocation-means-fired", b"if disposition.applied() {", b"if true {"),
    ("changed-always-unchanged", b"if changed_pairs == 0 {", b"if true {"),
    ("finite-input-guard-disabled", b"if !slow.is_finite()\n                || !reverse_slow.is_finite()\n                || !fast.is_finite()\n                || !reverse_fast.is_finite()\n                || !delta.is_finite()\n                || !reverse_delta.is_finite()\n            {\n                return Rejected(NonFiniteInput);\n            }", b"if false {\n                return Rejected(NonFiniteInput);\n            }"),
)


def verify_mutants(harness: bytes, directory: Path) -> list[dict[str, object]]:
    records: list[dict[str, object]] = []
    for mutation_id, old, new in MUTATIONS:
        require(harness.count(old) == 1, f"{mutation_id}: mutation sentinel drift")
        mutant = harness.replace(old, new, 1)
        outcomes: dict[str, dict[str, object]] = {}
        for profile, optimization, overflow in PROFILES:
            compiled, executed = compile_and_run(
                mutant, directory, f"mutant-{mutation_id}-{profile}", optimization, overflow
            )
            survived = (
                compiled.returncode == 0
                and executed is not None
                and executed.returncode == 0
                and executed.stdout == EXPECTED_STDOUT
                and not executed.stderr
            )
            require(not survived, f"{mutation_id}: survived {profile}")
            outcomes[profile] = {
                "compile_exit": compiled.returncode,
                "run_exit": None if executed is None else executed.returncode,
                "stdout_sha256": None if executed is None else sha256(executed.stdout),
                "stderr_sha256": None if executed is None else sha256(executed.stderr),
            }
        records.append({"id": mutation_id, "mutant_sha256": sha256(mutant), "profiles": outcomes})
    return records


def parse_witness(stdout: bytes) -> dict[str, str]:
    tokens = stdout.decode("ascii").strip().split()
    require(tokens and tokens[0] == "PAIR-ADAPTER-WITNESS-V2", "witness schema drift")
    fields: dict[str, str] = {}
    for token in tokens[1:]:
        require(token.count("=") == 1, f"malformed witness token: {token}")
        key, value = token.split("=", 1)
        require(key not in fields, f"duplicate witness key: {key}")
        fields[key] = value
    expected = {
        "safe", "safe_fast", "unchanged", "huge", "late_huge", "lower", "upper",
        "in_rail", "rail", "slow", "delta", "signed_zero", "late", "stored_nan",
        "overflow", "reverse", "shape", "bounds", "write_set", "telemetry_reject",
        "telemetry_apply", "early_disabled", "early_phase", "early_gate",
        "counter_update", "counter_rejection", "counter_phase", "counter_gate",
    }
    require(set(fields) == expected, "witness key-set drift")
    return fields


def verify_committed_evidence(directory: Path) -> dict[str, object]:
    validation_path = directory / "validation.json"
    validation = json.loads(validation_path.read_text(encoding="utf-8"))
    require(
        validation.get("schema") == "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V2-VALIDATION-V1",
        "validation schema drift",
    )
    artifacts = validation["artifacts"]
    required_artifacts = {
        "patch": directory / "engine_projected_pair_adapter_v2.patch",
        "harness": directory / "engine_projected_pair_adapter_v2_harness.rs",
        "certificate": Path(__file__).resolve(),
        "runner": directory / "deterministic_full_library_runner.sh",
        "historical_observation": directory / "historical_v1_observation.json",
        "lean_contract": directory.parents[2]
        / "Foundation/Rung0_Substrate/EngineProjectedPairAdapterV2.lean",
    }
    for artifact_id, path in required_artifacts.items():
        data = path.read_bytes()
        expected = artifacts[artifact_id]
        require(sha256(data) == expected["sha256"], f"{artifact_id}: hash drift")
        require(len(data) == expected["bytes"], f"{artifact_id}: byte-count drift")

    historical = json.loads(required_artifacts["historical_observation"].read_text(encoding="utf-8"))
    require(historical["raw_log_present"] is False, "historical raw-log absence was rewritten")
    require(historical["raw_log_sha256"] is None, "fabricated historical raw-log hash")
    require(
        historical["official_fatal"]["event_commit"]
        == "7c0b46e10ed359e42ed42ae9dde2fb2d5516d2d5",
        "official FATAL lineage drift",
    )

    environment_path = directory / "raw/v2-environment.log"
    environment_data = environment_path.read_bytes()
    require(
        sha256(environment_data) == validation["environment_log"]["sha256"],
        "environment log hash drift",
    )
    require(
        len(environment_data) == validation["environment_log"]["bytes"],
        "environment log byte-count drift",
    )

    run_ids = validation["run_ids"]
    require(len(run_ids) == 8 and len(set(run_ids)) == 8, "run-id cohort drift")
    run_records: dict[str, object] = {}
    for run_id in run_ids:
        status_path = directory / "runs" / f"{run_id}.status.json"
        status_data = status_path.read_bytes()
        expected_status = validation["status_records"][run_id]
        require(sha256(status_data) == expected_status["sha256"], f"{run_id}: status hash drift")
        require(len(status_data) == expected_status["bytes"], f"{run_id}: status bytes drift")
        status = json.loads(status_data)
        require(status["exit_code"] == 0, f"{run_id}: recorded nonzero exit")
        for stream in ("stdout", "stderr"):
            item = status[stream]
            data = (directory / item["path"]).read_bytes()
            require(len(data) == item["bytes"], f"{run_id}: {stream} bytes drift")
            require(sha256(data) == item["sha256"], f"{run_id}: {stream} hash drift")
        run_records[run_id] = status

    inventory_path = directory / "runs/v2-full-library-test-inventory.txt"
    inventory_data = inventory_path.read_bytes()
    inventory = inventory_path.read_text(encoding="utf-8").splitlines()
    require(len(inventory) == 438, "full-library inventory count drift")
    require(inventory == sorted(set(inventory)), "full-library inventory is not canonical")
    require(
        sha256(inventory_data) == validation["test_inventory"]["sha256"],
        "test inventory hash drift",
    )
    for run_id in ("v2-full-library-seeded-01", "v2-full-library-seeded-02"):
        stdout = (directory / "raw" / f"{run_id}.stdout.log").read_text(encoding="utf-8")
        observed = sorted(
            line[5:-7]
            for line in stdout.splitlines()
            if line.startswith("test ") and line.endswith(" ... ok")
        )
        require(observed == inventory, f"{run_id}: named outcome inventory drift")
        require(
            "test result: ok. 438 passed; 0 failed; 0 ignored; 0 measured; 0 filtered out;"
            in stdout,
            f"{run_id}: green summary missing",
        )

    return {
        "validation_sha256": sha256(validation_path.read_bytes()),
        "historical_raw_log_present": False,
        "run_count": len(run_ids),
        "full_library_named_tests": len(inventory),
        "test_inventory_sha256": sha256(inventory_data),
    }


def main() -> int:
    directory = Path(__file__).resolve().parent
    patch = (directory / "engine_projected_pair_adapter_v2.patch").read_bytes()
    harness = (directory / "engine_projected_pair_adapter_v2_harness.rs").read_bytes()
    patch_record = verify_patch(patch, harness)

    rustc = run(["rustc", "-vV"])
    require(rustc.returncode == 0, "rustc unavailable")
    rustc_identity = rustc.stdout.decode("ascii").strip().splitlines()
    require("release: 1.90.0" in rustc_identity, "rustc differs from repository pin")

    with tempfile.TemporaryDirectory(prefix="foundation-pair-adapter-v2-cert-") as temporary:
        temp = Path(temporary)
        outputs: dict[str, str] = {}
        for profile, optimization, overflow in PROFILES:
            compiled, executed = compile_and_run(harness, temp, f"adapter-{profile}", optimization, overflow)
            require(compiled.returncode == 0, f"candidate failed to compile in {profile}")
            require(executed is not None and executed.returncode == 0, f"candidate failed in {profile}")
            require(not executed.stderr, f"candidate wrote stderr in {profile}")
            require(executed.stdout == EXPECTED_STDOUT, f"candidate witness drift in {profile}")
            outputs[profile] = sha256(executed.stdout)
        require(len(set(outputs.values())) == 1, "profile witness bytes differ")
        mutants = verify_mutants(harness, temp)

    record = {
        "schema": SCHEMA,
        "verdict": "apply-ready-v2-candidate-not-production-integration",
        "base_runtime": {
            "commit": BASE_COMMIT,
            "tree": BASE_TREE,
            "objects": {path: {"git_blob": blob, "sha256": digest} for path, (blob, digest) in BASE_OBJECTS.items()},
        },
        "candidate": {
            "patch_sha256": sha256(patch),
            "harness_sha256": sha256(harness),
            "derived_source_sha256": CANDIDATE_SHA256,
            **patch_record,
        },
        "compiler": rustc_identity,
        "profiles": [profile for profile, _, _ in PROFILES],
        "profile_outputs_sha256": outputs,
        "witness": parse_witness(EXPECTED_STDOUT),
        "mutants_killed_in_all_profiles": mutants,
        "committed_evidence": verify_committed_evidence(directory),
        "scope_limits": [
            "patch is not applied to or merged into the production runtime",
            "Lean models an abstract visible arithmetic seam, not IEEE-754 evaluation",
            "full-library raw runs are separately pinned observations on a temporary clean materialization",
            "no settle, finite-depth gradient, retention, language, BODY, LEARNING, or living-mind credit",
        ],
    }
    print(json.dumps(record, sort_keys=True, separators=(",", ":")))
    print(PASS_TOKEN)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (CertificateFailure, OSError) as error:
        print(f"ENGINE-PROJECTED-PAIR-ADAPTER-CANDIDATE-V2-FAIL: {error}", file=sys.stderr)
        raise SystemExit(1)

#!/usr/bin/env bash
# Reproduce the v3.2 evidence cohort for the immutable v2 runtime candidate.
# Usage: candidate_bound_evidence_runner_v3_2.sh SOURCE_GIT_REPOSITORY OUTPUT_DIRECTORY
set -euo pipefail

if [[ "$#" -ne 2 ]]; then
  echo "usage: $0 SOURCE_GIT_REPOSITORY OUTPUT_DIRECTORY" >&2
  exit 64
fi

literal_runner_argv0="$0"
literal_source_repository="$1"
literal_output_directory="$2"
literal_launch_cwd="$PWD"
base_commit="8fead7f0ab1a9170225e3b14f7ad38b9bba31f72"
base_tree="dbb0c371259e40b00e7e48ab98c400bc6f7f0294"
crate_path="06_intelligence/coherence_lattice/lattice_engine"
expected_patch_sha256="084b6648a17282e3c161a9e0d5347c49eb1dc02410529f372a8d3759c3f8c7aa"
expected_cargo_toml_sha256="9d4d89cc64ac25997fa47462c58acd5b21299dc6611ebc5f6aaf6d240b57f2f2"
expected_cargo_lock_sha256="83ae7b6606a79324e7973e2b7fdda5c9da4f9021a2f0a9315d3ace0a4a7bbbdd"
expected_toolchain_sha256="9cbde07377abdce69bc9580adb0315d52e2a09d6494a2005550a7e6733d9688b"
expected_toolchain_release="1.90.0"
expected_rustc_commit="1159e78c4747b02ef996e55082b704c09b970588"
expected_cargo_commit="840b83a10fb0e039a83f4d70ad032892c287570a"
expected_inventory_count="438"
expected_inventory_sha256="f5a60ec4a5c0f2f9aa61a994f9b1f3566534bb22609ec24f66997febbfbfd621"
case "$literal_source_repository" in
  /*) ;;
  *)
    echo "source argument must be absolute: $literal_source_repository" >&2
    exit 65
    ;;
esac
case "$literal_output_directory" in
  /*) ;;
  *)
    echo "output argument must be absolute: $literal_output_directory" >&2
    exit 66
    ;;
esac

canonical_launch_cwd="$(unset CDPATH; cd -P -- "$literal_launch_cwd" && pwd -P)"
runner_directory="$(unset CDPATH; cd -P -- "$(dirname "$literal_runner_argv0")" && pwd -P)"
runner_path="$runner_directory/$(basename "$literal_runner_argv0")"
foundation_root="$(unset CDPATH; cd -P -- "$runner_directory/../../.." && pwd -P)"
candidate_patch="$runner_directory/../engine_projected_pair_adapter_v2/engine_projected_pair_adapter_v2.patch"

export GIT_NO_REPLACE_OBJECTS=1

if ! git -C "$literal_source_repository" rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  echo "source is not a Git repository: $literal_source_repository" >&2
  exit 65
fi
source_git_toplevel="$(git -C "$literal_source_repository" rev-parse --show-toplevel)"
source_repository="$(unset CDPATH; cd -P -- "$source_git_toplevel" && pwd -P)"

if [[ -e "$literal_output_directory" || -L "$literal_output_directory" ]]; then
  echo "output directory must be absent: $literal_output_directory" >&2
  exit 66
fi
mkdir -p "$literal_output_directory"
output_directory="$(unset CDPATH; cd -P -- "$literal_output_directory" && pwd -P)"
mkdir -p "$output_directory/raw" "$output_directory/runs" "$output_directory/final/inventory"
case "$output_directory/" in
  "$source_repository/"*|"$foundation_root/"*)
    echo "output directory must remain outside source and Foundation repositories: $output_directory" >&2
    exit 67
    ;;
esac
raw_directory="$output_directory/raw"
runs_directory="$output_directory/runs"
inventory_directory="$output_directory/final/inventory"
echo "EVIDENCE_OUTPUT_DIRECTORY=$output_directory"

observed_tree="$(git -C "$source_repository" rev-parse "$base_commit^{tree}")" || exit 68
if [[ "$observed_tree" != "$base_tree" ]]; then
  echo "base tree mismatch: $observed_tree" >&2
  exit 69
fi

observed_patch_sha256="$(shasum -a 256 "$candidate_patch" | awk '{print $1}')"
if [[ "$observed_patch_sha256" != "$expected_patch_sha256" ]]; then
  echo "candidate patch mismatch: $observed_patch_sha256" >&2
  exit 70
fi

literal_materialization_root="$(mktemp -d /tmp/foundation-pair-adapter-v3-2-run.XXXXXX)" || exit 71
materialization_root="$(unset CDPATH; cd -P -- "$literal_materialization_root" && pwd -P)"
git -C "$source_repository" archive "$base_commit" "$crate_path" |
  tar -x -C "$materialization_root" || exit 72
candidate_crate="$(unset CDPATH; cd -P -- "$materialization_root/$crate_path" && pwd -P)"
observed_cargo_toml_sha256="$(shasum -a 256 "$candidate_crate/Cargo.toml" | awk '{print $1}')"
observed_cargo_lock_sha256="$(shasum -a 256 "$candidate_crate/Cargo.lock" | awk '{print $1}')"
if [[ "$observed_cargo_toml_sha256" != "$expected_cargo_toml_sha256" ]]; then
  echo "Cargo.toml mismatch: $observed_cargo_toml_sha256" >&2
  exit 73
fi
if [[ "$observed_cargo_lock_sha256" != "$expected_cargo_lock_sha256" ]]; then
  echo "Cargo.lock mismatch: $observed_cargo_lock_sha256" >&2
  exit 74
fi
git -C "$candidate_crate" apply --check "$candidate_patch" || exit 75
git -C "$candidate_crate" apply "$candidate_patch" || exit 76

toolchain_file="$candidate_crate/rust-toolchain.toml"
observed_toolchain_sha256="$(shasum -a 256 "$toolchain_file" | awk '{print $1}')"
if [[ "$observed_toolchain_sha256" != "$expected_toolchain_sha256" ]]; then
  echo "toolchain file mismatch: $observed_toolchain_sha256" >&2
  exit 77
fi
observed_toolchain_channel="$(awk -F'"' '/^[[:space:]]*channel[[:space:]]*=/{print $2; exit}' "$toolchain_file")"
if [[ "$observed_toolchain_channel" != "$expected_toolchain_release" ]]; then
  echo "toolchain channel mismatch: $observed_toolchain_channel" >&2
  exit 78
fi

export CARGO_INCREMENTAL=0
export LC_ALL=C
export TZ=UTC
export RUST_TEST_THREADS=1
export RAYON_NUM_THREADS=1
export CARGO_TERM_COLOR=never

python3 - "$output_directory/final/invocation.json" \
  "$literal_runner_argv0" "$literal_source_repository" "$literal_output_directory" \
  "$literal_launch_cwd" "$canonical_launch_cwd" "$runner_path" \
  "$source_repository" "$output_directory" "$candidate_crate" <<'PY'
import json
import sys

(
    path,
    literal_runner,
    literal_source,
    literal_output,
    literal_launch_cwd,
    canonical_launch_cwd,
    canonical_runner,
    canonical_source,
    canonical_output,
    canonical_candidate_crate,
) = sys.argv[1:]
canonicalization = {
    "schema": "FOUNDATION-PHYSICAL-PATH-CANONICALIZATION-V1",
    "runner_rule": "launch-cwd-plus-literal-dir-then-cd-P-pwd-P-plus-basename",
    "source_rule": "git-show-toplevel-then-cd-P-pwd-P",
    "output_rule": "require-absent-then-mkdir-p-then-cd-P-pwd-P",
    "checker_rule": "strict-existing-resolution-equals-recorded-canonical",
    "comparison_rule": "resolution-equivalence-not-lexical-equality",
}
record = {
    "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-RUNNER-INVOCATION-V1",
    "required_argument_count": 2,
    "literal_argv": [literal_runner, literal_source, literal_output],
    "literal_paths": {
        "runner": literal_runner,
        "source_git_repository": literal_source,
        "output_directory": literal_output,
    },
    "canonical_paths": {
        "runner": canonical_runner,
        "source_git_repository": canonical_source,
        "output_directory": canonical_output,
    },
    "canonicalization": canonicalization,
    "launch": {
        "literal_working_directory": literal_launch_cwd,
        "canonical_working_directory": canonical_launch_cwd,
    },
    "execution": {"canonical_candidate_crate": canonical_candidate_crate},
}
with open(path, "w", encoding="utf-8", newline="\n") as handle:
    json.dump(record, handle, sort_keys=True, separators=(",", ":"))
    handle.write("\n")
PY

environment_log="$raw_directory/v3-2-environment.log"
if ! (
  cd "$candidate_crate"
  echo "schema=FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-ENVIRONMENT-V1"
  echo "base_commit=$base_commit"
  echo "base_tree=$base_tree"
  echo "crate_path=$crate_path"
  echo "literal_source_repository=$literal_source_repository"
  echo "canonical_source_repository=$source_repository"
  echo "literal_output_directory=$literal_output_directory"
  echo "canonical_output_directory=$output_directory"
  echo "candidate_crate=$candidate_crate"
  echo "toolchain_capture_cwd=$candidate_crate"
  echo "candidate_patch_sha256=$observed_patch_sha256"
  echo "runner_sha256=$(shasum -a 256 "$runner_path" | awk '{print $1}')"
  echo "toolchain_file=rust-toolchain.toml"
  echo "toolchain_file_sha256=$observed_toolchain_sha256"
  echo "toolchain_channel=$observed_toolchain_channel"
  echo "host_arch=$(uname -m)"
  echo "host_os=$(uname -s)"
  echo "CARGO_INCREMENTAL=$CARGO_INCREMENTAL"
  echo "LC_ALL=$LC_ALL"
  echo "TZ=$TZ"
  echo "RUST_TEST_THREADS=$RUST_TEST_THREADS"
  echo "RAYON_NUM_THREADS=$RAYON_NUM_THREADS"
  echo "CARGO_TERM_COLOR=$CARGO_TERM_COLOR"
  echo "rustc_identity_begin"
  rustc -Vv
  echo "rustc_identity_end"
  echo "cargo_identity_begin"
  cargo -Vv
  echo "cargo_identity_end"
) > "$environment_log" 2>&1; then
  echo "toolchain capture failed inside reconstructed crate" >&2
  exit 79
fi

observed_rustc_release="$(awk '
  /^rustc_identity_begin$/ { inside=1; next }
  /^rustc_identity_end$/ { inside=0 }
  inside && /^release:/ { print $2; exit }
' "$environment_log")"
observed_cargo_release="$(awk '
  /^cargo_identity_begin$/ { inside=1; next }
  /^cargo_identity_end$/ { inside=0 }
  inside && /^release:/ { print $2; exit }
' "$environment_log")"
observed_rustc_commit="$(awk '
  /^rustc_identity_begin$/ { inside=1; next }
  /^rustc_identity_end$/ { inside=0 }
  inside && /^commit-hash:/ { print $2; exit }
' "$environment_log")"
observed_cargo_commit="$(awk '
  /^cargo_identity_begin$/ { inside=1; next }
  /^cargo_identity_end$/ { inside=0 }
  inside && /^commit-hash:/ { print $2; exit }
' "$environment_log")"
if [[ "$observed_rustc_release" != "$expected_toolchain_release" ]]; then
  echo "rustc release mismatch inside candidate crate: $observed_rustc_release" >&2
  exit 80
fi
if [[ "$observed_cargo_release" != "$expected_toolchain_release" ]]; then
  echo "cargo release mismatch inside candidate crate: $observed_cargo_release" >&2
  exit 81
fi
if [[ "$observed_rustc_commit" != "$expected_rustc_commit" ]]; then
  echo "rustc commit mismatch inside candidate crate: $observed_rustc_commit" >&2
  exit 82
fi
if [[ "$observed_cargo_commit" != "$expected_cargo_commit" ]]; then
  echo "cargo commit mismatch inside candidate crate: $observed_cargo_commit" >&2
  exit 83
fi

python3 - "$output_directory/final/toolchain.json" "$candidate_crate" \
  "$observed_toolchain_sha256" "$observed_toolchain_channel" \
  "$observed_rustc_release" "$observed_rustc_commit" \
  "$observed_cargo_release" "$observed_cargo_commit" <<'PY'
import json
import sys

(
    path,
    capture_cwd,
    file_sha256,
    channel,
    rustc_release,
    rustc_commit,
    cargo_release,
    cargo_commit,
) = sys.argv[1:]
record = {
    "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-TOOLCHAIN-V1",
    "capture_cwd": capture_cwd,
    "inside_reconstructed_candidate": True,
    "toolchain_file": "rust-toolchain.toml",
    "toolchain_file_sha256": file_sha256,
    "channel": channel,
    "rustc": {"release": rustc_release, "commit": rustc_commit},
    "cargo": {"release": cargo_release, "commit": cargo_commit},
}
with open(path, "w", encoding="utf-8", newline="\n") as handle:
    json.dump(record, handle, sort_keys=True, separators=(",", ":"))
    handle.write("\n")
PY

run_one() {
  local run_id="$1"
  local profile="$2"
  local filter="$3"
  local target_key="$run_id"
  if [[ "$run_id" == v3-2-focused-*-debug ]]; then
    target_key="focused-debug"
  elif [[ "$run_id" == v3-2-focused-*-release ]]; then
    target_key="focused-release"
  fi
  local target_directory="$materialization_root/target-$target_key"
  local stdout_path="$raw_directory/$run_id.stdout.log"
  local stderr_path="$raw_directory/$run_id.stderr.log"
  local status_path="$runs_directory/$run_id.status.json"
  local -a command=(cargo test --locked --offline --no-default-features --lib)
  if [[ "$profile" == "release" ]]; then
    command+=(--release)
  fi
  if [[ -n "$filter" ]]; then
    command+=("$filter")
  fi
  command+=(-- --test-threads=1)

  set +e
  (
    cd "$candidate_crate" || exit 79
    CARGO_TARGET_DIR="$target_directory" "${command[@]}"
  ) > "$stdout_path" 2> "$stderr_path"
  local run_exit=$?
  set -e

  local stdout_sha256 stderr_sha256 stdout_bytes stderr_bytes
  stdout_sha256="$(shasum -a 256 "$stdout_path" | awk '{print $1}')"
  stderr_sha256="$(shasum -a 256 "$stderr_path" | awk '{print $1}')"
  stdout_bytes="$(wc -c < "$stdout_path" | tr -d ' ')"
  stderr_bytes="$(wc -c < "$stderr_path" | tr -d ' ')"
  python3 - "$status_path" "$run_id" "$profile" "$filter" "$run_exit" \
    "raw/$run_id.stdout.log" "$stdout_sha256" "$stdout_bytes" \
    "raw/$run_id.stderr.log" "$stderr_sha256" "$stderr_bytes" \
    "$candidate_crate" <<'PY'
import json
import sys

(
    status_path,
    run_id,
    profile,
    test_filter,
    run_exit,
    stdout_path,
    stdout_sha256,
    stdout_bytes,
    stderr_path,
    stderr_sha256,
    stderr_bytes,
    candidate_crate,
) = sys.argv[1:]
command = ["cargo", "test", "--locked", "--offline", "--no-default-features", "--lib"]
if profile == "release":
    command.append("--release")
if test_filter:
    command.append(test_filter)
command.extend(["--", "--test-threads=1"])
record = {
    "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-RUN-V1",
    "id": run_id,
    "profile": profile,
    "filter": test_filter,
    "exit_code": int(run_exit),
    "cwd": candidate_crate,
    "command": command,
    "stdout": {
        "path": stdout_path,
        "sha256": stdout_sha256,
        "bytes": int(stdout_bytes),
    },
    "stderr": {
        "path": stderr_path,
        "sha256": stderr_sha256,
        "bytes": int(stderr_bytes),
    },
}
with open(status_path, "w", encoding="utf-8", newline="\n") as handle:
    json.dump(record, handle, sort_keys=True, separators=(",", ":"))
    handle.write("\n")
PY
  return "$run_exit"
}

run_inventory_list() {
  local run_id="v3-2-full-library-list"
  local target_directory="$materialization_root/target-$run_id"
  local stdout_path="$raw_directory/$run_id.stdout.log"
  local stderr_path="$raw_directory/$run_id.stderr.log"
  local status_path="$runs_directory/$run_id.status.json"
  local -a command=(
    cargo test --locked --offline --no-default-features --lib --
    --list --format terse --test-threads=1
  )

  set +e
  (
    cd "$candidate_crate" || exit 79
    CARGO_TARGET_DIR="$target_directory" "${command[@]}"
  ) > "$stdout_path" 2> "$stderr_path"
  local run_exit=$?
  set -e

  local stdout_sha256 stderr_sha256 stdout_bytes stderr_bytes
  stdout_sha256="$(shasum -a 256 "$stdout_path" | awk '{print $1}')"
  stderr_sha256="$(shasum -a 256 "$stderr_path" | awk '{print $1}')"
  stdout_bytes="$(wc -c < "$stdout_path" | tr -d ' ')"
  stderr_bytes="$(wc -c < "$stderr_path" | tr -d ' ')"
  python3 - "$status_path" "$run_id" "$run_exit" \
    "raw/$run_id.stdout.log" "$stdout_sha256" "$stdout_bytes" \
    "raw/$run_id.stderr.log" "$stderr_sha256" "$stderr_bytes" \
    "$candidate_crate" <<'PY'
import json
import sys

(
    status_path,
    run_id,
    run_exit,
    stdout_path,
    stdout_sha256,
    stdout_bytes,
    stderr_path,
    stderr_sha256,
    stderr_bytes,
    candidate_crate,
) = sys.argv[1:]
record = {
    "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-RUN-V1",
    "id": run_id,
    "profile": "debug-list",
    "filter": "--list --format terse",
    "exit_code": int(run_exit),
    "cwd": candidate_crate,
    "command": [
        "cargo", "test", "--locked", "--offline", "--no-default-features",
        "--lib", "--", "--list", "--format", "terse", "--test-threads=1",
    ],
    "stdout": {
        "path": stdout_path,
        "sha256": stdout_sha256,
        "bytes": int(stdout_bytes),
    },
    "stderr": {
        "path": stderr_path,
        "sha256": stderr_sha256,
        "bytes": int(stderr_bytes),
    },
}
with open(status_path, "w", encoding="utf-8", newline="\n") as handle:
    json.dump(record, handle, sort_keys=True, separators=(",", ":"))
    handle.write("\n")
PY
  return "$run_exit"
}

overall_exit=0
run_one "v3-2-focused-pair-debug" "debug" "projected_pair_batch" || overall_exit=$?
run_one "v3-2-focused-window-debug" "debug" "test_ep_window_every_early_exit_clears_prior_fire" || overall_exit=$?
run_one "v3-2-focused-counters-debug" "debug" "test_ep_all_counters_saturate_at_u64_boundaries" || overall_exit=$?
run_one "v3-2-focused-pair-release" "release" "projected_pair_batch" || overall_exit=$?
run_one "v3-2-focused-window-release" "release" "test_ep_window_every_early_exit_clears_prior_fire" || overall_exit=$?
run_one "v3-2-focused-counters-release" "release" "test_ep_all_counters_saturate_at_u64_boundaries" || overall_exit=$?
run_inventory_list || overall_exit=$?
run_one "v3-2-full-library-seeded-01" "debug" "" || overall_exit=$?
run_one "v3-2-full-library-seeded-02" "debug" "" || overall_exit=$?
if [[ "$overall_exit" -ne 0 ]]; then
  echo "one or more candidate runs failed; cohort retained at $output_directory" >&2
  exit "$overall_exit"
fi

python3 - "$output_directory" "$expected_inventory_count" "$expected_inventory_sha256" <<'PY'
import hashlib
import re
import sys
from pathlib import Path

root = Path(sys.argv[1])
expected_count = int(sys.argv[2])
expected_sha256 = sys.argv[3]
inventory_root = root / "final" / "inventory"
green_pattern = re.compile(r"^test ([A-Za-z0-9_:]+) \.\.\. ok$")
list_pattern = re.compile(rb"([A-Za-z0-9_:]+): test")
run_ids = ("v3-2-full-library-seeded-01", "v3-2-full-library-seeded-02")
inventories = []
for run_id in run_ids:
    stdout = (root / "raw" / f"{run_id}.stdout.log").read_text(encoding="utf-8")
    names = [match.group(1) for line in stdout.splitlines() if (match := green_pattern.fullmatch(line))]
    if len(names) != expected_count:
        raise SystemExit(f"{run_id}: expected {expected_count} passing names, observed {len(names)}")
    if len(set(names)) != expected_count:
        raise SystemExit(f"{run_id}: duplicate passing test name")
    canonical = sorted(names)
    summary = (
        f"test result: ok. {expected_count} passed; 0 failed; 0 ignored; "
        "0 measured; 0 filtered out;"
    )
    if stdout.count(f"running {expected_count} tests") != 1:
        raise SystemExit(f"{run_id}: exact running-count line absent or duplicated")
    if stdout.count(summary) != 1:
        raise SystemExit(f"{run_id}: exact green summary absent")
    data = ("\n".join(canonical) + "\n").encode("utf-8")
    (inventory_root / f"{run_id}.txt").write_bytes(data)
    inventories.append(data)
if inventories[0] != inventories[1]:
    raise SystemExit("full-library named outcomes diverge across the two runs")
list_path = root / "raw/v3-2-full-library-list.stdout.log"
list_bytes = list_path.read_bytes()
if not list_bytes:
    raise SystemExit("list mode: empty stdout")
if b"\x00" in list_bytes or b"\r" in list_bytes:
    raise SystemExit("list mode: expected ASCII LF-only records")
if not list_bytes.endswith(b"\n"):
    raise SystemExit("list mode: incomplete final record")
list_parts = list_bytes.split(b"\n")
if list_parts[-1] != b"":
    raise SystemExit("list mode: incomplete final record")
list_lines = list_parts[:-1]
if len(list_lines) != expected_count:
    raise SystemExit(f"list mode: expected exactly {expected_count} lines, observed {len(list_lines)}")
listed_names = []
for index, line in enumerate(list_lines, 1):
    match = list_pattern.fullmatch(line)
    if match is None:
        raise SystemExit(f"list mode: malformed record at line {index}")
    name = match.group(1)
    if not name:
        raise SystemExit(f"list mode: empty test name at line {index}")
    listed_names.append(name)
if len(set(listed_names)) != expected_count:
    raise SystemExit("list mode: duplicate test name")
listed_data = b"".join(name + b"\n" for name in sorted(listed_names))
(inventory_root / "v3-2-full-library-list.txt").write_bytes(listed_data)
if listed_data != inventories[0]:
    raise SystemExit("list-mode inventory differs from full green outcomes")
observed_sha256 = hashlib.sha256(listed_data).hexdigest()
if observed_sha256 != expected_sha256:
    raise SystemExit(f"canonical inventory hash mismatch: {observed_sha256}")
(inventory_root / "v3-2-full-library-test-inventory.txt").write_bytes(listed_data)
PY

runner_sha256="$(shasum -a 256 "$runner_path" | awk '{print $1}')"
python3 - "$output_directory" "$source_repository" "$candidate_crate" \
  "$base_commit" "$base_tree" "$observed_patch_sha256" "$runner_sha256" \
  "$observed_toolchain_sha256" "$observed_toolchain_channel" \
  "$observed_rustc_release" "$observed_rustc_commit" \
  "$observed_cargo_release" "$observed_cargo_commit" \
  "$expected_inventory_count" "$expected_inventory_sha256" <<'PY'
import hashlib
import json
import sys
from pathlib import Path

(
    output_directory,
    source_repository,
    candidate_crate,
    base_commit,
    base_tree,
    patch_sha256,
    runner_sha256,
    toolchain_sha256,
    toolchain_channel,
    rustc_release,
    rustc_commit,
    cargo_release,
    cargo_commit,
    inventory_count,
    inventory_sha256,
) = sys.argv[1:]
root = Path(output_directory)
run_ids = [
    "v3-2-focused-pair-debug",
    "v3-2-focused-window-debug",
    "v3-2-focused-counters-debug",
    "v3-2-focused-pair-release",
    "v3-2-focused-window-release",
    "v3-2-focused-counters-release",
    "v3-2-full-library-list",
    "v3-2-full-library-seeded-01",
    "v3-2-full-library-seeded-02",
]
files = []
for relative_root in (Path("raw"), Path("runs"), Path("final/inventory")):
    for path in sorted((root / relative_root).rglob("*")):
        if not path.is_file():
            continue
        data = path.read_bytes()
        files.append({
            "path": path.relative_to(root).as_posix(),
            "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data),
        })
for relative_path in (Path("final/invocation.json"), Path("final/toolchain.json")):
    path = root / relative_path
    data = path.read_bytes()
    files.append({
        "path": relative_path.as_posix(),
        "sha256": hashlib.sha256(data).hexdigest(),
        "bytes": len(data),
    })
files.sort(key=lambda item: item["path"])
statuses = {}
for run_id in run_ids:
    status = json.loads((root / "runs" / f"{run_id}.status.json").read_text(encoding="utf-8"))
    if status["exit_code"] != 0:
        raise SystemExit(f"{run_id}: nonzero status in finalization")
    statuses[run_id] = {
        "status_path": f"runs/{run_id}.status.json",
        "stdout_path": status["stdout"]["path"],
        "stderr_path": status["stderr"]["path"],
    }
manifest = {
    "schema": "FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-MANIFEST-V1",
    "verdict": "replayable-evidence-candidate-awaiting-independent-review",
    "runtime_base": {
        "commit": base_commit,
        "tree": base_tree,
        "cargo_toml_sha256": "9d4d89cc64ac25997fa47462c58acd5b21299dc6611ebc5f6aaf6d240b57f2f2",
        "cargo_lock_sha256": "83ae7b6606a79324e7973e2b7fdda5c9da4f9021a2f0a9315d3ace0a4a7bbbdd",
    },
    "candidate_patch": {"sha256": patch_sha256, "bytes": 43889},
    "runner_sha256": runner_sha256,
    "invocation_provenance": {
        key: json.loads((root / "final/invocation.json").read_text(encoding="utf-8"))[key]
        for key in (
            "required_argument_count",
            "literal_argv",
            "literal_paths",
            "canonical_paths",
            "canonicalization",
            "launch",
            "execution",
        )
    },
    "layout": ["raw", "runs", "final/inventory"],
    "toolchain": {
        "capture_cwd": candidate_crate,
        "inside_reconstructed_candidate": True,
        "file": "rust-toolchain.toml",
        "file_sha256": toolchain_sha256,
        "channel": toolchain_channel,
        "rustc_release": rustc_release,
        "rustc_commit": rustc_commit,
        "cargo_release": cargo_release,
        "cargo_commit": cargo_commit,
    },
    "run_ids": run_ids,
    "statuses": statuses,
    "inventory": {
        "count": int(inventory_count),
        "sha256": inventory_sha256,
        "canonical_path": "final/inventory/v3-2-full-library-test-inventory.txt",
        "run_paths": [
            "final/inventory/v3-2-full-library-list.txt",
            "final/inventory/v3-2-full-library-seeded-01.txt",
            "final/inventory/v3-2-full-library-seeded-02.txt",
        ],
        "runs_equal": True,
    },
    "files": files,
    "complete": True,
    "credit_exclusions": [
        "production integration",
        "packet transition",
        "BODY rung",
        "LEARNING rung",
        "settle or gradient science",
        "continual learning",
        "language",
        "living mind",
    ],
}
manifest_path = root / "final" / "evidence_manifest.json"
with manifest_path.open("w", encoding="utf-8", newline="\n") as handle:
    json.dump(manifest, handle, sort_keys=True, separators=(",", ":"))
    handle.write("\n")
PY

echo "ENGINE-PROJECTED-PAIR-ADAPTER-V3-2-EVIDENCE-RUNNER-PASS"

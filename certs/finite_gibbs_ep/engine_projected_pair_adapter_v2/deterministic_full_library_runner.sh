#!/usr/bin/env bash
# Rebuild and execute the v2 candidate only in a temporary clean materialization.
# Usage: deterministic_full_library_runner.sh SOURCE_GIT_REPOSITORY OUTPUT_DIRECTORY
set -u
set -o pipefail

if [[ "$#" -ne 2 ]]; then
  echo "usage: $0 SOURCE_GIT_REPOSITORY OUTPUT_DIRECTORY" >&2
  exit 64
fi

source_repository="$1"
output_directory="$2"
base_commit="8fead7f0ab1a9170225e3b14f7ad38b9bba31f72"
base_tree="dbb0c371259e40b00e7e48ab98c400bc6f7f0294"
crate_path="06_intelligence/coherence_lattice/lattice_engine"
runner_directory="$(cd "$(dirname "$0")" && pwd)"
candidate_patch="$runner_directory/engine_projected_pair_adapter_v2.patch"

if [[ ! -d "$source_repository/.git" && ! -f "$source_repository/.git" ]]; then
  echo "source is not a Git repository: $source_repository" >&2
  exit 65
fi
if [[ -e "$output_directory" ]] && [[ -n "$(find "$output_directory" -mindepth 1 -maxdepth 1 -print -quit 2>/dev/null)" ]]; then
  echo "output directory must be absent or empty: $output_directory" >&2
  exit 66
fi
mkdir -p "$output_directory"
output_directory="$(cd "$output_directory" && pwd)"

observed_tree="$(git -C "$source_repository" rev-parse "$base_commit^{tree}")" || exit 67
if [[ "$observed_tree" != "$base_tree" ]]; then
  echo "base tree mismatch: $observed_tree" >&2
  exit 68
fi

materialization_root="$(mktemp -d /tmp/foundation-pair-adapter-v2-run.XXXXXX)" || exit 69
git -C "$source_repository" archive "$base_commit" "$crate_path" |
  tar -x -C "$materialization_root" || exit 70
candidate_crate="$materialization_root/$crate_path"
git -C "$candidate_crate" apply --check "$candidate_patch" || exit 71
git -C "$candidate_crate" apply "$candidate_patch" || exit 72

export CARGO_INCREMENTAL=0
export LC_ALL=C
export TZ=UTC
export RUST_TEST_THREADS=1
export RAYON_NUM_THREADS=1

{
  echo "schema=FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V2-ENVIRONMENT-LOG"
  echo "base_commit=$base_commit"
  echo "base_tree=$base_tree"
  echo "crate_path=$crate_path"
  echo "candidate_patch_sha256=$(shasum -a 256 "$candidate_patch" | awk '{print $1}')"
  echo "host_arch=$(uname -m)"
  echo "host_os=$(uname -s)"
  echo "CARGO_INCREMENTAL=$CARGO_INCREMENTAL"
  echo "LC_ALL=$LC_ALL"
  echo "TZ=$TZ"
  echo "RUST_TEST_THREADS=$RUST_TEST_THREADS"
  echo "RAYON_NUM_THREADS=$RAYON_NUM_THREADS"
  rustc -Vv
  cargo -Vv
} > "$output_directory/v2-environment.log" 2>&1
environment_exit=$?
if [[ "$environment_exit" -ne 0 ]]; then
  exit "$environment_exit"
fi

run_one() {
  local run_id="$1"
  local profile="$2"
  local filter="$3"
  local target_key="$run_id"
  if [[ "$run_id" == v2-focused-*-debug ]]; then
    target_key="focused-debug"
  elif [[ "$run_id" == v2-focused-*-release ]]; then
    target_key="focused-release"
  fi
  local target_directory="$materialization_root/target-$target_key"
  local stdout_path="$output_directory/$run_id.stdout.log"
  local stderr_path="$output_directory/$run_id.stderr.log"
  local -a command=(cargo test --locked --offline --no-default-features --lib)
  if [[ "$profile" == "release" ]]; then
    command+=(--release)
  fi
  if [[ -n "$filter" ]]; then
    command+=("$filter")
  fi
  command+=(-- --test-threads=1)

  (
    cd "$candidate_crate" || exit 73
    CARGO_TARGET_DIR="$target_directory" "${command[@]}"
  ) > "$stdout_path" 2> "$stderr_path"
  local run_exit=$?
  local stdout_sha stderr_sha stdout_bytes stderr_bytes
  stdout_sha="$(shasum -a 256 "$stdout_path" | awk '{print $1}')"
  stderr_sha="$(shasum -a 256 "$stderr_path" | awk '{print $1}')"
  stdout_bytes="$(wc -c < "$stdout_path" | tr -d ' ')"
  stderr_bytes="$(wc -c < "$stderr_path" | tr -d ' ')"
  {
    echo "{"
    echo "  \"schema\": \"FOUNDATION-ENGINE-PROJECTED-PAIR-ADAPTER-V2-RUN-V1\","
    echo "  \"id\": \"$run_id\","
    echo "  \"profile\": \"$profile\","
    echo "  \"filter\": \"$filter\","
    echo "  \"exit_code\": $run_exit,"
    echo "  \"stdout\": {\"path\": \"raw/$run_id.stdout.log\", \"sha256\": \"$stdout_sha\", \"bytes\": $stdout_bytes},"
    echo "  \"stderr\": {\"path\": \"raw/$run_id.stderr.log\", \"sha256\": \"$stderr_sha\", \"bytes\": $stderr_bytes}"
    echo "}"
  } > "$output_directory/$run_id.status.json"
  return "$run_exit"
}

overall_exit=0
run_one "v2-focused-pair-debug" "debug" "projected_pair_batch" || overall_exit=$?
run_one "v2-focused-window-debug" "debug" "test_ep_window_every_early_exit_clears_prior_fire" || overall_exit=$?
run_one "v2-focused-counters-debug" "debug" "test_ep_all_counters_saturate_at_u64_boundaries" || overall_exit=$?
run_one "v2-focused-pair-release" "release" "projected_pair_batch" || overall_exit=$?
run_one "v2-focused-window-release" "release" "test_ep_window_every_early_exit_clears_prior_fire" || overall_exit=$?
run_one "v2-focused-counters-release" "release" "test_ep_all_counters_saturate_at_u64_boundaries" || overall_exit=$?
run_one "v2-full-library-seeded-01" "debug" "" || overall_exit=$?
run_one "v2-full-library-seeded-02" "debug" "" || overall_exit=$?

exit "$overall_exit"

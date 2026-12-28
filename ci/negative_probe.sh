#!/usr/bin/env bash
# Shared by the two hostile suites. Run in a subshell so the EXIT trap owns
# only this probe's temporary source and original umbrella.
run_negative_probe() (
  set -euo pipefail
  local module=$1 diagnostic=$2 counts=$3
  local source="Foundation/$module.lean" backup="Foundation.lean.$module.bak"
  local output status=0

  printf '[%s] Checking the build environment\n' "$module" >&2
  case "${FOUNDATION_LEAN_BUILD_MODE:-default}" in
    default) python3 -I -S ci/lean_cache.py --repo "$PWD" verify ;;
    forensic-rebuild) ;;
    *) echo "FAIL: unknown Lean build mode" >&2; exit 42 ;;
  esac

  for path in "$source" "$backup"; do
    if [[ -e "$path" || -L "$path" ]]; then
      echo "FAIL: refusing to overwrite $path" >&2
      exit 1
    fi
  done

  restore_probe() {
    local result=$?
    trap - EXIT
    rm -f "$source"
    mv "$backup" Foundation.lean
    printf '[%s] Sources restored. Rebuilding the clean library\n' "$module" >&2
    lake --no-cache build Foundation >/dev/null
    printf '[%s] Checking the restored library\n' "$module" >&2
    lake env lean --run Tools/GenViews.lean
    exit "$result"
  }

  cp Foundation.lean "$backup"
  trap restore_probe EXIT
  cat > "$source"
  printf 'import Foundation.%s\n' "$module" >> Foundation.lean
  printf '[%s] Building the injected counterexample\n' "$module" >&2
  lake --no-cache build "Foundation.$module" Foundation >/dev/null

  printf '[%s] Checking for the expected rejection\n' "$module" >&2
  output=$(lake env lean --run Tools/GenViews.lean 2>&1) || status=$?
  printf '%s\n' "$output"
  if [[ "$status" != 1 ]] || ! grep -Fxq "$diagnostic" <<< "$output" ||
      ! grep -Fxq "gen_views FAILED — $counts" <<< "$output"; then
    echo "FAIL: expected only the $module violation, got analyzer exit $status" >&2
    exit 1
  fi
)

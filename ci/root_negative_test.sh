#!/usr/bin/env bash
# foundation/ ROOT NEGATIVE TEST — proves the root-flag gate actually bites: a genuinely proven node
# flagged `rooted` whose statement reaches no spine-rooted object MUST make gen_views exit non-zero.
# Run from foundation/:  bash ci/root_negative_test.sh   (self-cleaning; restores the repo on exit)
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

case "${FOUNDATION_LEAN_BUILD_MODE:-default}" in
  default)
    python3 -I -S ci/lean_cache.py --repo "$PWD" verify || exit $?
    ;;
  forensic-rebuild)
    ;;
  *)
    echo "FAIL: FOUNDATION_LEAN_BUILD_MODE must be default or forensic-rebuild" >&2
    exit 42
    ;;
esac

cleanup() {
  rm -f Foundation/RootNegTest.lean
  [ -f Foundation.lean.rootnegbak ] && mv Foundation.lean.rootnegbak Foundation.lean
  lake --no-cache build Foundation >/dev/null 2>&1 || true
  lake env lean --run Tools/GenViews.lean >/dev/null 2>&1 || true   # regenerate clean registry
}
trap cleanup EXIT

cat > Foundation/RootNegTest.lean <<'EOF'
import Mathlib
import Foundation.Meta
namespace Foundation.RootNegTest
open Foundation.Meta
/-- NEGATIVE TEST: a genuinely-proven arithmetic fact FALSELY flagged `rooted`. Its statement mentions no
Primitive, spine law or rooted object, so the ROOT-FLAG gate MUST reject it. -/
theorem not_about_the_spine : (2 : Nat) + 2 = 4 := rfl
def node_not_about_the_spine : NodeMeta :=
  { decl := ``not_about_the_spine, rung := 0, kind := .proven, root := .rooted,
    title := "NEGATIVE TEST (false rooted flag)", paper := "" }
end Foundation.RootNegTest
EOF
cp Foundation.lean Foundation.lean.rootnegbak
printf 'import Foundation.RootNegTest\n' >> Foundation.lean

lake --no-cache build Foundation.RootNegTest Foundation >/dev/null 2>&1 || true
if lake env lean --run Tools/GenViews.lean; then
  echo "ROOT NEGATIVE TEST FAILED: the gate did NOT reject a false rooted flag — the gate is broken!"
  exit 1
else
  echo "ROOT NEGATIVE TEST PASS ✓ — gen_views correctly turned RED on a false rooted flag."
  exit 0
fi

#!/usr/bin/env bash
# foundation/ NEGATIVE TEST — proves the axiom gate actually bites: a deliberately-`sorry`'d
# `proven` node MUST make gen_views exit non-zero. If this ever PASSES the gate, the gate is broken.
# Run from foundation/:  bash ci/negative_test.sh   (self-cleaning; restores the repo on exit)
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

LEAN_LOCK_KEY="$(python3 -I -S ci/lean_cache.py --repo "$PWD" key)"
if [[ "${FOUNDATION_LEAN_LOCK_KEY:-}" != "$LEAN_LOCK_KEY" ]]; then
  exec python3 -I -S ci/lean_workspace.py --repo "$PWD" \
    lock-run -- bash ci/negative_test.sh
fi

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
  rm -f Foundation/NegTest.lean
  [ -f Foundation.lean.negbak ] && mv Foundation.lean.negbak Foundation.lean
  lake --no-cache build Foundation >/dev/null 2>&1 || true
  lake env lean --run Tools/GenViews.lean >/dev/null 2>&1 || true   # regenerate clean
}
trap cleanup EXIT

cat > Foundation/NegTest.lean <<'EOF'
import Mathlib
import Foundation.Meta
namespace Foundation.NegTest
open Foundation.Meta
/-- NEGATIVE TEST: a fake "proven" theorem backed by `sorry`. The gate MUST reject it. -/
theorem fake_proven : (0 : Nat) = 1 := by sorry
def node_fake : NodeMeta :=
  { decl := ``fake_proven, rung := 0, kind := .proven, title := "NEGATIVE TEST (sorry)", paper := "" }
end Foundation.NegTest
EOF
cp Foundation.lean Foundation.lean.negbak
printf 'import Foundation.NegTest\n' >> Foundation.lean

lake --no-cache build Foundation.NegTest Foundation >/dev/null 2>&1 || true
if lake env lean --run Tools/GenViews.lean; then
  echo "NEGATIVE TEST FAILED: the gate did NOT reject a sorry'd proven node — the gate is broken!"
  exit 1
else
  echo "NEGATIVE TEST PASS ✓ — gen_views correctly turned RED on a sorry'd proven node."
  exit 0
fi

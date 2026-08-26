#!/usr/bin/env bash
# foundation/ RUNG NEGATIVE TEST — proves the rung-monotonicity gate actually bites: a node
# registered at a LOWER rung than a node it transitively DEPENDS ON MUST make gen_views exit
# non-zero (a "cross-rung leak"). If this ever PASSES the gate, the rung gate is broken.
# Run from foundation/:  bash ci/rung_negative_test.sh   (self-cleaning; restores the repo on exit)
set -uo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

LEAN_LOCK_KEY="$(python3 -I -S ci/lean_cache.py --repo "$PWD" key)"
if [[ "${FOUNDATION_LEAN_LOCK_KEY:-}" != "$LEAN_LOCK_KEY" ]]; then
  exec python3 -I -S ci/lean_workspace.py --repo "$PWD" \
    lock-run -- bash ci/rung_negative_test.sh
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
  rm -f Foundation/RungNegTest.lean
  [ -f Foundation.lean.rungnegbak ] && mv Foundation.lean.rungnegbak Foundation.lean
  lake --no-cache build Foundation >/dev/null 2>&1 || true
  lake env lean --run Tools/GenViews.lean >/dev/null 2>&1 || true   # regenerate clean registry
}
trap cleanup EXIT

cat > Foundation/RungNegTest.lean <<'EOF'
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.BravaisBound
namespace Foundation.RungNegTest
open Foundation.Meta
/-- NEGATIVE TEST: a genuinely-proven theorem whose proof IS the rung-2 `bravais_rank_bound`, but
registered at rung 0 — a cross-rung leak (a rung-0 node depending on a rung-2 node). The RUNG gate
MUST reject it. -/
theorem leaky {d z : ℕ} (hz : 0 < z) (δ : Fin z → (Fin d → ℝ))
    (htop : vectorSpan ℝ (Set.range δ) = ⊤) : d + 1 ≤ z :=
  Foundation.Rung2.bravais_rank_bound hz δ htop
def node_leaky : NodeMeta :=
  { decl := ``leaky, rung := 0, kind := .proven, title := "NEGATIVE TEST (rung leak)", paper := "" }
end Foundation.RungNegTest
EOF
cp Foundation.lean Foundation.lean.rungnegbak
printf 'import Foundation.RungNegTest\n' >> Foundation.lean

lake --no-cache build Foundation.RungNegTest Foundation >/dev/null 2>&1 || true
if lake env lean --run Tools/GenViews.lean; then
  echo "RUNG NEGATIVE TEST FAILED: the gate did NOT reject a cross-rung leak — the gate is broken!"
  exit 1
else
  echo "RUNG NEGATIVE TEST PASS ✓ — gen_views correctly turned RED on a cross-rung leak."
  exit 0
fi

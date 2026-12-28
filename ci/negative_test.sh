#!/usr/bin/env bash
# foundation/ NEGATIVE TEST — proves the axiom gate actually bites: a deliberately-`sorry`'d
# `proven` node MUST make gen_views exit non-zero. If this ever PASSES the gate, the gate is broken.
# Run from foundation/:  bash ci/negative_test.sh   (self-cleaning; restores the repo on exit)
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

source ci/negative_probe.sh
run_negative_probe NegTest \
  'GATE FAIL: proven node `Foundation.NegTest.fake_proven` has a non-allowlisted basis (sorry=true, offlist=true); axioms = [sorryAx]' \
  '1 proven node(s) violate the axiom gate; 0 cross-rung leak(s); 0 root-flag violation(s).' <<'EOF'
import Mathlib
import Foundation.Meta
namespace Foundation.NegTest
open Foundation.Meta
/-- NEGATIVE TEST: a fake "proven" theorem backed by `sorry`. The gate MUST reject it. -/
theorem fake_proven : (0 : Nat) = 1 := by sorry
def node_fake : NodeMeta :=
  { decl := ``fake_proven, rung := 0, kind := .proven, root := .mathematics, title := "NEGATIVE TEST (sorry)", paper := "" }
end Foundation.NegTest
EOF
echo "NEGATIVE TEST PASS ✓ — gen_views correctly turned RED on a sorry'd proven node."

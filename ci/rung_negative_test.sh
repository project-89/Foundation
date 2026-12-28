#!/usr/bin/env bash
# foundation/ RUNG NEGATIVE TEST — proves the rung-monotonicity gate actually bites: a node
# registered at a LOWER rung than a node it transitively DEPENDS ON MUST make gen_views exit
# non-zero (a "cross-rung leak"). If this ever PASSES the gate, the rung gate is broken.
# Run from foundation/:  bash ci/rung_negative_test.sh   (self-cleaning; restores the repo on exit)
set -euo pipefail
export PATH="$HOME/.elan/bin:$PATH"
cd "$(dirname "$0")/.."

source ci/negative_probe.sh
run_negative_probe RungNegTest \
  'RUNG LEAK: node Foundation.RungNegTest.leaky (rung 0) depends on Foundation.Rung2.bravais_rank_bound (rung 2 > 0)' \
  '0 proven node(s) violate the axiom gate; 1 cross-rung leak(s); 0 root-flag violation(s).' <<'EOF'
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
  { decl := ``leaky, rung := 0, kind := .proven, root := .mathematics, title := "NEGATIVE TEST (rung leak)", paper := "" }
end Foundation.RungNegTest
EOF
echo "RUNG NEGATIVE TEST PASS ✓ — gen_views correctly turned RED on a cross-rung leak."

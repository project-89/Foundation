/-
gen_views — regenerates generated/* from the COMPILED environment.
The YAML registry is a *report*, never a source (ARCHITECTURE.md §1).

ALGORITHM (to implement & verify against the compiler):
  1. import Foundation   -- brings every node module into the Environment
  2. scan the env for all constants whose type is `Foundation.Meta.NodeMeta`;
     evalConst each to get the NodeMeta record.
  3. for each node: `Lean.collectAxioms node.decl` → transitive axiom basis;
       flags: hasSorry  := `sorryAx` ∈ basis
               offlist   := (basis \ AXIOM_ALLOWLIST) ≠ ∅
               classical := `Classical.choice` ∈ basis
  4. dependency edges: getConstInfo node.decl, take `.value?.getUsedConstants`,
     intersect with the set of node decls → structural same-or-lower-rung edges.
  5. emit generated/{registry.yaml, dependency_graph.dot, rung_index.md, ledger.md},
     sorted by fqn for byte-stability, each with an
     `# AUTO-GENERATED — DO NOT EDIT` header + a content hash line.

CI Gate 7 then runs `lake exe gen_views && git diff --exit-code generated/`:
any hand-edit, or Lean-changed-without-regenerating, fails the build.

STATUS: STUB — not yet implemented. The seed commit's job is the proof + node
record + config; gen_views is implemented against a live compiler (next step).
-/
import Lean
import Foundation
open Lean

def main : IO Unit := do
  IO.println "gen_views: STUB. See the ALGORITHM comment; implement against the live toolchain."
  IO.println "Until implemented, generated/ is a hand-written placeholder and Gate 7 is INACTIVE."

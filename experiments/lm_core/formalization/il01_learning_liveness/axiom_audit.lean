import Lean
import Foundation.Rung0_Substrate.SquareChainLearningLiveness

open Lean Meta

namespace IL01AuthoringAudit

def moduleOf? (env : Environment) (declaration : Name) : Option Name :=
  match env.getModuleIdxFor? declaration with
  | none => none
  | some index => env.header.moduleNames[index.toNat]?

def required : List Name := [
  `Foundation.Rung0.SquareChainLearningLiveness.reached_iff_front,
  `Foundation.Rung0.SquareChainLearningLiveness.actual_progress_monotone,
  `Foundation.Rung0.SquareChainLearningLiveness.local_forcing_word_progress,
  `Foundation.Rung0.SquareChainLearningLiveness.forcing_events_recur_ae,
  `Foundation.Rung0.SquareChainLearningLiveness.every_finite_prefix_reached_ae,
  `Foundation.Rung0.SquareChainLearningLiveness.liveness_boundary_controls
]

-- The existing Phase51 all-owned audit: helpers and definitions are included.
def audit (moduleName : Name) (requiredNames : List Name) : MetaM Nat := do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for name in requiredNames do
    unless moduleOf? env name == some moduleName do
      throwError "Required theorem has wrong owner: {name}; expected {moduleName}"
    match env.find? name with
    | some (.thmInfo _) => pure ()
    | _ => throwError "Required declaration is not a theorem: {name}"
  let mut count := 0
  for (name, info) in env.constants.toList do
    if moduleOf? env name == some moduleName then
      match info with
      | .axiomInfo _ => throwError "New axiom declaration is forbidden: {name}"
      | .thmInfo _ => count := count + 1
      | _ => pure ()
      for axiomName in (← collectAxioms name) do
        unless allowed.contains axiomName do
          throwError "Forbidden transitive axiom {axiomName} in {name}"
  unless count ≥ requiredNames.length do
    throwError "Incomplete theorem inventory"
  return count

-- This environment import runs inside the same Lean process, not a child call.
-- Frozen expected_contract.lean is appended after main; its examples elaborate
-- before --run executes main. Both literal types and all-owned axioms must pass.
unsafe def run : IO UInt32 := do
  initSearchPath (← findSysroot)
  let owner := `Foundation.Rung0_Substrate.SquareChainLearningLiveness
  let env ← importModules #[{ module := owner }] {} (trustLevel := 1024)
  let ctx : Core.Context := {
    fileName := "<il01-authoring-axiom-audit>"
    fileMap := default
    maxHeartbeats := 0
  }
  let (count, _) ← ((audit owner required).run').toIO ctx { env }
  IO.println s!"IL01_ALL_OWNED_AXIOM_AUDIT_OK theorems={count} forbidden=0 required={required.length}"
  IO.println "IL01_LITERAL_CONTRACT_AND_AUTHORING_CHECK_OK modules=1 required=6"
  return 0

end IL01AuthoringAudit

unsafe def main : IO UInt32 := IL01AuthoringAudit.run

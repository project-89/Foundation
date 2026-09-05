import Lean
import Foundation.Rung0_Substrate.SquareChainLearningLiveness

namespace _root_.IL01AuthoringAudit

def moduleOf? (env : _root_.Lean.Environment) (declaration : _root_.Lean.Name) : _root_.Option _root_.Lean.Name :=
  match env.getModuleIdxFor? declaration with
  | none => none
  | some index => env.header.moduleNames[index.toNat]?

def required : _root_.List _root_.Lean.Name := [
  `Foundation.Rung0.SquareChainLearningLiveness.reached_iff_front,
  `Foundation.Rung0.SquareChainLearningLiveness.actual_progress_monotone,
  `Foundation.Rung0.SquareChainLearningLiveness.local_forcing_word_progress,
  `Foundation.Rung0.SquareChainLearningLiveness.forcing_events_recur_ae,
  `Foundation.Rung0.SquareChainLearningLiveness.every_finite_prefix_reached_ae,
  `Foundation.Rung0.SquareChainLearningLiveness.liveness_boundary_controls
]

-- Same normalization Lean.Environment uses for declaration-prefix checking:
-- remove macro scopes and the generated _private.<module>.0 wrapper only.
-- Private declarations remain audited under their real, unnormalized names.
def userName (name : _root_.Lean.Name) : _root_.Lean.Name :=
  _root_.Lean.privateToUserName name.eraseMacroScopes

-- The Phase51 all-owned audit, with one additional strict namespace boundary.
def audit (moduleName : _root_.Lean.Name) (requiredNames : _root_.List _root_.Lean.Name) : _root_.Lean.Meta.MetaM _root_.Nat := do
  let env ← _root_.Lean.MonadEnv.getEnv
  let allowed := [``_root_.propext, ``_root_.Classical.choice, ``_root_.Quot.sound]
  let ownerNamespace := `Foundation.Rung0.SquareChainLearningLiveness
  for name in requiredNames do
    unless moduleOf? env name == some moduleName do
      throwError "Required theorem has wrong owner: {name}; expected {moduleName}"
    match env.find? name with
    | some (.thmInfo _) => pure ()
    | _ => throwError "Required declaration is not a theorem: {name}"
  let mut count := 0
  for (name, info) in env.constants.toList do
    if moduleOf? env name == some moduleName then
      let normalized := userName name
      unless ownerNamespace.isPrefixOf normalized && normalized != ownerNamespace do
        throwError "Owner declaration escapes the sole namespace: {name}; normalized={normalized}"
      match info with
      | .axiomInfo _ => throwError "New axiom declaration is forbidden: {name}"
      | .thmInfo _ => count := count + 1
      | _ => pure ()
      for axiomName in (← _root_.Lean.collectAxioms name) do
        unless allowed.contains axiomName do
          throwError "Forbidden transitive axiom {axiomName} in {name}"
  unless count ≥ requiredNames.length do
    throwError "Incomplete theorem inventory"
  return count

-- This environment import runs inside the same Lean process, not a child call.
-- Frozen expected_contract.lean is appended after main; its examples elaborate
-- before --run executes main. Both literal types and all-owned axioms must pass.
unsafe def run : _root_.IO _root_.UInt32 := do
  _root_.Lean.initSearchPath (← _root_.Lean.findSysroot)
  let owner := `Foundation.Rung0_Substrate.SquareChainLearningLiveness
  let env ← _root_.Lean.importModules #[{ module := owner }] {} (trustLevel := 1024)
  let ctx : _root_.Lean.Core.Context := {
    fileName := "<il01-authoring-axiom-audit>"
    fileMap := default
    maxHeartbeats := 0
  }
  let (count, _) ← ((audit owner required).run').toIO ctx { env }
  _root_.IO.println s!"IL01_ALL_OWNED_AXIOM_AUDIT_OK theorems={count} forbidden=0 required={required.length}"
  _root_.IO.println "IL01_LITERAL_CONTRACT_AND_AUTHORING_CHECK_OK modules=1 required=6"
  return 0

end IL01AuthoringAudit

unsafe def main : _root_.IO _root_.UInt32 := _root_.IL01AuthoringAudit.run

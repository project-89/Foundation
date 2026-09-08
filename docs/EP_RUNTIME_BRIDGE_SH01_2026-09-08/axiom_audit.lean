import Lean
import Foundation.Rung0_Substrate.BoundedLocalAssociationLearning

namespace SH01AuthoringAudit

def moduleOf? (env : Lean.Environment) (n : Lean.Name) : Option Lean.Name := do
  let i ← env.getModuleIdxFor? n
  env.header.moduleNames[i.toNat]?

def audit : Lean.MetaM Nat := do
  let env ← Lean.getEnv
  let owner := `Foundation.Rung0_Substrate.BoundedLocalAssociationLearning
  let ns := `Foundation.Rung0.BoundedLocalAssociationLearning
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut count := 0
  for (name, info) in env.constants.toList do
    if moduleOf? env name == some owner then
      unless ns.isPrefixOf (Lean.privateToUserName name.eraseMacroScopes) do
        throwError "Owner namespace escape: {name}"
      match info with
      | .axiomInfo _ => throwError "New axiom: {name}"
      | .thmInfo _ => count := count + 1
      | _ => pure ()
      for ax in (← Lean.collectAxioms name) do
        unless allowed.contains ax do
          throwError "Forbidden axiom {ax} in {name}"
  unless count > 0 do throwError "No owned theorems"
  return count

unsafe def run : IO UInt32 := do
  Lean.initSearchPath (← Lean.findSysroot)
  let env ← Lean.importModules #[{module := `Foundation.Rung0_Substrate.BoundedLocalAssociationLearning}] {} (trustLevel := 1024)
  let ctx : Lean.Core.Context := {fileName := "<sh01-audit>", fileMap := default, maxHeartbeats := 0}
  let (count, _) ← (audit.run').toIO ctx {env}
  IO.println s!"SH01_ALL_OWNED_AXIOM_AUDIT_OK theorems={count} forbidden=0"
  IO.println "Audit is not independent review or full SH-01 acceptance."
  return 0
end SH01AuthoringAudit

unsafe def main : IO UInt32 := SH01AuthoringAudit.run

import Lean

namespace SH02SinglePassAuthoringAudit

def moduleOf? (env : Lean.Environment) (n : Lean.Name) : Option Lean.Name := do
  let i ← env.getModuleIdxFor? n
  env.header.moduleNames[i.toNat]?

def audit : Lean.MetaM (Nat × Nat) := do
  let env ← Lean.getEnv
  let first := `Foundation.Rung0_Substrate.BoundedLocalAssociationLearning
  let second := `Foundation.Rung0_Substrate.ObservedSuccessorAssociationLearning
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut countFirst := 0
  let mut countSecond := 0
  for (name, info) in env.constants.toList do
    let owner := moduleOf? env name
    let isFirst := owner == some first
    if isFirst || owner == some second then
      let ns := if isFirst then `Foundation.Rung0.BoundedLocalAssociationLearning
        else `Foundation.Rung0.ObservedSuccessorAssociationLearning
      unless ns.isPrefixOf (Lean.privateToUserName name.eraseMacroScopes) do
        throwError "Owner namespace escape: {name}"
      match info with
      | .axiomInfo _ => throwError "New axiom: {name}"
      | .thmInfo _ =>
        if isFirst then countFirst := countFirst + 1
        else countSecond := countSecond + 1
      | _ => pure ()
      for ax in (← Lean.collectAxioms name) do
        unless allowed.contains ax do
          throwError "Forbidden axiom {ax} in {name}"
  unless countFirst == 304 do
    throwError "Unchanged SH-01 theorem count mismatch: {countFirst}, expected 304"
  unless countSecond > 0 do throwError "No SH-02 owned theorems"
  return (countFirst, countSecond)

unsafe def run : IO UInt32 := do
  Lean.initSearchPath (← Lean.findSysroot)
  let env ← Lean.importModules
    #[{module := `Foundation.Rung0_Substrate.ObservedSuccessorAssociationLearning}]
    {} (trustLevel := 1024)
  let ctx : Lean.Core.Context :=
    {fileName := "<sh02-single-pass-bundle-audit>", fileMap := default, maxHeartbeats := 0}
  let ((first, second), _) ← (audit.run').toIO ctx {env}
  IO.println s!"BUNDLE_OWNED_AXIOMS_OK module=Foundation.Rung0_Substrate.BoundedLocalAssociationLearning theorems={first} forbidden=0"
  IO.println s!"BUNDLE_OWNED_AXIOMS_OK module=Foundation.Rung0_Substrate.ObservedSuccessorAssociationLearning theorems={second} forbidden=0"
  IO.println "SH01_SH02_SINGLE_PASS_AXIOM_AUDIT_OK; not independent review or stage acceptance."
  return 0

end SH02SinglePassAuthoringAudit

unsafe def main : IO UInt32 := SH02SinglePassAuthoringAudit.run

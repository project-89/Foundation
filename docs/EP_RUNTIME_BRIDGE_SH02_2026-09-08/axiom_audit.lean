import Lean
import Foundation.Rung0_Substrate.ObservedSuccessorAssociationLearning

namespace SH02BundleAuthoringAudit

def moduleOf? (env : Lean.Environment) (n : Lean.Name) : Option Lean.Name := do
  let i ← env.getModuleIdxFor? n
  env.header.moduleNames[i.toNat]?

def audit : Lean.MetaM (Array (Lean.Name × Nat)) := do
  let env ← Lean.getEnv
  let owners := #[
    (`Foundation.Rung0_Substrate.BoundedLocalAssociationLearning,
      `Foundation.Rung0.BoundedLocalAssociationLearning),
    (`Foundation.Rung0_Substrate.ObservedSuccessorAssociationLearning,
      `Foundation.Rung0.ObservedSuccessorAssociationLearning)]
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  let mut counts := #[]
  for (owner, ns) in owners do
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
    unless count > 0 do throwError "No owned theorems in {owner}"
    counts := counts.push (owner, count)
  return counts

unsafe def run : IO UInt32 := do
  Lean.initSearchPath (← Lean.findSysroot)
  let env ← Lean.importModules
    #[{module := `Foundation.Rung0_Substrate.ObservedSuccessorAssociationLearning}]
    {} (trustLevel := 1024)
  let ctx : Lean.Core.Context :=
    {fileName := "<sh02-bundle-audit>", fileMap := default, maxHeartbeats := 0}
  let (counts, _) ← (audit.run').toIO ctx {env}
  for (owner, count) in counts do
    IO.println s!"BUNDLE_OWNED_AXIOMS_OK module={owner} theorems={count} forbidden=0"
  IO.println "SH01_SH02_BUNDLE_AXIOM_AUDIT_OK; not independent review or stage acceptance."
  return 0

end SH02BundleAuthoringAudit

unsafe def main : IO UInt32 := SH02BundleAuthoringAudit.run

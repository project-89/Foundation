import Lean

namespace SH06ControllerAudit

def audit : Lean.MetaM Unit := do
  let env ← Lean.getEnv
  let mut theorems := 0
  let mut definitions := 0
  for (name, info) in env.constants.toList do
    let some idx := env.getModuleIdxFor? name | continue
    let some owner := env.header.moduleNames[idx.toNat]? | continue
    if owner == `Foundation.Rung0_Substrate.ExecutableAssociationController then
      unless (`Foundation.Rung0.ExecutableAssociationController).isPrefixOf
          (Lean.privateToUserName name.eraseMacroScopes) do
        throwError "Namespace escape: {name}"
      match info with
      | .axiomInfo _ => throwError "New axiom: {name}"
      | .thmInfo _ => theorems := theorems + 1
      | .defnInfo _ => definitions := definitions + 1
      | _ => pure ()
      for ax in (← Lean.collectAxioms name) do
        unless [``propext, ``Classical.choice, ``Quot.sound].contains ax do
          throwError "Forbidden axiom {ax} in {name}"
  unless theorems > 0 && definitions > 0 do throwError "Empty owner"
  Lean.logInfo m!"OWNED_AXIOMS_OK theorems={theorems} definitions={definitions} forbidden=0"

unsafe def run : IO UInt32 := do
  Lean.initSearchPath (← Lean.findSysroot)
  let env ← Lean.importModules
    #[{module := `Foundation.Rung0_Substrate.ExecutableAssociationController}]
    {} (trustLevel := 1024)
  let ctx : Lean.Core.Context :=
    {fileName := "<sh06-controller-owned-audit>", fileMap := default, maxHeartbeats := 0}
  let (_, state) ← (audit.run').toIO ctx {env}
  for msg in state.messages.toList do IO.println (← msg.toString)
  return 0

end SH06ControllerAudit

unsafe def main : IO UInt32 := SH06ControllerAudit.run

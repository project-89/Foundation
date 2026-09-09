import Lean

namespace SH05ContinualMemoryAudit

def names : List Lean.Name :=
  [`BoundedLocalAssociationLearning, `ObservedSuccessorAssociationLearning,
   `BoundedSuccessorActuation, `FiniteSuccessorTrajectories, `DelayedSuccessorEligibility,
   `SuccessorTrajectoryPushforward, `RewardGatedSuccessorCredit,
   `RewardCreditControls, `RewardCreditAlignment,
   `RepeatedAssociationAdmission, `NoisyOscillatorCueReadout,
   `ContinualAssociationLineage, `ContinualAssociationControls]

def audit : Lean.MetaM Unit := do
  let env ← Lean.getEnv
  let mut counts := Array.replicate names.length 0
  for (name, info) in env.constants.toList do
    let some idx := env.getModuleIdxFor? name | continue
    let some owner := env.header.moduleNames[idx.toNat]? | continue
    for j in [:names.length] do
      let short := names[j]!
      if owner == (`Foundation.Rung0_Substrate ++ short) then
        unless (`Foundation.Rung0 ++ short).isPrefixOf
            (Lean.privateToUserName name.eraseMacroScopes) do
          throwError "Namespace escape: {name}"
        match info with
        | .axiomInfo _ => throwError "New axiom: {name}"
        | .thmInfo _ => counts := counts.modify j (· + 1)
        | _ => pure ()
        for ax in (← Lean.collectAxioms name) do
          unless [``propext, ``Classical.choice, ``Quot.sound].contains ax do
            throwError "Forbidden axiom {ax} in {name}"
  unless counts[0]! == 304 && counts[1]! == 76 && counts[2]! == 68 &&
      counts[3]! == 57 && counts[4]! == 37 do
    throwError "Inherited theorem counts changed: {counts}"
  for j in [:names.length] do
    unless counts[j]! > 0 do throwError "Missing owner: {names[j]!}"
    Lean.logInfo m!"OWNED_AXIOMS_OK {names[j]!} theorems={counts[j]!} forbidden=0"

unsafe def main : IO UInt32 := do
  Lean.initSearchPath (← Lean.findSysroot)
  let env ← Lean.importModules
    #[{module := `Foundation.Rung0_Substrate.ContinualAssociationControls}]
    {} (trustLevel := 1024)
  let ctx : Lean.Core.Context :=
    {fileName := "<sh05-continual-memory-owned-audit>", fileMap := default, maxHeartbeats := 0}
  let (_, state) ← (audit.run').toIO ctx {env}
  for message in state.messages.toList do IO.println (← message.toString)
  IO.println "SH05_CONTINUAL_MEMORY_OWNED_AUDIT_OK; author verification, not stage acceptance."
  return 0

end SH05ContinualMemoryAudit

unsafe def main : IO UInt32 := SH05ContinualMemoryAudit.main

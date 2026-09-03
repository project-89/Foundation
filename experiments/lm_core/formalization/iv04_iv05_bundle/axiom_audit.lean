import Lean

open Lean Meta

namespace IV0405AuthoringAudit

def moduleOf? (env : Environment) (declaration : Name) : Option Name :=
  match env.getModuleIdxFor? declaration with
  | none => none
  | some index => env.header.moduleNames[index.toNat]?

def required4 : List Name := [
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeActualFieldAdapted_advance,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeSharpGood_initial,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeSharpGood_advance_of_move,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeSharpGood_addressedPath,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeSharpGood_reachable_outsideCore,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeBudgetTwo_twoStep_regression,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeSharpGood_unsupportedProposal_counterexample,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeSharpGood_boundary_regression
]

def required5 : List Name := [
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeStoppedJointProposalGenerator_eq_addressed,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeCountCoreRawGenerator_compatible,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeCountCoreRawGenerator_reachable_compatible,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeCountCoreRawGenerator_phaseOnly,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeCountCoreRawGenerator_positive_regression,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeCountCoreRawGenerator_ambient_controls,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeCountCoreRawGenerator_terminal
]

def audit (moduleName : Name) (required : List Name) : MetaM Nat := do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for name in required do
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
  unless count ≥ required.length do
    throwError "Incomplete theorem inventory"
  return count

unsafe def run : IO UInt32 := do
  initSearchPath (← findSysroot)
  let module4 := `Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood
  let module5 := `Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCountCoreGeneratorCompatibility
  let env ← importModules #[{ module := module4 }, { module := module5 }] {}
    (trustLevel := 1024)
  let ctx : Core.Context := {
    fileName := "<iv04-iv05-authoring-axiom-audit>"
    fileMap := default
    maxHeartbeats := 0
  }
  let (count4, _) ← ((audit module4 required4).run').toIO ctx { env }
  IO.println s!"IV04_AUTHORING_AXIOM_AUDIT_OK theorems={count4} forbidden=0 required={required4.length}"
  let (count5, _) ← ((audit module5 required5).run').toIO ctx { env }
  IO.println s!"IV05_AUTHORING_AXIOM_AUDIT_OK theorems={count5} forbidden=0 required={required5.length}"
  IO.println "IV04_IV05_BUNDLE_AUTHORING_CHECK_OK passes=2"
  return 0

end IV0405AuthoringAudit

unsafe def main : IO UInt32 := IV0405AuthoringAudit.run

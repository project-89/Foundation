import Lean

open Lean Meta

namespace IV03AuthoringAudit

def moduleOf? (env : Environment) (declaration : Name) : Option Name :=
  match env.getModuleIdxFor? declaration with
  | none => none
  | some index => env.header.moduleNames[index.toNat]?

def required : List Name := [
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeCoreAddressedUpdate_countCore_compatible,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeAddressedUpdate_outsideCore,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeBudgetOneRadiusTwo_three_four_update_regression,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeBudgetRadiusOne_halo_countIncrement,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeBudgetOneRadiusTwo_alignedOutside_countIncrement,
  `Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.localVolumeBudgetZero_addressedUpdate_eq_self
]

def audit (moduleName : Name) : MetaM Nat := do
  let env ← getEnv
  let allowed := [``propext, ``Classical.choice, ``Quot.sound]
  for name in required do
    unless moduleOf? env name == some moduleName do
      throwError "Required theorem is not owned by IV-03: {name}"
    match env.find? name with
    | some (.thmInfo _) => pure ()
    | _ => throwError "Required declaration is not a theorem: {name}"
  let mut count := 0
  for (name, info) in env.constants.toList do
    if moduleOf? env name == some moduleName then
      match info with
      | .axiomInfo _ => throwError "New axiom declaration is forbidden: {name}"
      | .thmInfo _ =>
          count := count + 1
          for axiomName in (← collectAxioms name) do
            unless allowed.contains axiomName do
              throwError "Forbidden transitive axiom {axiomName} in {name}"
      | _ => pure ()
  unless count ≥ required.length do
    throwError "Incomplete theorem inventory"
  return count

unsafe def run : IO UInt32 := do
  initSearchPath (← findSysroot)
  let moduleName :=
    `Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility
  let env ← importModules #[{ module := moduleName }] {} (trustLevel := 1024)
  let ctx : Core.Context := {
    fileName := "<iv03-authoring-axiom-audit>"
    fileMap := default
    maxHeartbeats := 0
  }
  let (count, _) ← ((audit moduleName).run').toIO ctx { env }
  IO.println s!"IV03_AUTHORING_AXIOM_AUDIT_OK theorems={count} forbidden=0 required={required.length}"
  return 0

end IV03AuthoringAudit

unsafe def main : IO UInt32 := IV03AuthoringAudit.run

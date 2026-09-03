import Lean

open Lean Meta

namespace Phase50AuthoringAudit

def moduleOf? (env : Environment) (declaration : Name) : Option Name :=
  match env.getModuleIdxFor? declaration with
  | none => none
  | some index => env.header.moduleNames[index.toNat]?

def required0 : List Name := [
  `Foundation.Rung0.BoundedDegreeLearningGadgets.maskCue_gram_of_chainGeometry,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.maskCLREuler_localAligned_eq,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.maskCLREuler_selected_displacement,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.localAligned_nonempty,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.quarterTriangle_not_zeroAligned
]

def required1 : List Name := [
  `Foundation.Rung0.BoundedDegreeLearningGadgets.cascadeField_eq_scheduledField,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.cascadeSelector_eq_current,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.cascadeField_selected_delta,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.cascadeResidual_closed,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.cascade_terminal_retention
]

def required2 : List Name := [
  `Foundation.Rung0.BoundedDegreeLearningGadgets.gadgetLaw_replay_closed,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.gadgetLaw_sharpGood_supported_closed,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.gadgetLaw_acceptedWrite_marked,
  `Foundation.Rung0.BoundedDegreeLearningGadgets.gadgetLaw_unmarked_supported_inert
]

def required3 : List Name := [
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_geometry_nonstar_active,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_initial_residuals,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_twoStep_learning,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_twoStep_kernel_cylinder_positive,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_sharedRung_ablation_halts,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_cycleEdge_ablation_differs,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_nonoracle_localGate_control,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_process_boundary_controls,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_ambient_alignedOutside_control,
  `Foundation.Rung0.TwoSquareLocalLearning.twoSquare_phase50_capstone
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
  let module0 := `Foundation.Rung0_Substrate.BoundedDegreeLearningGadgets
  let module1 := `Foundation.Rung0_Substrate.BoundedDegreeLearningGadgetCascade
  let module2 := `Foundation.Rung0_Substrate.BoundedDegreeLearningGadgetProcess
  let module3 := `Foundation.Rung0_Substrate.TwoSquareLocalLearning
  let env ← importModules #[{ module := module0 }, { module := module1 }, { module := module2 }, { module := module3 }] {}
    (trustLevel := 1024)
  let ctx : Core.Context := {
    fileName := "<phase50-authoring-axiom-audit>"
    fileMap := default
    maxHeartbeats := 0
  }
  let (count0, _) ← ((audit module0 required0).run').toIO ctx { env }
  IO.println s!"PHASE50_MODULE_1_AXIOM_AUDIT_OK theorems={count0} forbidden=0 required={required0.length}"
  let (count1, _) ← ((audit module1 required1).run').toIO ctx { env }
  IO.println s!"PHASE50_MODULE_2_AXIOM_AUDIT_OK theorems={count1} forbidden=0 required={required1.length}"
  let (count2, _) ← ((audit module2 required2).run').toIO ctx { env }
  IO.println s!"PHASE50_MODULE_3_AXIOM_AUDIT_OK theorems={count2} forbidden=0 required={required2.length}"
  let (count3, _) ← ((audit module3 required3).run').toIO ctx { env }
  IO.println s!"PHASE50_MODULE_4_AXIOM_AUDIT_OK theorems={count3} forbidden=0 required={required3.length}"
  IO.println "PHASE50_BOUNDED_DEGREE_AUTHORING_CHECK_OK modules=4 required=24"
  return 0

end Phase50AuthoringAudit

unsafe def main : IO UInt32 := Phase50AuthoringAudit.run

import Lean

open Lean Meta

namespace Phase51AuthoringAudit

def moduleOf? (env : Environment) (declaration : Name) : Option Name :=
  match env.getModuleIdxFor? declaration with
  | none => none
  | some index => env.header.moduleNames[index.toNat]?

def required0 : List Name := [
  `Foundation.Rung0.SquareChainLocalLearning.finiteSquare_prefix_geometry,
  `Foundation.Rung0.SquareChainLocalLearning.binary_hot_iff_ready,
  `Foundation.Rung0.SquareChainLocalLearning.incidentHot_unique,
  `Foundation.Rung0.SquareChainLocalLearning.actualLocalUpdate_binary,
  `Foundation.Rung0.SquareChainLocalLearning.localUpdate_finiteLaw_equiv,
  `Foundation.Rung0.SquareChainLocalLearning.localRates_finiteLaw_equiv_and_bounds,
  `Foundation.Rung0.SquareChainLocalLearning.ambient_locality_controls
]

def required1 : List Name := [
  `Foundation.Rung0.CountableMarkedLocalClocks.clockMeasure_probability,
  `Foundation.Rung0.CountableMarkedLocalClocks.markedClock_independentIncrements,
  `Foundation.Rung0.CountableMarkedLocalClocks.markedClock_localFinite,
  `Foundation.Rung0.CountableMarkedLocalClocks.markedClock_noTies,
  `Foundation.Rung0.CountableMarkedLocalClocks.finiteClock_thinningLaw
]

def required2 : List Name := [
  `Foundation.Rung0.FiniteRangeLineGraphicalProcess.barriers_unbounded_ae,
  `Foundation.Rung0.FiniteRangeLineGraphicalProcess.finiteReplay_barrier_consistent,
  `Foundation.Rung0.FiniteRangeLineGraphicalProcess.graphicalProcess_measurable_cadlag,
  `Foundation.Rung0.FiniteRangeLineGraphicalProcess.graphicalProcess_local_unique,
  `Foundation.Rung0.FiniteRangeLineGraphicalProcess.finiteVolume_eventually_agree
]

def required3 : List Name := [
  `Foundation.Rung0.SquareChainInfiniteVolume.infiniteFront_sharpGood_invariant,
  `Foundation.Rung0.SquareChainInfiniteVolume.infiniteFront_finiteWrites,
  `Foundation.Rung0.SquareChainInfiniteVolume.finiteStoppedLaw_agreement,
  `Foundation.Rung0.SquareChainInfiniteVolume.finiteStoppedLaw_cylinder_convergence,
  `Foundation.Rung0.SquareChainInfiniteVolume.infiniteTwoWriteCylinder_positive,
  `Foundation.Rung0.SquareChainInfiniteVolume.infiniteVolume_boundary_controls,
  `Foundation.Rung0.SquareChainInfiniteVolume.squareChain_phase51_capstone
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
  let module0 := `Foundation.Rung0_Substrate.SquareChainLocalLearning
  let module1 := `Foundation.Rung0_Substrate.CountableMarkedLocalClocks
  let module2 := `Foundation.Rung0_Substrate.FiniteRangeLineGraphicalProcess
  let module3 := `Foundation.Rung0_Substrate.SquareChainInfiniteVolume
  let env ← importModules #[{ module := module0 }, { module := module1 }, { module := module2 }, { module := module3 }] {}
    (trustLevel := 1024)
  let ctx : Core.Context := {
    fileName := "<phase51-authoring-axiom-audit>"
    fileMap := default
    maxHeartbeats := 0
  }
  let (count0, _) ← ((audit module0 required0).run').toIO ctx { env }
  IO.println s!"PHASE51_MODULE_1_AXIOM_AUDIT_OK theorems={count0} forbidden=0 required={required0.length}"
  let (count1, _) ← ((audit module1 required1).run').toIO ctx { env }
  IO.println s!"PHASE51_MODULE_2_AXIOM_AUDIT_OK theorems={count1} forbidden=0 required={required1.length}"
  let (count2, _) ← ((audit module2 required2).run').toIO ctx { env }
  IO.println s!"PHASE51_MODULE_3_AXIOM_AUDIT_OK theorems={count2} forbidden=0 required={required2.length}"
  let (count3, _) ← ((audit module3 required3).run').toIO ctx { env }
  IO.println s!"PHASE51_MODULE_4_AXIOM_AUDIT_OK theorems={count3} forbidden=0 required={required3.length}"
  IO.println "PHASE51_INFINITE_VOLUME_AUTHORING_CHECK_OK modules=4 required=24"
  return 0

end Phase51AuthoringAudit

unsafe def main : IO UInt32 := Phase51AuthoringAudit.run

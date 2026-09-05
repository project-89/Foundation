import Lean
import Foundation.Rung0_Substrate.SquareChainLearningLiveness

namespace IL01AuthoringAudit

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

/- Prospective IL-01 instrument snippet, not a proof attempt.
   Import-free: the frozen runner appends these literal checks to axiom_audit.lean.
   Every named identity is root-qualified; no author namespace/open can capture it.
   The owner module must already have been built. No success premise is imported. -/
namespace _root_.IL01ExpectedContract

noncomputable section

-- Pin the physical process, law, readout and complete finite event definitions.
example : _root_.Foundation.Rung0.SquareChainLearningLiveness.μ = _root_.Foundation.Rung0.CountableMarkedLocalClocks.clockMeasure _root_.Foundation.Rung0.SquareChainInfiniteVolume.columnClockRate _root_.Foundation.Rung0.SquareChainInfiniteVolume.clockSlabWidth := _root_.Eq.refl _
example : _root_.Foundation.Rung0.SquareChainLearningLiveness.Δ = (_root_.Foundation.Rung0.SquareChainInfiniteVolume.clockSlabWidth : _root_.Real) := _root_.Eq.refl _
example : _root_.Foundation.Rung0.SquareChainLearningLiveness.P = _root_.Foundation.Rung0.SquareChainInfiniteVolume.infinitePhysicalProcess := _root_.Eq.refl _
example (n : _root_.Nat) (state : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n state = (match n with
      | 0 => _root_.True
      | k+1 => _root_.Foundation.Rung0.SquareChainLocalLearning.physicalField state (3*k+1) = _root_.Foundation.Rung0.SizeParametricStarChainCLRWitness.taskBaseNat (k+1)) := _root_.Eq.refl _
example (k r : _root_.Nat) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.forcingAddress k r =
      (if r % 21 = 20 then (k+1, (1 : _root_.Fin 4))
       else if (r % 21) % 5 = 4 then (k, (3 : _root_.Fin 4))
       else (k, (1 : _root_.Fin 4))) := _root_.Eq.refl _
example (k : _root_.Nat) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.forcingWord k = _root_.List.ofFn (fun r : _root_.Fin 84 => _root_.Foundation.Rung0.SquareChainLearningLiveness.forcingAddress k (_root_.Fin.val r)) := _root_.Eq.refl _
example (k steps : _root_.Nat) (state : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.wordState k steps state =
      _root_.List.foldl
        (fun s address => _root_.Foundation.Rung0.SquareChainLocalLearning.actualPhysicalUpdate (_root_.Prod.fst address)
          (_root_.Foundation.Rung0.SquareChainLocalLearning.labelSide (_root_.Prod.snd address)) (_root_.Foundation.Rung0.SquareChainLocalLearning.labelForward (_root_.Prod.snd address)) s) state
        (_root_.List.take steps (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingWord k)) := _root_.Eq.refl _
example (j : _root_.Nat) : _root_.Foundation.Rung0.SquareChainLearningLiveness.trialStart j = ((84*j : _root_.Nat) : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ := _root_.Eq.refl _
example (j : _root_.Nat) : _root_.Foundation.Rung0.SquareChainLearningLiveness.trialEnd j = ((84*(j+1) : _root_.Nat) : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ := _root_.Eq.refl _
example (k j : _root_.Nat) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.trialCells k j = _root_.Finset.product (_root_.Finset.range (k+4)) (_root_.Finset.Ico (84*j) (84*(j+1))) := _root_.Eq.refl _
example (k j : _root_.Nat) (cell : _root_.Foundation.Rung0.CountableMarkedLocalClocks.Cell) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.trialRegion k j cell =
      (let address := _root_.Foundation.Rung0.SquareChainLearningLiveness.forcingAddress k ((_root_.Prod.snd cell) - 84*j)
       if (_root_.Prod.fst cell) = (_root_.Prod.fst address) then
         _root_.Foundation.Rung0.SquareChainInfiniteVolume.firstMarkCell (_root_.Set.Ioc (0 : _root_.Real) _root_.Foundation.Rung0.SquareChainLearningLiveness.Δ) (_root_.Prod.snd address) _root_.Foundation.Rung0.SquareChainInfiniteVolume.witnessAcceptance
       else _root_.Foundation.Rung0.SquareChainInfiniteVolume.zeroMarkCell) := _root_.Eq.refl _
example (k j : _root_.Nat) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k j =
      _root_.Set.pi (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialCells k j : _root_.Set _root_.Foundation.Rung0.CountableMarkedLocalClocks.Cell) (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialRegion k j) := _root_.Eq.refl _
example (k j : _root_.Nat) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.trialEvents k j = _root_.List.ofFn (fun r : _root_.Fin 84 =>
      ((_root_.Prod.fst (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingAddress k (_root_.Fin.val r)), 84*j+(_root_.Fin.val r)), 0)) := _root_.Eq.refl _
example (K : _root_.Nat) :
    _root_.Foundation.Rung0.SquareChainLearningLiveness.quietEvent K = _root_.Set.pi
      ((_root_.Finset.product (_root_.Finset.range 4) (_root_.Finset.range K) : _root_.Finset _root_.Foundation.Rung0.CountableMarkedLocalClocks.Cell) : _root_.Set _root_.Foundation.Rung0.CountableMarkedLocalClocks.Cell)
      (fun _ => _root_.Foundation.Rung0.SquareChainInfiniteVolume.zeroMarkCell) := _root_.Eq.refl _

-- Group 1: physical front, whole-prefix readout, and measurable arrival events.
example :
    (∀ (m n : _root_.Nat) (s : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState), _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt m s →
      (_root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n s ↔ n ≤ m)) ∧
    (∀ (m n : _root_.Nat) (s : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState),
      _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt m s → _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt n s → m = n) ∧
    (∀ (m n : _root_.Nat) (s : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState), _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt m s →
      (_root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n s ↔
        ∀ i < n, _root_.Foundation.Rung0.SquareChainLocalLearning.physicalField s (3*i+1) = _root_.Foundation.Rung0.SizeParametricStarChainCLRWitness.taskBaseNat (i+1))) ∧
    (∀ n : _root_.Nat, _root_.MeasurableSet {s : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState | _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n s}) ∧
    (∀ (s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) (n k : _root_.Nat),
      _root_.MeasurableSet {ω : _root_.Foundation.Rung0.CountableMarkedLocalClocks.Sample | _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 ((k : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ))}) ∧
    (∀ (s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) (n : _root_.Nat),
      _root_.MeasurableSet {ω : _root_.Foundation.Rung0.CountableMarkedLocalClocks.Sample | ∃ k : _root_.Nat,
        _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 ((k : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ))}) ∧
    (∀ s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState,
      _root_.MeasurableSet {ω : _root_.Foundation.Rung0.CountableMarkedLocalClocks.Sample | ∀ n : _root_.Nat, ∃ k : _root_.Nat,
        _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 ((k : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ))}) :=
  _root_.Foundation.Rung0.SquareChainLearningLiveness.reached_iff_front

-- Group 2: arbitrary-time same-path monotonicity plus the actual local write.
example :
    (∀ (s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState), _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt 0 s0 →
      ∀ᵐ ω ∂_root_.Foundation.Rung0.SquareChainLearningLiveness.μ, ∀ (s t : _root_.Real), 0 ≤ s → s ≤ t →
        ∀ n : _root_.Nat, _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 s) → _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 t)) ∧
    (∀ (m center : _root_.Nat) (z : _root_.Fin 4 × _root_.Real) (state : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState),
      _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt m state →
      let after := _root_.Foundation.Rung0.SquareChainLocalLearning.changedPhase center
        (_root_.Foundation.Rung0.SquareChainLocalLearning.labelSide (_root_.Prod.fst z)) (_root_.Foundation.Rung0.SquareChainLocalLearning.labelForward (_root_.Prod.fst z)) (_root_.Foundation.Rung0.SquareChainLocalLearning.physicalPhase state)
      (_root_.Foundation.Rung0.SquareChainLearningLiveness.Reached (m+1) (_root_.Foundation.Rung0.SquareChainLocalLearning.markedPhysicalUpdate center z state) ↔
        (_root_.Prod.snd z) ≤ _root_.Foundation.Rung0.SquareChainLocalLearning.localAddressRate center
          (_root_.Foundation.Rung0.SquareChainLocalLearning.labelSide (_root_.Prod.fst z)) (_root_.Foundation.Rung0.SquareChainLocalLearning.labelForward (_root_.Prod.fst z)) state / _root_.Foundation.Rung0.SquareChainLocalLearning.rateUpper ∧
        _root_.Foundation.Rung0.SquareChainLocalLearning.localSelected center (_root_.Foundation.Rung0.SquareChainLocalLearning.physicalPhase state) after
          (_root_.Foundation.Rung0.SquareChainLocalLearning.physicalField state) = _root_.Option.some m) ∧
      (_root_.Foundation.Rung0.SquareChainLearningLiveness.Reached (m+1) (_root_.Foundation.Rung0.SquareChainLocalLearning.markedPhysicalUpdate center z state) →
        _root_.Foundation.Rung0.SquareChainLocalLearning.physicalField (_root_.Foundation.Rung0.SquareChainLocalLearning.markedPhysicalUpdate center z state) =
          _root_.Foundation.Rung0.SquareChainLocalLearning.observedMaskEuler m after (_root_.Foundation.Rung0.SquareChainLocalLearning.physicalField state))) :=
  _root_.Foundation.Rung0.SquareChainLearningLiveness.actual_progress_monotone

-- Group 3: coverage by actual updates, accepted progress, and complete replay.
example :
    (∀ k : _root_.Nat, _root_.List.length (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingWord k) = 84) ∧
    (∀ (k : _root_.Nat) (state : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState)
        (target : _root_.Fin 3 → _root_.Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcess.Phase),
      ∃ r : _root_.Nat, r ≤ 84 ∧
        (∀ i : _root_.Fin 3,
          _root_.Foundation.Rung0.SquareChainLocalLearning.physicalPhase (_root_.Foundation.Rung0.SquareChainLearningLiveness.wordState k r state) (2*k+(_root_.Fin.val i)) = target i) ∧
        _root_.Foundation.Rung0.SquareChainLocalLearning.physicalPhase (_root_.Foundation.Rung0.SquareChainLearningLiveness.wordState k r state) (2*k+3) =
          _root_.Foundation.Rung0.SquareChainLocalLearning.physicalPhase state (2*k+3)) ∧
    (∀ (k : _root_.Nat) (state : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState),
      _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt k state → _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached (k+1) (_root_.Foundation.Rung0.SquareChainLearningLiveness.wordState k 84 state)) ∧
    (∀ (s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) (ω : _root_.Foundation.Rung0.CountableMarkedLocalClocks.Sample) (k j : _root_.Nat),
      _root_.Foundation.Rung0.FiniteRangeLineGraphicalProcess.GoodClocks _root_.Foundation.Rung0.SquareChainInfiniteVolume.clockSlabWidth ω →
      _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt k (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialStart j)) →
      ω ∈ _root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k j →
      _root_.Foundation.Rung0.FiniteRangeLineGraphicalProcess.PrefixAgree (k+2)
        (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialEnd j))
        (_root_.Foundation.Rung0.SquareChainLearningLiveness.wordState k 84 (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialStart j))) ∧
      _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached (k+1) (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialEnd j))) :=
  _root_.Foundation.Rung0.SquareChainLearningLiveness.local_forcing_word_progress

-- Group 4: complete marked-cell independence, positive mass and recurrence.
example :
    (∀ k j : _root_.Nat, _root_.MeasurableSet (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k j)) ∧
    (∀ k j : _root_.Nat, 0 < _root_.Foundation.Rung0.SquareChainLearningLiveness.μ (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k j)) ∧
    (∀ k j : _root_.Nat, _root_.Foundation.Rung0.SquareChainLearningLiveness.μ (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k j) = _root_.Foundation.Rung0.SquareChainLearningLiveness.μ (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k 0)) ∧
    (∀ (k i j : _root_.Nat), i ≠ j →
      _root_.Disjoint (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialCells k i) (_root_.Foundation.Rung0.SquareChainLearningLiveness.trialCells k j)) ∧
    (∀ k : _root_.Nat, _root_.ProbabilityTheory.iIndepSet (_root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k) _root_.Foundation.Rung0.SquareChainLearningLiveness.μ) ∧
    (∀ᵐ ω ∂_root_.Foundation.Rung0.SquareChainLearningLiveness.μ, ∀ k J : _root_.Nat,
      ∃ j : _root_.Nat, J ≤ j ∧ ω ∈ _root_.Foundation.Rung0.SquareChainLearningLiveness.forcingEvent k j) :=
  _root_.Foundation.Rung0.SquareChainLearningLiveness.forcing_events_recur_ae

-- Group 5: one probability-one event for all prefixes, for each fixed s0.
example (s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) (hs0 : _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt 0 s0) :
    ∀ᵐ ω ∂_root_.Foundation.Rung0.SquareChainLearningLiveness.μ,
      (∀ n : _root_.Nat, ∃ k : _root_.Nat,
        _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached n (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 ((k : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ))) ∧
      (∀ n : _root_.Nat, ∃ k : _root_.Nat,
        ∀ i < n,
          _root_.Foundation.Rung0.SquareChainLocalLearning.physicalField (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 ((k : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ)) (3*i+1) =
            _root_.Foundation.Rung0.SizeParametricStarChainCLRWitness.taskBaseNat (i+1)) ∧
      (∀ T : _root_.Real, ∃ boundary : _root_.Nat,
        ∀ t : _root_.Real, 0 ≤ t → t ≤ T →
          ∃ m : _root_.Nat, m ≤ boundary ∧ _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt m (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 t)) ∧
      (∀ T : _root_.Real, ∃ times : _root_.Finset _root_.Real,
        ∀ s t : _root_.Real, 0 ≤ s → s ≤ t → t ≤ T →
          (∀ u ∈ times, ¬ (s < u ∧ u ≤ t)) →
          _root_.Foundation.Rung0.SquareChainLocalLearning.physicalField (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 s) = _root_.Foundation.Rung0.SquareChainLocalLearning.physicalField (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 t)) :=
  _root_.Foundation.Rung0.SquareChainLearningLiveness.every_finite_prefix_reached_ae s0 hs0

-- Group 6: frozen coupling, native finite budget, no deadline, domain limits.
example :
    (∀ (s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) (path : _root_.Real → _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState),
      _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt 0 s0 → _root_.Foundation.Rung0.SquareChainInfiniteVolume.CouplingFrozenAt s0 path →
      ∀ t : _root_.Real, ¬ _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached 1 (path t)) ∧
    (∀ (m : _root_.Nat) (hm : 0 < m) (raw : _root_.Foundation.Rung0.SquareChainInfiniteVolume.RawState m)
        (ω : _root_.Foundation.Rung0.CountableMarkedLocalClocks.Sample) (t : _root_.Real),
      _root_.Foundation.Rung0.FiniteRecordBudgetAdaptiveProcess.ExactHistory.count
        (_root_.Foundation.Rung0.FiniteRecordBudgetAdaptiveProcess.JointState.history
          (_root_.Foundation.Rung0.SquareChainInfiniteVolume.finiteRawClockProcess m hm ω raw t)) ≤ m) ∧
    (∀ K : _root_.Nat,
      _root_.MeasurableSet (_root_.Foundation.Rung0.SquareChainLearningLiveness.quietEvent K) ∧ 0 < _root_.Foundation.Rung0.SquareChainLearningLiveness.μ (_root_.Foundation.Rung0.SquareChainLearningLiveness.quietEvent K)) ∧
    (∀ (s0 : _root_.Foundation.Rung0.SquareChainLocalLearning.PhysicalState) (ω : _root_.Foundation.Rung0.CountableMarkedLocalClocks.Sample) (K : _root_.Nat),
      _root_.Foundation.Rung0.SquareChainInfiniteVolume.GoodAt 0 s0 → _root_.Foundation.Rung0.FiniteRangeLineGraphicalProcess.GoodClocks _root_.Foundation.Rung0.SquareChainInfiniteVolume.clockSlabWidth ω →
      ω ∈ _root_.Foundation.Rung0.SquareChainLearningLiveness.quietEvent K →
      ∀ t : _root_.Real, 0 ≤ t → t ≤ (K : _root_.Real)*_root_.Foundation.Rung0.SquareChainLearningLiveness.Δ →
        ¬ _root_.Foundation.Rung0.SquareChainLearningLiveness.Reached 1 (_root_.Foundation.Rung0.SquareChainLearningLiveness.P ω s0 t)) ∧
    _root_.Foundation.Rung0.SquareChainLocalLearning.AmbientDistantControl ∧ _root_.Foundation.Rung0.SquareChainInfiniteVolume.AmbientOutsideSupportControl :=
  _root_.Foundation.Rung0.SquareChainLearningLiveness.liveness_boundary_controls

end
end IL01ExpectedContract

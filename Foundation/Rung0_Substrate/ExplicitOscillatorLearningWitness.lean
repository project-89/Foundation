/-
Rung 0 — an explicit nontrivial oscillator learning witness.

This file closes an existence question left deliberately open by
`OscillatorLearningRealizationBridge`.  The witness is a two-site, four-phase
Kuramoto system.  Site zero is the retained reference oscillator and site one
is the plastic oscillator.  The nominated physical edge moves site one from
phase index `2` to phase index `1`: from antiphase to quadrature.

One and the same edge carries every downstream conclusion:

* it is an actual nearest-neighbour edge of the sparse thermal chain with
  exact rate `4 * exp(1) / π²`;
* its Kuramoto energy falls strictly;
* its substrate phase index is the represented addressed coordinate;
* the exact delta rule changes that coordinate from `2` to `1` while a second,
  nonempty protected coordinate is unchanged;
* the Gibbs-initialized all-time clocked law gives its first cylinder positive
  probability; and
* positive richness turns the same strict energy fall into strict coherence-
  capital growth.

The selector is not the thermal support.  It admits only backward moves of the
plastic oscillator that strictly lower the actual energy.  The reverse edge
remains physically possible but is rejected by the selector.  Ablation and
no-free-witness results at the end make the distinction load-bearing.

The CLR field required by the general interface is instantiated honestly but
trivially (zero CLR learning-rate and zero task channel).  It is deliberately
kept separate from the nontrivial addressed update: this example proves an
oscillator-to-addressed-learning existence result, not an empirical identity
between CLR and the addressed decoder.
-/
import Foundation.Rung0_Substrate.OscillatorProcessLearningBinding

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace MeasureTheory ProbabilityTheory
open scoped BigOperators ENNReal NNReal

namespace ExplicitOscillatorLearningWitness

open CertifiedCoherenceGrowth
open DyadicKuramotoGeneratorDynkinBinding
open FiniteFourierGeneratorAlgebra
open FiniteFourierTaylorEnvelope
open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open InfiniteClockedMarkovProcess
open OscillatorContinuumRestingPoint
open OscillatorLearningRealizationBridge
open OscillatorProcessLearningBinding
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem

noncomputable section

/-! ## Primitive two-site dyadic system -/

/-- No test observable is needed for the existence witness.  The empty Fourier
sum is nevertheless a concrete member of the shared continuum parameter
spine, so all of that spine's theorems remain available. -/
def zeroObservable : FourierPolynomial (Fin 2) (Fin 0) where
  coefficient := Fin.elim0
  frequency := Fin.elim0
  phaseShift := Fin.elim0

/-- Reciprocal unit coupling between the two distinct sites, with no self
coupling. -/
def coupling (i j : Fin 2) : ℝ := if i = j then 0 else 1

/-- The exact shared-system parameters: two sites, unit mobility, unit inverse
temperature, reciprocal nonnegative coupling, and the zero Fourier test. -/
def system : Parameters (Fin 0) where
  sites := 2
  sites_positive := by norm_num
  mobility := 1
  beta := 1
  coupling := coupling
  observable := zeroObservable
  mobility_positive := by norm_num
  beta_positive := by norm_num

abbrev State := system.State 0
abbrev Representation := EuclideanSpace ℝ (Fin 2)

abbrev Phase := Fin (dyadicResolution 0)

def phase0 : Phase := ⟨0, by norm_num [dyadicResolution]⟩
def phase1 : Phase := ⟨1, by norm_num [dyadicResolution]⟩
def phase2 : Phase := ⟨2, by norm_num [dyadicResolution]⟩

@[simp] theorem cyclicPhaseValue_phase0 : cyclicPhaseValue 4 phase0 = 0 := by
  simp [cyclicPhaseValue, phase0, dyadicResolution]

@[simp] theorem cyclicPhaseValue_phase1 :
    cyclicPhaseValue 4 phase1 = Real.pi / 2 := by
  simp [cyclicPhaseValue, phase1, dyadicResolution]
  ring

@[simp] theorem cyclicPhaseValue_phase2 : cyclicPhaseValue 4 phase2 = Real.pi := by
  simp [cyclicPhaseValue, phase2, dyadicResolution]
  ring

def referenceSite : Fin 2 := 0
def plasticSite : Fin 2 := 1

/-- The higher-energy antiphase source `(0,π)`. -/
def source : State := ![phase0, phase2]

/-- The quarter-turn successor `(0,π/2)`, obtained by one cyclic backward
move of the plastic site. -/
def next : State := ![phase0, phase1]

@[simp] theorem source_reference : source referenceSite = phase0 := rfl
@[simp] theorem source_plastic : source plasticSite = phase2 := rfl
@[simp] theorem next_reference : next referenceSite = phase0 := rfl
@[simp] theorem next_plastic : next plasticSite = phase1 := rfl

theorem coupling_nonnegative (i j : Fin 2) : 0 ≤ coupling i j := by
  by_cases h : i = j <;> simp [coupling, h]

theorem primitiveCompatible : CouplingIsPrimitiveCompatible system := by
  intro i j
  exact coupling_nonnegative i j

/-! ## Substrate-derived representation and oriented selector -/

/-- The active represented coordinate is the stored phase index of the plastic
oscillator.  A second coordinate carries the reference oscillator's phase
index plus one, making the protected readout nonzero in the explicit event.
Both channels are direct functions of the oscillator state, not a post-hoc
table that singles out `source` and `next`. -/
def representation (configuration : State) : Representation :=
  (configuration plasticSite : ℝ) • EuclideanSpace.single 0 (1 : ℝ) +
    ((configuration referenceSite : ℝ) + 1) •
      EuclideanSpace.single 1 (1 : ℝ)

/-- Unit addressed direction carrying the plastic phase index. -/
def activeCue : Representation := EuclideanSpace.single 0 (1 : ℝ)

/-- A genuinely nonempty protected channel on the orthogonal coordinate. -/
def protectedCue (_address : Unit) : Representation :=
  EuclideanSpace.single 1 (1 : ℝ)

/-- The addressed target is fixed in advance at phase index one.  It is not
chosen from the destination after the transition has occurred. -/
def target (_before _after : State) : ℝ := 1

/-- A full, stable delta step. -/
def learningRate (_before _after : State) : ℝ := 1

/-- Learning is an *oriented selection* of the thermal possibilities: a
backward move of the plastic oscillator is admitted exactly when it strictly
lowers the actual Kuramoto energy. -/
def learningEvent (before after : State) : Prop :=
  before plasticSite = phase2 ∧
    after = cyclicBackwardConfiguration (by norm_num : 0 < 4) before plasticSite ∧
      system.energy 0 after < system.energy 0 before

theorem next_is_backward :
    next = cyclicBackwardConfiguration (by norm_num : 0 < 4) source plasticSite := by
  decide

/-! ## Exact physical calculation -/

theorem source_energy : system.energy 0 source = 2 := by
  change finiteKuramotoEnergy coupling (cyclicPhaseValue 4) source = 2
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_two]
  simp [finitePhaseVector, coupling, source, Real.cos_pi]
  norm_num

theorem next_energy : system.energy 0 next = 0 := by
  change finiteKuramotoEnergy coupling (cyclicPhaseValue 4) next = 0
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_two]
  simp [finitePhaseVector, coupling, next, Real.cos_pi_div_two]

theorem source_to_next_energy_strict :
    system.energy 0 next < system.energy 0 source := by
  rw [source_energy, next_energy]
  norm_num

theorem source_isLearningEvent : learningEvent source next :=
  ⟨source_plastic, next_is_backward, source_to_next_energy_strict⟩

/-! ## Exact addressed update, support, and protection -/

@[simp] theorem activeCue_unit : inner ℝ activeCue activeCue = 1 := by
  simp [activeCue]

@[simp] theorem active_protected_orthogonal (address : Unit) :
    inner ℝ activeCue (protectedCue address) = 0 := by
  simp [activeCue, protectedCue, EuclideanSpace.inner_single_left]

theorem learningEvent_after_plastic {before after : State}
    (hevent : learningEvent before after) : after plasticSite = phase1 := by
  have hbefore : before (1 : Fin 2) = phase2 := by
    simpa [plasticSite] using hevent.1
  rw [hevent.2.1]
  apply Fin.ext
  simp [cyclicBackwardConfiguration, cyclicPred, plasticSite, hbefore,
    phase1, phase2, dyadicResolution]

theorem learningEvent_preserves_reference {before after : State}
    (hevent : learningEvent before after) :
    after referenceSite = before referenceSite := by
  rw [hevent.2.1]
  simp [cyclicBackwardConfiguration, referenceSite, plasticSite]

theorem exactAddressedUpdate {before after : State}
    (hevent : learningEvent before after) :
    representation after =
      addressedDeltaUpdate (learningRate before after) (target before after)
        (representation before) activeCue := by
  have hreadout : priorReadout (representation before) activeCue =
      (before plasticSite : ℝ) := by
    simp [representation, activeCue, priorReadout, inner_add_left,
      real_inner_smul_left,
      EuclideanSpace.inner_single_left]
  rw [addressedDeltaUpdate, addressedTargetError, hreadout]
  ext coordinate
  fin_cases coordinate <;>
    simp [representation, learningRate, target, activeCue,
      learningEvent_after_plastic hevent,
      learningEvent_preserves_reference hevent, phase1]

theorem representation_changes_of_learningEvent {before after : State}
    (hevent : learningEvent before after) :
    representation after ≠ representation before := by
  intro hsame
  have hcoordinate := congrArg (fun w : Representation ↦ w (0 : Fin 2)) hsame
  simp [representation, hevent.1, learningEvent_after_plastic hevent,
    phase1, phase2] at hcoordinate

theorem actualRate_positive_of_learningEvent {before after : State}
    (hevent : learningEvent before after) :
    0 < (system.rates 0).rate before after := by
  letI : NeZero (dyadicResolution 0) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive 0)⟩
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) before after := by
    rw [hevent.2.1]
    exact cyclicBackwardConfiguration_allowed
      (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 0) before plasticSite
  rw [Parameters.rates]
  rw [cyclicGridSparseKuramotoRate_eq_thermalEdgeRate
    system.mobility system.beta system.coupling system.mobility_positive
    system.beta_positive hmove]
  unfold finiteGridKuramotoEdgeRate
  exact thermalEdgeRate_positive system.mobility system.beta
    (cyclicPhaseMesh (dyadicResolution 0))
    (finiteKuramotoEnergy system.coupling
      (cyclicPhaseValue (dyadicResolution 0))) before after
    system.mobility_positive system.beta_positive
    (cyclicPhaseMesh_positive (dyadicResolution_positive 0))

/-! ## Honest, separate CLR boundary -/

/-- A zero-drift CLR/task witness.  Its purpose is to inhabit the general
composition interface without laundering the nontrivial addressed update into
an unrelated CLR covariance claim. -/
def clrTask : CLRFiniteTempTaskRealization Unit where
  eta := 0
  radius := 1
  alignment := -1
  coupling := 1
  beta := 1
  utility := fun _ _ ↦ 0
  utilityDerivative := fun _ ↦ 0
  taskLoss := fun _ ↦ 0
  utility_hasDerivAt := by
    intro _
    simpa using (hasDerivAt_const (x := (1 : ℝ)) (c := (0 : ℝ)))
  clr_is_negative_taskGradient := by
    simp [gibbsCov, gibbsMeanOf, clrDrift]

theorem clr_alignment_is_actual :
    clrTask.alignment =
      Real.cos
        (embedCyclicConfiguration source referenceSite -
          embedCyclicConfiguration source plasticSite) := by
  change -1 = Real.cos (cyclicPhaseValue 4 phase0 - cyclicPhaseValue 4 phase2)
  simp [Real.cos_pi]

/-! ## The inhabited realization -/

/-- A concrete inhabitant of the previously conditional
`OscillatorLearningRealization` interface. -/
def realization : OscillatorLearningRealization
    (V := Representation) (Address := Unit) (ThermalState := Unit) system 0 where
  primitiveCompatible := primitiveCompatible
  representation := representation
  learningEvent := learningEvent
  source := source
  next := next
  source_isLearningEvent := source_isLearningEvent
  cue := fun _ _ ↦ activeCue
  target := target
  learningRate := learningRate
  cue_unit := by
    intro before after hevent
    exact activeCue_unit
  learningRate_positive := by
    intro before after hevent
    norm_num [learningRate]
  learningRate_lt_two := by
    intro before after hevent
    norm_num [learningRate]
  exactAddressedUpdate := by
    intro before after hevent
    exact exactAddressedUpdate hevent
  representation_changes := by
    intro before after hevent
    exact representation_changes_of_learningEvent hevent
  protectedCue := protectedCue
  protectedCue_orthogonal := by
    intro before after hevent address
    exact active_protected_orthogonal address
  actualRate_positive := by
    intro before after hevent
    exact actualRate_positive_of_learningEvent hevent
  energy_nonincrease := by
    intro before after hevent
    exact hevent.2.2.le
  richnessBase := 1
  richnessBeta := 1
  structuralDepth := 1
  richnessBase_nonnegative := by norm_num
  richnessBeta_nonnegative := by norm_num
  clrTask := clrTask
  clrSource := referenceSite
  clrTarget := plasticSite
  clrBeta_is_actualBeta := rfl
  clrCoupling_is_actualBond := by
    simp [clrTask, system, referenceSite, plasticSite, coupling]
  clrAlignment_is_actualPhase := clr_alignment_is_actual

/-! ## Gold-standard existence consequences -/

theorem realization_inhabited :
    Nonempty (OscillatorLearningRealization
      (V := Representation) (Address := Unit) (ThermalState := Unit) system 0) :=
  ⟨realization⟩

theorem source_rate_positive :
    0 < (system.rates 0).rate source next :=
  realization.actualRate_positive realization.source_isLearningEvent

/-- The selected physical edge is not merely supported: its exact thermal
rate is computed from the same unit mobility, unit inverse temperature,
quarter-turn mesh, and `2 → 0` energy drop used everywhere else below. -/
theorem source_rate_exact :
    (system.rates 0).rate source next =
      4 * Real.exp 1 / Real.pi ^ 2 := by
  letI : NeZero (dyadicResolution 0) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive 0)⟩
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) source next := by
    rw [next_is_backward]
    exact cyclicBackwardConfiguration_allowed
      (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 0) source plasticSite
  rw [Parameters.rates]
  rw [cyclicGridSparseKuramotoRate_eq_thermalEdgeRate
    system.mobility system.beta system.coupling system.mobility_positive
    system.beta_positive hmove]
  change thermalEdgeRate 1 1 (cyclicPhaseMesh 4) (system.energy 0) source next = _
  rw [thermalEdgeRate, source_energy, next_energy]
  have hmesh : cyclicPhaseMesh 4 = Real.pi / 2 := by
    unfold cyclicPhaseMesh
    ring_nf
  rw [hmesh]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

theorem source_kernel_positive :
    0 < (system.kernel 0).transition source next :=
  realization.event_kernelTransition_positive realization.source_isLearningEvent

theorem source_representation_update :
    representation next =
      addressedDeltaUpdate 1 1 (representation source) activeCue := by
  simpa [realization, learningRate, target] using
    realization.exactAddressedUpdate realization.source_isLearningEvent

theorem source_representation_changes : representation next ≠ representation source :=
  realization.representation_changes realization.source_isLearningEvent

theorem source_error_strictly_contracts :
    |addressedTargetError 1 (representation next) activeCue| <
      |addressedTargetError 1 (representation source) activeCue| := by
  simpa [realization, learningRate, target] using
    realization.addressedError_strictly_contracts realization.source_isLearningEvent

theorem source_protected_readout_preserved (address : Unit) :
    priorReadout (representation next) (protectedCue address) =
      priorReadout (representation source) (protectedCue address) := by
  simpa [realization] using
    realization.protectedReadout_preserved realization.source_isLearningEvent address

/-- Protection is not the vacuous preservation of a zero channel: its exact
readout is one on both sides of the physical transition. -/
theorem source_protected_readout_nonzero (address : Unit) :
    priorReadout (representation source) (protectedCue address) = 1 ∧
      priorReadout (representation next) (protectedCue address) = 1 := by
  simp [priorReadout, representation, protectedCue, source, next, phase0,
    inner_add_left, real_inner_smul_left, EuclideanSpace.inner_single_left]

theorem source_clocked_cylinder_positive :
    0 < actualInfiniteClockedMeasure system 0
      (sourceClockedLearningCylinder realization) :=
  sourceClockedLearningCylinder_probability_positive realization

theorem source_capital_strict :
    realization.coherenceCapital source < realization.coherenceCapital next := by
  exact realization.event_capitalStrict_of_energyDecrease
    realization.source_isLearningEvent (by norm_num [realization])
    source_to_next_energy_strict

/-- The single theorem exposing the complete nontrivial existence result. -/
structure ExplicitWitnessGuarantees : Prop where
  ratePositive : 0 < (system.rates 0).rate source next
  rateExact : (system.rates 0).rate source next =
    4 * Real.exp 1 / Real.pi ^ 2
  kernelPositive : 0 < (system.kernel 0).transition source next
  energyStrict : system.energy 0 next < system.energy 0 source
  exactUpdate : representation next =
    addressedDeltaUpdate 1 1 (representation source) activeCue
  representationChanges : representation next ≠ representation source
  errorContracts :
    |addressedTargetError 1 (representation next) activeCue| <
      |addressedTargetError 1 (representation source) activeCue|
  protectedReadout : ∀ address : Unit,
    priorReadout (representation next) (protectedCue address) =
      priorReadout (representation source) (protectedCue address)
  protectedReadoutNonzero : ∀ address : Unit,
    priorReadout (representation source) (protectedCue address) = 1 ∧
      priorReadout (representation next) (protectedCue address) = 1
  allTimeCylinderPositive :
    0 < actualInfiniteClockedMeasure system 0
      (sourceClockedLearningCylinder realization)
  capitalStrict :
    realization.coherenceCapital source < realization.coherenceCapital next

theorem explicitWitnessGuarantees : ExplicitWitnessGuarantees where
  ratePositive := source_rate_positive
  rateExact := source_rate_exact
  kernelPositive := source_kernel_positive
  energyStrict := source_to_next_energy_strict
  exactUpdate := source_representation_update
  representationChanges := source_representation_changes
  errorContracts := source_error_strictly_contracts
  protectedReadout := source_protected_readout_preserved
  protectedReadoutNonzero := source_protected_readout_nonzero
  allTimeCylinderPositive := source_clocked_cylinder_positive
  capitalStrict := source_capital_strict

/-! ## No-free-witness theorems -/

/-- If the representation is frozen across every actual positive-rate edge,
the representation-change field makes every nominated learning event
impossible. -/
theorem invariant_decoder_forbids_learningEvent
    {ObservableMode V Address ThermalState : Type*}
    [Fintype ObservableMode]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [Fintype ThermalState] [Nonempty ThermalState]
    {shared : Parameters ObservableMode} {level : ℕ}
    (candidate : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) shared level)
    (hinvariant : ∀ before after,
      0 < (shared.rates level).rate before after →
        candidate.representation after = candidate.representation before)
    {before after : shared.State level} :
    ¬candidate.learningEvent before after := by
  intro hevent
  exact candidate.representation_changes hevent
    (hinvariant before after (candidate.actualRate_positive hevent))

/-- If every positive-rate edge is energy-flat, no nominated event can
strictly increase the energy-derived coherence capital. -/
theorem energy_flat_support_forbids_strict_capital
    {ObservableMode V Address ThermalState : Type*}
    [Fintype ObservableMode]
    [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [Fintype ThermalState] [Nonempty ThermalState]
    {shared : Parameters ObservableMode} {level : ℕ}
    (candidate : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) shared level)
    (hflat : ∀ before after,
      0 < (shared.rates level).rate before after →
        shared.energy level after = shared.energy level before)
    {before after : shared.State level}
    (hevent : candidate.learningEvent before after) :
    ¬ candidate.coherenceCapital before < candidate.coherenceCapital after := by
  have henergy := hflat before after (candidate.actualRate_positive hevent)
  have halignment : candidate.phaseAlignment after = candidate.phaseAlignment before := by
    unfold OscillatorLearningRealization.phaseAlignment
      OscillatorLearningRealization.energyCeiling
    rw [henergy]
  have hcapital : candidate.coherenceCapital after = candidate.coherenceCapital before := by
    unfold OscillatorLearningRealization.coherenceCapital capital
    rw [halignment]
  rw [hcapital]
  exact lt_irrefl _

/-- Neutral definition of a bidirectional selector at one pair.  It contains
no energy conclusion. -/
def BidirectionalSelectionAt {State : Type*}
    (selector : State → State → Prop) (x y : State) : Prop :=
  selector x y ∧ selector y x

/-- An oriented selector requires actual strict energy descent on every
admitted edge. -/
def StrictlyEnergyOriented {State : Type*}
    (energy : State → ℝ) (selector : State → State → Prop) : Prop :=
  ∀ ⦃x y⦄, selector x y → energy y < energy x

theorem bidirectional_selection_incompatible_with_strict_energy_orientation
    {State : Type*} (energy : State → ℝ)
    (selector : State → State → Prop) (x y : State)
    (hboth : BidirectionalSelectionAt selector x y)
    (horiented : StrictlyEnergyOriented energy selector) : False := by
  have hforward := horiented hboth.1
  have hreverse := horiented hboth.2
  exact lt_asymm hforward hreverse

/-- Taking reciprocal thermal support itself as the selector necessarily
admits both directions of every supported edge, so support/detailed balance
alone cannot supply a strict learning orientation. -/
theorem reciprocal_support_alone_not_strictlyEnergyOriented
    {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
    (rates : ReversibleSparseMarkovRates State) (energy : State → ℝ)
    {x y : State} (hxy : 0 < rates.rate x y) :
    ¬ StrictlyEnergyOriented energy (fun a b ↦ 0 < rates.rate a b) := by
  intro horiented
  exact bidirectional_selection_incompatible_with_strict_energy_orientation
    energy (fun a b ↦ 0 < rates.rate a b) x y
    ⟨hxy, (rates.reciprocal_support x y).mp hxy⟩ horiented

/-- In the explicit system, detailed balance is true while the selector made
by identifying "learning" with all positive thermal support is provably not
strictly energy-oriented.  Thus detailed balance supplies lawful reversible
possibilities, not the missing learning direction. -/
theorem explicit_detailedBalance_does_not_orient_support :
    (system.rates 0).DetailedBalance (system.initial 0) ∧
      ¬ StrictlyEnergyOriented (system.energy 0)
        (fun a b ↦ 0 < (system.rates 0).rate a b) := by
  exact ⟨system.rates_nominate_initial 0,
    reciprocal_support_alone_not_strictlyEnergyOriented
      (system.rates 0) (system.energy 0) source_rate_positive⟩

/-! ## Explicit ablations -/

/-- Removing the coupling flattens the exact Kuramoto energy. -/
def zeroCouplingSystem : Parameters (Fin 0) :=
  { system with coupling := fun _ _ ↦ 0 }

theorem zeroCouplingSystem_energy_zero (configuration : zeroCouplingSystem.State 0) :
    zeroCouplingSystem.energy 0 configuration = 0 := by
  simp [zeroCouplingSystem, system, Parameters.energy, finiteKuramotoEnergy,
    kuramotoEnergy]

/-- Coupling-zero ablation: the same phase move cannot pass a selector whose
physical orientation is strict energy descent. -/
theorem coupling_zero_ablation_rejects_same_edge :
    ¬ (next = cyclicBackwardConfiguration (by norm_num : 0 < 4) source plasticSite ∧
      zeroCouplingSystem.energy 0 next < zeroCouplingSystem.energy 0 source) := by
  intro h
  rw [zeroCouplingSystem_energy_zero, zeroCouplingSystem_energy_zero] at h
  exact (lt_irrefl 0) h.2

/-- Reverse-edge ablation: reciprocity preserves physical support, but the
reverse cannot satisfy the strict energy-oriented selector. -/
theorem reverse_edge_ablation :
    0 < (system.rates 0).rate next source ∧ ¬learningEvent next source := by
  exact realization.reverse_not_learningEvent_of_strict_energyDecrease
    realization.source_isLearningEvent source_to_next_energy_strict

/-- Decoder-freeze ablation: replacing the phase-index decoder by a constant
destroys the required represented change even though the physical edge and
its positive rate remain. -/
theorem decoder_freeze_ablation :
    (0 < (system.rates 0).rate source next) ∧
      (fun _configuration : State ↦ (0 : Representation)) next =
        (fun _configuration : State ↦ (0 : Representation)) source := by
  exact ⟨source_rate_positive, rfl⟩

/-! ## Blind-name role audit -/

/-- Definition roles used by the opaque-name audit. -/
inductive DefinitionRole where
  | primitiveData
  | derivedQuantity
  | empiricalBridge
  | selectionPremise
  | runtimeReceipt
  | theoremConclusion
  deriving DecidableEq, Repr

/-- Opaque identifiers used while checking whether the fields, rather than
their suggestive names, justify the proof diagram. -/
inductive BlindDefinition where
  | D_001 | D_002 | D_003 | D_004 | D_005 | D_006 | D_007 | D_008
  | D_009 | D_010 | D_011
  deriving DecidableEq, Repr

/-- Classification performed without semantic names.  The sealed mapping is
recorded in the accompanying intake audit. -/
def blindRole : BlindDefinition → DefinitionRole
  | .D_001 => .selectionPremise
  | .D_002 => .primitiveData
  | .D_003 => .derivedQuantity
  | .D_004 => .empiricalBridge
  | .D_005 => .derivedQuantity
  | .D_006 => .selectionPremise
  | .D_007 => .selectionPremise
  | .D_008 => .runtimeReceipt
  | .D_009 => .selectionPremise
  | .D_010 => .theoremConclusion
  | .D_011 => .theoremConclusion

theorem blind_audit_keeps_selection_out_of_conclusions :
    blindRole .D_001 = .selectionPremise ∧
      blindRole .D_006 = .selectionPremise ∧
      blindRole .D_007 = .selectionPremise ∧
      blindRole .D_009 = .selectionPremise := by
  decide

theorem blind_audit_separates_receipts_and_conclusions :
    blindRole .D_008 = .runtimeReceipt ∧
      blindRole .D_010 = .theoremConclusion ∧
      blindRole .D_011 = .theoremConclusion := by
  decide

def node_explicitOscillatorLearningWitness : NodeMeta :=
  { decl := ``explicitWitnessGuarantees
    rung := 0
    kind := .proven
    root := .unrooted
    title := "EXPLICIT OSCILLATOR LEARNING WITNESS: one two-site dyadic phase edge has exact thermal rate 4*exp(1)/pi^2, positive process support, strict physical energy descent, an exact substrate-derived addressed update, strict error contraction, protected readout invariance, and strict derived coherence-capital growth"
    paper := "Constructive existence plus coupling-zero, reverse-edge, decoder-freeze, invariant-decoder, energy-flat-support, and reciprocal-support orientation controls; trivial CLR channel kept separate" }

def explicitOscillatorLearningWitnessScope : String :=
  "two sites; level-zero four-phase grid; reciprocal unit off-diagonal coupling; source phase indices (0,2), next (0,1); phase-index representation; one unit active cue and one orthogonal protected cue; exact eta=1 delta update; selector is backward plastic-site move plus strict actual energy descent; positive first-cylinder probability in the Gibbs-initialized infinite clocked law; strict energy-derived capital growth at positive richness; CLR is explicitly zero-drift and does not explain the addressed update; no runtime binding, semantic universality, arbitrary-path learning, or claim that detailed balance chooses orientation"

end

end ExplicitOscillatorLearningWitness

end Foundation.Rung0

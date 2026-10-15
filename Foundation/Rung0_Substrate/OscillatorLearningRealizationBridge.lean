/-
Rung 0 — the finite oscillator-to-learning-system realization bridge.

The shared continuum resting point fixes an actual dyadic Kuramoto chain, but
an oscillator transition is not thereby a learning update.  This module makes
the missing semantic seam explicit and then derives everything on the far
side of it.

`OscillatorLearningRealization` nominates a nonempty class of transitions of
one actual finite oscillator chain and supplies three independently auditable
bindings:

* representation: the nominated transition decodes to the exact addressed
  delta update, with a unit cue and a stable, nonzero learning step;
* dynamics: the transition has positive rate in the *same* sparse Kuramoto
  chain used by `OscillatorContinuumRestingPoint`;
* physical selection: the transition does not increase that chain's actual
  finite Kuramoto energy.

The last field is not a disguised capital conclusion.  Capital is defined
below from the derived energy ceiling `sum |K_ij|` and the existing nested
richness law.  Its nonnegativity and monotonicity are then proved.  Since the
thermal substrate has reciprocal support, the reverse physical transition is
also possible; a strict energy-descending learning event makes the reverse
transition fail the learning-event predicate.  Thus learning is an oriented
selection on reversible thermal possibilities, not detailed balance renamed.

An explicit CLR/task realization is bound to one actual coupling and phase
pair.  Its local task descent is reused, not inferred for an arbitrary task.
No finite-horizon word is called an infinite process, and no path-law
convergence is asserted here.
-/
import Foundation.Rung0_Substrate.ActualTimedOscillatorBinding
import Foundation.Rung0_Substrate.OscillatoryPrimitiveGeneration
import Foundation.Rung0_Substrate.OscillatoryCoherenceCapitalGrowth

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace MeasureTheory
open scoped BigOperators NNReal

namespace OscillatorLearningRealizationBridge

open CertifiedCoherenceGrowth
open ClockedFiniteWordLaw
open DyadicClockedOscillatorBinding
open DyadicKuramotoLocalCharacteristics
open DyadicKuramotoGeneratorDynkinBinding
open FiniteMarkovThermodynamics
open FinitePhaseGridGeneratorConsistency
open OscillatorContinuumRestingPoint
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization
open TimedFiniteWordLaw
open ActualTimedOscillatorBinding

noncomputable section

universe u v w

variable {ObservableMode : Type u} [Fintype ObservableMode]
variable {V : Type v} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable {Address : Type w}
variable {ThermalState : Type*} [Fintype ThermalState] [Nonempty ThermalState]

/-! ## Primitive carrier rooted in the exact shared finite system -/

/-- The nonnegative-coupling boundary required to view a real Kuramoto matrix
as Foundation's primitive `Coupling` carrier.  Signed/frustrated matrices do
not satisfy this bridge without a separate representation theorem. -/
def CouplingIsPrimitiveCompatible
    (system : Parameters ObservableMode) : Prop :=
  ∀ i j, 0 ≤ system.coupling i j

/-- The shared finite phase configuration, seen as Foundation's two primitive
carriers.  The amplitude is the unit amplitude; the real phase representative
is coerced to the quotient circle, and the primitive coupling is the exact
nonnegative real matrix packaged as `NNReal`. -/
def primitiveSystem
    (system : Parameters ObservableMode) (level : ℕ)
    (hcompat : CouplingIsPrimitiveCompatible system) :
    OscillatoryPrimitiveSystem (Fin system.sites) (system.State level) where
  oscillator configuration site :=
    { phase := cyclicPhaseValue (dyadicResolution level) (configuration site)
      amp := 1 }
  coupling _configuration i j := ⟨system.coupling i j, hcompat i j⟩

@[simp]
theorem primitiveSystem_coupling_coe
    (system : Parameters ObservableMode) (level : ℕ)
    (hcompat : CouplingIsPrimitiveCompatible system)
    (configuration : system.State level) (i j : Fin system.sites) :
    (((primitiveSystem system level hcompat).coupling configuration i j : ℝ)) =
      system.coupling i j :=
  rfl

@[simp]
theorem primitiveSystem_unitAmplitude
    (system : Parameters ObservableMode) (level : ℕ)
    (hcompat : CouplingIsPrimitiveCompatible system)
    (configuration : system.State level) (i : Fin system.sites) :
    ((primitiveSystem system level hcompat).oscillator configuration i).amp = 1 :=
  rfl

/-! ## Central representation / dynamics / learning witness -/

/-- A non-vacuous learning interface on one exact dyadic oscillator chain.

No field states target-error contraction, task-score increase, capital
legality, or trace monotonicity.  Those are the conclusions below.  The
load-bearing empirical/mathematical work is instead visible as exact decoder,
support, and energy-ordering fields. -/
structure OscillatorLearningRealization
    (system : Parameters ObservableMode) (level : ℕ) where
  primitiveCompatible : CouplingIsPrimitiveCompatible system

  representation : system.State level → V
  learningEvent : system.State level → system.State level → Prop
  source : system.State level
  next : system.State level
  source_isLearningEvent : learningEvent source next

  cue : system.State level → system.State level → V
  target : system.State level → system.State level → ℝ
  learningRate : system.State level → system.State level → ℝ
  cue_unit : ∀ {before after}, learningEvent before after →
    inner ℝ (cue before after) (cue before after) = 1
  learningRate_positive : ∀ {before after}, learningEvent before after →
    0 < learningRate before after
  learningRate_lt_two : ∀ {before after}, learningEvent before after →
    learningRate before after < 2
  exactAddressedUpdate : ∀ {before after}, learningEvent before after →
    representation after =
      addressedDeltaUpdate (learningRate before after) (target before after)
        (representation before) (cue before after)
  representation_changes : ∀ {before after}, learningEvent before after →
    representation after ≠ representation before

  protectedCue : Address → V
  protectedCue_orthogonal : ∀ {before after}, learningEvent before after →
    ∀ address, inner ℝ (cue before after) (protectedCue address) = 0

  actualRate_positive : ∀ {before after}, learningEvent before after →
    0 < (system.rates level).rate before after
  energy_nonincrease : ∀ {before after}, learningEvent before after →
    system.energy level after ≤ system.energy level before

  richnessBase : ℝ
  richnessBeta : ℝ
  structuralDepth : ℕ
  richnessBase_nonnegative : 0 ≤ richnessBase
  richnessBeta_nonnegative : 0 ≤ richnessBeta

  clrTask : CLRFiniteTempTaskRealization ThermalState
  clrSource : Fin system.sites
  clrTarget : Fin system.sites
  clrBeta_is_actualBeta : clrTask.beta = system.beta
  clrCoupling_is_actualBond :
    clrTask.coupling = system.coupling clrSource clrTarget
  clrAlignment_is_actualPhase :
    clrTask.alignment =
      Real.cos
        (embedCyclicConfiguration source clrSource -
          embedCyclicConfiguration source clrTarget)

namespace OscillatorLearningRealization

variable {system : Parameters ObservableMode} {level : ℕ}

/-- The energy ceiling is derived uniformly from the actual coupling matrix. -/
def energyCeiling
    (_realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) : ℝ :=
  kuramotoCouplingL1 system.coupling

/-- Phase alignment is actual finite Kuramoto energy reserve. -/
def phaseAlignment
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (configuration : system.State level) : ℝ :=
  realization.energyCeiling - system.energy level configuration

/-- Structural richness reuses the existing NPD-depth law. -/
def structuralRichness
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) : ℝ :=
  UniversalCoherence.nestedStructuralRichness realization.richnessBase
    realization.richnessBeta realization.structuralDepth

/-- The derived finite-state coherence capital. -/
def coherenceCapital
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (configuration : system.State level) : ℝ :=
  capital (realization.phaseAlignment configuration) realization.structuralRichness

theorem phaseAlignment_nonnegative
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (configuration : system.State level) :
    0 ≤ realization.phaseAlignment configuration := by
  have habs := abs_finiteKuramotoEnergy_le_couplingL1 system.coupling configuration
  have henergy : system.energy level configuration ≤
      kuramotoCouplingL1 system.coupling := by
    exact (le_abs_self (system.energy level configuration)).trans (by
      simpa [Parameters.energy] using habs)
  unfold phaseAlignment energyCeiling
  linarith

theorem structuralRichness_nonnegative
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    0 ≤ realization.structuralRichness :=
  UniversalCoherence.nestedStructuralRichness_nonneg
    realization.richnessBase_nonnegative realization.richnessBeta_nonnegative

theorem coherenceCapital_nonnegative
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (configuration : system.State level) :
    0 ≤ realization.coherenceCapital configuration :=
  UniversalCoherence.capital_nonneg_of_factors
    (realization.phaseAlignment_nonnegative configuration)
    realization.structuralRichness_nonnegative

/-- A represented learning event cannot have zero addressed error: the exact
delta update would then leave its representation unchanged. -/
theorem addressedError_ne_zero
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    addressedTargetError (realization.target before after)
      (realization.representation before) (realization.cue before after) ≠ 0 := by
  intro hzero
  have hupdate := realization.exactAddressedUpdate hevent
  have hsame : realization.representation after =
      realization.representation before := by
    rw [hupdate]
    simp [addressedDeltaUpdate, hzero]
  exact realization.representation_changes hevent hsame

theorem event_states_ne
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) : before ≠ after := by
  intro hsame
  subst after
  exact realization.representation_changes hevent rfl

/-- Every nominated oscillator learning event strictly contracts its decoded
addressed error by the existing exact delta-rule theorem. -/
theorem addressedError_strictly_contracts
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    |addressedTargetError (realization.target before after)
        (realization.representation after) (realization.cue before after)| <
      |addressedTargetError (realization.target before after)
        (realization.representation before) (realization.cue before after)| := by
  rw [realization.exactAddressedUpdate hevent]
  exact addressedDelta_unit_strictly_contracts
    (realization.learningRate before after) (realization.target before after)
    (realization.representation before) (realization.cue before after)
    (realization.cue_unit hevent)
    (realization.learningRate_positive hevent)
    (realization.learningRate_lt_two hevent)
    (realization.addressedError_ne_zero hevent)

theorem taskFitScore_strictly_increases
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    taskFitScore (realization.target before after) (realization.cue before after)
        (realization.representation before) <
      taskFitScore (realization.target before after) (realization.cue before after)
        (realization.representation after) :=
  taskFitScore_strict_of_abs_error_strict _ _ _ _
    (realization.addressedError_strictly_contracts hevent)

/-- Every protected orthogonal readout is exactly invariant across the event. -/
theorem protectedReadout_preserved
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) (address : Address) :
    priorReadout (realization.representation after) (realization.protectedCue address) =
      priorReadout (realization.representation before) (realization.protectedCue address) := by
  rw [realization.exactAddressedUpdate hevent]
  exact addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    (realization.protectedCue_orthogonal hevent address)

/-- The represented event is exactly an existing protected-task certificate;
its capital consequence is still proved separately from physical energy. -/
theorem event_protectedTaskStep
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    ProtectedTaskStep
      (fun configuration address ↦
        priorReadout (realization.representation configuration)
          (realization.protectedCue address))
      (fun configuration ↦
        taskFitScore (realization.target before after)
          (realization.cue before after) (realization.representation configuration))
      before after where
  preservesReadout := realization.protectedReadout_preserved hevent
  scoreNondecreasing := (realization.taskFitScore_strictly_increases hevent).le

/-- The event's actual energy ordering derives, rather than stores, coherence-
capital legality. -/
theorem event_capitalLegal
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    CapitalLegal realization.coherenceCapital before after := by
  have halignment : realization.phaseAlignment before ≤
      realization.phaseAlignment after := by
    unfold phaseAlignment energyCeiling
    linarith [realization.energy_nonincrease hevent]
  unfold CapitalLegal coherenceCapital capital
  exact mul_le_mul_of_nonneg_right halignment
    realization.structuralRichness_nonnegative

theorem event_certifiedStep
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    CertifiedStep realization.coherenceCapital before after :=
  CertifiedStep.commit (realization.event_capitalLegal hevent)

theorem event_capitalStrict_of_energyDecrease
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (_hevent : realization.learningEvent before after)
    (hbase : 0 < realization.richnessBase)
    (henergy : system.energy level after < system.energy level before) :
    realization.coherenceCapital before < realization.coherenceCapital after := by
  have halignment : realization.phaseAlignment before <
      realization.phaseAlignment after := by
    unfold phaseAlignment energyCeiling
    linarith
  have hrichness : 0 < realization.structuralRichness :=
    OscillatoryCoherenceCapitalGrowth.nestedStructuralRichness_pos
      hbase realization.richnessBeta_nonnegative
  unfold coherenceCapital capital
  exact mul_lt_mul_of_pos_right halignment hrichness

/-- Positive actual rate in the same shared system gives positive probability
under its canonical uniformized kernel. -/
theorem event_kernelTransition_positive
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    0 < (system.kernel level).transition before after := by
  simpa [Parameters.kernel] using
    (system.clock level).transition_positive_of_rate_positive
      (system.rates level) (realization.actualRate_positive hevent)

/-- The same positive-rate event is an actual one-coordinate cyclic move,
including the stored circle seam. -/
theorem event_isCyclicNearestNeighborMove
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    CyclicNearestNeighborMove (dyadicResolution_positive level) before after := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  simpa [Parameters.rates] using
    (cyclicGridSparseKuramotoRate_positive_implies_move
      system.mobility system.beta system.coupling system.mobility_positive
      system.beta_positive (realization.actualRate_positive hevent))

/-- Thermal support is reciprocal even though the learning gate is oriented. -/
theorem reverse_actualRate_positive
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    0 < (system.rates level).rate after before :=
  ((system.rates level).reciprocal_support before after).mp
    (realization.actualRate_positive hevent)

/-- With strict energy descent, the physically supported reverse move cannot
also pass the learning-event gate.  This is the sharp selection boundary. -/
theorem reverse_not_learningEvent_of_strict_energyDecrease
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after)
    (henergy : system.energy level after < system.energy level before) :
    0 < (system.rates level).rate after before ∧
      ¬ realization.learningEvent after before := by
  constructor
  · exact realization.reverse_actualRate_positive hevent
  · intro hreverse
    have := realization.energy_nonincrease hreverse
    exact (not_le_of_gt henergy) this

/-- The CLR task is tied to an actual bond and actual stored phase pair. -/
theorem clrChannels_bound
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    realization.clrTask.beta = system.beta ∧
      realization.clrTask.coupling =
        system.coupling realization.clrSource realization.clrTarget ∧
      realization.clrTask.alignment =
        Real.cos
          (embedCyclicConfiguration realization.source realization.clrSource -
            embedCyclicConfiguration realization.source realization.clrTarget) :=
  ⟨realization.clrBeta_is_actualBeta, realization.clrCoupling_is_actualBond,
    realization.clrAlignment_is_actualPhase⟩

/-- Existing CLR/EP work now yields local task descent on the bound actual
bond.  It remains a local scalar-coupling theorem, not a stochastic-process
learning theorem. -/
theorem clrExpectedTaskLoss_localDescent
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    HasDerivAt
      (fun t ↦ realization.clrTask.expectedTaskLoss
        (realization.clrTask.clrLine t))
      (-(clrDrift realization.clrTask.eta realization.clrTask.radius
        realization.clrTask.alignment realization.clrTask.coupling) ^ 2) 0 :=
  realization.clrTask.expectedTaskLoss_alongCLRLine_hasDerivAt

/-! ## Event and whole-system consequence bundles -/

structure EventGuarantees
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (before after : system.State level) : Prop where
  actualRate : 0 < (system.rates level).rate before after
  actualKernel : 0 < (system.kernel level).transition before after
  cyclicMove : CyclicNearestNeighborMove (dyadicResolution_positive level) before after
  reverseRate : 0 < (system.rates level).rate after before
  exactUpdate : realization.representation after =
    addressedDeltaUpdate (realization.learningRate before after)
      (realization.target before after) (realization.representation before)
      (realization.cue before after)
  errorContracts :
    |addressedTargetError (realization.target before after)
        (realization.representation after) (realization.cue before after)| <
      |addressedTargetError (realization.target before after)
        (realization.representation before) (realization.cue before after)|
  taskFitIncreases :
    taskFitScore (realization.target before after) (realization.cue before after)
        (realization.representation before) <
      taskFitScore (realization.target before after) (realization.cue before after)
        (realization.representation after)
  protectedReadouts : ∀ address,
    priorReadout (realization.representation after) (realization.protectedCue address) =
      priorReadout (realization.representation before) (realization.protectedCue address)
  protectedTask : ProtectedTaskStep
    (fun configuration address ↦
      priorReadout (realization.representation configuration)
        (realization.protectedCue address))
    (fun configuration ↦
      taskFitScore (realization.target before after) (realization.cue before after)
        (realization.representation configuration))
    before after
  capitalNonnegativeBefore : 0 ≤ realization.coherenceCapital before
  capitalNonnegativeAfter : 0 ≤ realization.coherenceCapital after
  capitalLegal : CapitalLegal realization.coherenceCapital before after

theorem eventGuarantees
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    EventGuarantees realization before after where
  actualRate := realization.actualRate_positive hevent
  actualKernel := realization.event_kernelTransition_positive hevent
  cyclicMove := realization.event_isCyclicNearestNeighborMove hevent
  reverseRate := realization.reverse_actualRate_positive hevent
  exactUpdate := realization.exactAddressedUpdate hevent
  errorContracts := realization.addressedError_strictly_contracts hevent
  taskFitIncreases := realization.taskFitScore_strictly_increases hevent
  protectedReadouts := realization.protectedReadout_preserved hevent
  protectedTask := realization.event_protectedTaskStep hevent
  capitalNonnegativeBefore := realization.coherenceCapital_nonnegative before
  capitalNonnegativeAfter := realization.coherenceCapital_nonnegative after
  capitalLegal := realization.event_capitalLegal hevent

/-- One theorem joins the already-proved finite-to-continuum substrate, actual
timed finite-horizon law, bound CLR channel, and non-vacuous represented
learning event. -/
structure Guarantees
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) : Prop where
  substrate : TheoremBundle system
  timed : ∀ duration : ℝ≥0,
    (Measure.map TimedFiniteWordLaw.forgetTimes
        (actualTimedMeasure system level duration) =
      (system.wordPMF level duration).toMeasure) ∧
    (Measure.map TimedFiniteWordLaw.count
        (actualTimedMeasure system level duration) =
      ClockedOscillatorIncrementBound.poissonClockCountLaw
        (system.clockFrequencyNN level) duration) ∧
    system.wordExpectedSquaredJumpVariation level duration ≤
      duration * system.clockConstant
  sourceLearning : EventGuarantees realization realization.source realization.next
  clrBinding : realization.clrTask.beta = system.beta ∧
    realization.clrTask.coupling =
      system.coupling realization.clrSource realization.clrTarget ∧
    realization.clrTask.alignment =
      Real.cos
        (embedCyclicConfiguration realization.source realization.clrSource -
          embedCyclicConfiguration realization.source realization.clrTarget)
  clrTaskDescent : HasDerivAt
    (fun t ↦ realization.clrTask.expectedTaskLoss (realization.clrTask.clrLine t))
    (-(clrDrift realization.clrTask.eta realization.clrTask.radius
      realization.clrTask.alignment realization.clrTask.coupling) ^ 2) 0

theorem guarantees
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    Guarantees realization where
  substrate := restingPointBundle system
  timed duration :=
    ⟨actualTimedMeasure_map_forgetTimes system level duration,
      actualTimedMeasure_map_count system level duration,
      system.wordExpectedSquaredJumpVariation_le_clockConstant level duration⟩
  sourceLearning := realization.eventGuarantees realization.source_isLearningEvent
  clrBinding := realization.clrChannels_bound
  clrTaskDescent := realization.clrExpectedTaskLoss_localDescent

/-- Any run made entirely of nominated learning events has monotone derived
coherence capital.  This is selection-law monotonicity, not a claim about an
unfiltered equilibrium trajectory. -/
theorem learningTrace_capitalMonotone
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (run : ℕ → system.State level)
    (hstep : ∀ n, realization.learningEvent (run n) (run (n + 1))) :
    Monotone (fun n ↦ realization.coherenceCapital (run n)) :=
  CertifiedCoherenceGrowth.certifiedTrace_monotone realization.coherenceCapital run
    (fun n ↦ realization.event_certifiedStep (hstep n))

/-- The standard fail-closed gate accepts a nominated learning event exactly,
because its physical capital legality was derived from energy ordering. -/
theorem legalityGate_accepts_learningEvent
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    {before after : system.State level}
    (hevent : realization.learningEvent before after) :
    legalityGate realization.coherenceCapital before after = after := by
  have hlegal : realization.coherenceCapital before ≤
      realization.coherenceCapital after :=
    realization.event_capitalLegal hevent
  unfold legalityGate
  rw [if_pos hlegal]

/-- A capital-decreasing proposal restores the complete oscillator
configuration, not merely its score. -/
theorem legalityGate_exactRollback
    (realization : OscillatorLearningRealization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (before proposed : system.State level)
    (hrejected : realization.coherenceCapital proposed <
      realization.coherenceCapital before) :
    legalityGate realization.coherenceCapital before proposed = before := by
  simp [legalityGate, not_le.mpr hrejected]

end OscillatorLearningRealization

def node_oscillatorLearningRealizationBridge : NodeMeta :=
  { decl := ``OscillatorLearningRealization.guarantees
    rung := 0
    kind := .proven
    root := .unrooted
    title := "OSCILLATOR-TO-LEARNING REALIZATION: one nonempty class of actual sparse Kuramoto transitions, explicitly decoded as stable addressed updates and selected by nonincreasing physical energy, inherits the shared continuum/timed substrate laws, strict task-error contraction, protected readouts, CLR local descent, and derived nondecreasing coherence capital"
    paper := "Explicit realization seam; no runtime decoder, universal semantics, unfiltered-path capital ascent, or stochastic-process convergence claim" }

def oscillatorLearningRealizationBridgeScope : String :=
  "same positive-site Parameters system and dyadic level; primitive-compatible nonnegative coupling; actual positive sparse rate; exact represented addressed delta update with unit cue and 0<eta<2; representation changes; orthogonal protected readouts; actual finite-energy nonincrease; nested structural richness; CLR task bridge bound to one actual bond and phase pair; derived strict task-fit gain and weak coherence-capital growth; actual timed finite-horizon marginals and QV bound inherited; reverse physical rate remains positive and strict energy descent excludes its reverse from the learning gate; no decoder construction, no claim every thermal move learns, no runtime receipt, no cross-horizon process, no path-law convergence, no semantic emergence"

end

end OscillatorLearningRealizationBridge

end Foundation.Rung0

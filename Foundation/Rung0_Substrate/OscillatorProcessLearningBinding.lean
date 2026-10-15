/-
Rung 0 — positive-probability learning events in the all-time oscillator law.

`OscillatorLearningRealizationBridge` nominates one exact learning transition
and proves that it has positive canonical transition probability, but it does
not by itself put that transition inside the infinite stochastic carrier.
`InfiniteClockedMarkovProcess` supplies the missing Ionescu--Tulcea law and its
prefix factorization.  This file evaluates that factorization at time zero.

The resulting first-transition cylinder has exactly

  Gibbs source mass * canonical transition mass,

so it has strictly positive probability in both the infinite state skeleton
and the joint skeleton/holding-time law.  The same nominated edge carries the
previously derived addressed-error contraction, protected readouts, capital
legality, reciprocal thermal support, and primitive-system realization.

The selection predicate and decoder remain supplied by
`OscillatorLearningRealization`.  Nothing here says that every thermal edge is
a learning event, that an arbitrary equilibrium trajectory has monotone
coherence capital, or that positive probability is a useful quantitative
frequency bound.
-/
import Foundation.Rung0_Substrate.InfiniteClockedMarkovProcess
import Foundation.Rung0_Substrate.OscillatorLearningRealizationBridge

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace MeasureTheory ProbabilityTheory
open SparseKuramotoGibbsLimitBinding
open FiniteMarkovThermodynamics
open FiniteNonequilibriumFreeEnergy
open FinitePhaseGridGeneratorConsistency
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open OscillatorContinuumRestingPoint
open OscillatorLearningRealizationBridge
open scoped ENNReal

namespace OscillatorProcessLearningBinding

open InfiniteClockedMarkovProcess

noncomputable section

/-! ## Exact first-transition probability in a generic finite skeleton -/

variable {State : Type*} [Fintype State] [Nonempty State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

omit [Nonempty State] in
/-- The time-zero marginal of the Ionescu--Tulcea skeleton is exactly its
supplied strict initial distribution. -/
theorem skeletonMeasure_map_zero
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map (fun path : ℕ → State ↦ path 0)
        (skeletonMeasure initial kernel) =
      (strictDistributionProbabilityMeasure initial : Measure State) := by
  unfold skeletonMeasure Kernel.trajMeasure
  rw [Measure.map_comp _ _ (by fun_prop)]
  have hmap :
      (Kernel.traj (fun n ↦ prefixTransitionKernel kernel n) 0).map
          (fun path : ℕ → State ↦ path 0) =
        Kernel.deterministic
          (fun history : (i : Finset.Iic 0) → State ↦
            history ⟨0, Finset.mem_Iic.mpr le_rfl⟩) (by fun_prop) := by
    have hfactor : (fun path : ℕ → State ↦ path 0) =
        (fun history : (i : Finset.Iic 0) → State ↦
          history ⟨0, Finset.mem_Iic.mpr le_rfl⟩) ∘
          Preorder.frestrictLe 0 := rfl
    rw [hfactor,
      Kernel.map_comp_right _ (Preorder.measurable_frestrictLe 0) (by fun_prop),
      Kernel.traj_map_frestrictLe,
      Kernel.partialTraj_self,
      Kernel.id_map]
  rw [hmap, Measure.deterministic_comp_eq_map]
  exact MeasurableEquiv.map_map_symm
    (MeasurableEquiv.piUnique (fun _ : Finset.Iic 0 ↦ State))

/-- The only length-one history with the nominated source value. -/
def zeroHistory (source : State) : (i : Finset.Iic 0) → State :=
  fun _ ↦ source

omit [Nonempty State] in
theorem skeletonMeasure_map_zeroPrefix
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    (skeletonMeasure initial kernel).map (Preorder.frestrictLe 0) =
      (strictDistributionProbabilityMeasure initial : Measure State).map
        (MeasurableEquiv.piUnique (fun _ : Finset.Iic 0 ↦ State)).symm := by
  rw [← MeasurableEquiv.map_apply_eq_iff_map_symm_apply_eq]
  calc
    ((skeletonMeasure initial kernel).map (Preorder.frestrictLe 0)).map
        (MeasurableEquiv.piUnique (fun _ : Finset.Iic 0 ↦ State)) =
      (skeletonMeasure initial kernel).map
        ((MeasurableEquiv.piUnique (fun _ : Finset.Iic 0 ↦ State)) ∘
          Preorder.frestrictLe 0) :=
      Measure.map_map
        (MeasurableEquiv.piUnique (fun _ : Finset.Iic 0 ↦ State)).measurable
        (Preorder.measurable_frestrictLe 0)
    _ = (skeletonMeasure initial kernel).map (fun path : ℕ → State ↦ path 0) := by
      congr
    _ = (strictDistributionProbabilityMeasure initial : Measure State) :=
      skeletonMeasure_map_zero initial kernel

omit [Fintype State] [Nonempty State] [MeasurableSingletonClass State] in
@[simp]
theorem piUnique_symm_apply (source : State) :
    (MeasurableEquiv.piUnique (fun _ : Finset.Iic 0 ↦ State)).symm source =
      zeroHistory source := by
  rfl

omit [Nonempty State] in
theorem skeletonMeasure_zeroPrefix_singleton
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (source : State) :
    (skeletonMeasure initial kernel).map (Preorder.frestrictLe 0)
        {zeroHistory source} =
      ENNReal.ofReal (initial.probability source) := by
  rw [skeletonMeasure_map_zeroPrefix initial kernel]
  rw [MeasurableEquiv.map_apply]
  have hpre :
      (MeasurableEquiv.piUnique (fun _ : Finset.Iic 0 ↦ State)).symm ⁻¹'
          {zeroHistory source} = {source} := by
    ext state
    simp only [Set.mem_preimage, Set.mem_singleton_iff]
    constructor
    · intro h
      simpa [zeroHistory] using congrFun h default
    · rintro rfl
      rfl
  rw [hpre]
  change (strictDistributionPMF initial).toMeasure {source} = _
  rw [(strictDistributionPMF initial).toMeasure_apply_singleton source
    (measurableSet_singleton source)]
  exact strictDistributionPMF_apply initial source

/-- The exact first-step cylinder selecting a nominated source and successor. -/
def firstTransitionCylinder (source nextState : State) : Set (ℕ → State) :=
  {path | path 0 = source ∧ path 1 = nextState}

omit [Fintype State] [Nonempty State] in
theorem measurableSet_firstTransitionCylinder (source nextState : State) :
    MeasurableSet (firstTransitionCylinder source nextState) := by
  exact
    ((measurableSet_singleton source).preimage (measurable_pi_apply 0)).inter
      ((measurableSet_singleton nextState).preimage (measurable_pi_apply 1))

omit [Nonempty State] in
/-- Exact first-cylinder evaluation from the Ionescu--Tulcea prefix/next-state
factorization.  In particular, this is not a receipt field. -/
theorem skeletonMeasure_firstTransitionCylinder
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (source nextState : State) :
    skeletonMeasure initial kernel (firstTransitionCylinder source nextState) =
      ENNReal.ofReal (initial.probability source) *
        ENNReal.ofReal (kernel.transition source nextState) := by
  let prefixSource : Set ((i : Finset.Iic 0) → State) := {zeroHistory source}
  let nextSingleton : Set State := {nextState}
  have hprefix : MeasurableSet prefixSource := measurableSet_singleton _
  have hnext : MeasurableSet nextSingleton := measurableSet_singleton _
  have hfactor := congrArg
    (fun measure : Measure (((i : Finset.Iic 0) → State) × State) ↦
      measure (prefixSource ×ˢ nextSingleton))
    (skeleton_prefix_next_factorization initial kernel 0)
  rw [Measure.compProd_apply_prod hprefix hnext] at hfactor
  rw [Measure.map_apply (by fun_prop) (hprefix.prod hnext)] at hfactor
  rw [lintegral_singleton] at hfactor
  have hpreimage :
      (fun path : ℕ → State ↦
          (Preorder.frestrictLe 0 path, path (0 + 1))) ⁻¹'
          (prefixSource ×ˢ nextSingleton) =
        firstTransitionCylinder source nextState := by
    ext path
    simp only [Set.mem_preimage, Set.mem_prod, Set.mem_singleton_iff,
      prefixSource, nextSingleton, firstTransitionCylinder]
    constructor
    · rintro ⟨hprefixPath, hnextPath⟩
      have hsource := congrFun hprefixPath default
      exact ⟨hsource, hnextPath⟩
    · rintro ⟨hsource, hnextPath⟩
      constructor
      · funext i
        cases Unique.eq_default i
        exact hsource
      · exact hnextPath
  rw [hpreimage] at hfactor
  rw [prefixTransitionKernel_apply] at hfactor
  change (transitionPMF kernel source).toMeasure {nextState} *
      (skeletonMeasure initial kernel).map (Preorder.frestrictLe 0)
        {zeroHistory source} =
    skeletonMeasure initial kernel (firstTransitionCylinder source nextState) at hfactor
  rw [(transitionPMF kernel source).toMeasure_apply_singleton nextState hnext] at hfactor
  rw [transitionPMF_apply] at hfactor
  rw [skeletonMeasure_zeroPrefix_singleton initial kernel source] at hfactor
  simpa [prefixSource, nextSingleton, zeroHistory, mul_comm] using hfactor.symm

omit [Nonempty State] in
theorem skeletonMeasure_firstTransitionCylinder_positive
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (source nextState : State)
    (htransition : 0 < kernel.transition source nextState) :
    0 < skeletonMeasure initial kernel
      (firstTransitionCylinder source nextState) := by
  rw [skeletonMeasure_firstTransitionCylinder]
  exact ENNReal.mul_pos_iff.mpr
    ⟨ENNReal.ofReal_pos.mpr (initial.positive source),
      ENNReal.ofReal_pos.mpr htransition⟩

/-- The corresponding event in the all-time clocked carrier; waiting times are
not restricted by this event. -/
def clockedFirstTransitionCylinder (source nextState : State) :
    Set (InfiniteClockedSample State) :=
  Prod.fst ⁻¹' firstTransitionCylinder source nextState

omit [Fintype State] [Nonempty State] in
theorem measurableSet_clockedFirstTransitionCylinder (source nextState : State) :
    MeasurableSet (clockedFirstTransitionCylinder source nextState) :=
  (measurableSet_firstTransitionCylinder source nextState).preimage measurable_fst

omit [Nonempty State] in
/-- The joint all-time skeleton/holding-time law gives the same exact cylinder
mass because the event imposes no holding-time restriction. -/
theorem infiniteClockedMeasure_firstTransitionCylinder
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (source nextState : State) :
    infiniteClockedMeasure frequency hfrequency initial kernel
        (clockedFirstTransitionCylinder source nextState) =
      ENNReal.ofReal (initial.probability source) *
        ENNReal.ofReal (kernel.transition source nextState) := by
  calc
    infiniteClockedMeasure frequency hfrequency initial kernel
        (clockedFirstTransitionCylinder source nextState) =
      Measure.map Prod.fst
        (infiniteClockedMeasure frequency hfrequency initial kernel)
          (firstTransitionCylinder source nextState) := by
        rw [Measure.map_apply measurable_fst
          (measurableSet_firstTransitionCylinder source nextState)]
        rfl
    _ = skeletonMeasure initial kernel
          (firstTransitionCylinder source nextState) := by
        rw [infiniteClockedMeasure_map_skeleton]
    _ = _ := skeletonMeasure_firstTransitionCylinder initial kernel source nextState

omit [Nonempty State] in
theorem infiniteClockedMeasure_firstTransitionCylinder_positive
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (source nextState : State)
    (htransition : 0 < kernel.transition source nextState) :
    0 < infiniteClockedMeasure frequency hfrequency initial kernel
      (clockedFirstTransitionCylinder source nextState) := by
  rw [infiniteClockedMeasure_firstTransitionCylinder]
  exact ENNReal.mul_pos_iff.mpr
    ⟨ENNReal.ofReal_pos.mpr (initial.positive source),
      ENNReal.ofReal_pos.mpr htransition⟩

/-! ## Binding the nominated oscillator learning edge -/

universe u v w

variable {ObservableMode : Type u} [Fintype ObservableMode]
variable {V : Type v} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable {Address : Type w}
variable {ThermalState : Type*} [Fintype ThermalState] [Nonempty ThermalState]
variable {system : Parameters ObservableMode} {level : ℕ}

abbrev Realization
    {ObservableMode : Type u} [Fintype ObservableMode]
    {V : Type v} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    {Address : Type w}
    {ThermalState : Type*} [Fintype ThermalState] [Nonempty ThermalState]
    (system : Parameters ObservableMode) (level : ℕ) :=
  OscillatorLearningRealization
    (V := V) (Address := Address) (ThermalState := ThermalState) system level

/-- The first-transition cylinder for the exact source/next edge nominated by
the realization witness. -/
def sourceLearningCylinder
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    Set (ℕ → system.State level) :=
  firstTransitionCylinder realization.source realization.next

/-- The same source/next event inside the all-time state/clock product law. -/
def sourceClockedLearningCylinder
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    Set (ActualInfiniteClockedSample system level) :=
  clockedFirstTransitionCylinder realization.source realization.next

theorem measurableSet_sourceLearningCylinder
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    MeasurableSet (sourceLearningCylinder realization) :=
  measurableSet_firstTransitionCylinder realization.source realization.next

theorem measurableSet_sourceClockedLearningCylinder
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    MeasurableSet (sourceClockedLearningCylinder realization) :=
  measurableSet_clockedFirstTransitionCylinder realization.source realization.next

/-- Exact mass of the nominated edge in the actual Gibbs-initialized infinite
oscillator skeleton. -/
theorem sourceLearningCylinder_probability
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    skeletonMeasure (system.initial level) (system.kernel level)
        (sourceLearningCylinder realization) =
      ENNReal.ofReal ((system.initial level).probability realization.source) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next) :=
  skeletonMeasure_firstTransitionCylinder
    (system.initial level) (system.kernel level) realization.source realization.next

/-- The same exact probability with the finite Gibbs source mass exposed. -/
theorem sourceLearningCylinder_probability_gibbs
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    skeletonMeasure (system.initial level) (system.kernel level)
        (sourceLearningCylinder realization) =
      ENNReal.ofReal
          (Real.exp (-system.beta * system.energy level realization.source) /
            gibbsPartition system.beta (system.energy level)) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next) := by
  simpa [Parameters.initial, gibbsEquilibrium] using
    sourceLearningCylinder_probability realization

/-- Strict Gibbs initial mass and the exact positive canonical transition put
the nominated learning edge on positive support in the infinite skeleton. -/
theorem sourceLearningCylinder_probability_positive
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    0 < skeletonMeasure (system.initial level) (system.kernel level)
      (sourceLearningCylinder realization) :=
  skeletonMeasure_firstTransitionCylinder_positive
    (system.initial level) (system.kernel level) realization.source realization.next
    (realization.event_kernelTransition_positive realization.source_isLearningEvent)

/-- Exact mass of the same event under the joint all-time skeleton and
independent holding-time law. -/
theorem sourceClockedLearningCylinder_probability
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    actualInfiniteClockedMeasure system level
        (sourceClockedLearningCylinder realization) =
      ENNReal.ofReal ((system.initial level).probability realization.source) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next) := by
  simpa [sourceClockedLearningCylinder, actualInfiniteClockedMeasure] using
    infiniteClockedMeasure_firstTransitionCylinder
      (system.clockFrequencyNN level : ℝ)
      (actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)
      realization.source realization.next

/-- The joint all-time probability with the actual finite Gibbs source mass
exposed rather than hidden behind `system.initial`. -/
theorem sourceClockedLearningCylinder_probability_gibbs
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    actualInfiniteClockedMeasure system level
        (sourceClockedLearningCylinder realization) =
      ENNReal.ofReal
          (Real.exp (-system.beta * system.energy level realization.source) /
            gibbsPartition system.beta (system.energy level)) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next) := by
  simpa [Parameters.initial, gibbsEquilibrium] using
    sourceClockedLearningCylinder_probability realization

/-- The nominated learning edge also has strictly positive probability in the
joint all-time law. -/
theorem sourceClockedLearningCylinder_probability_positive
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    0 < actualInfiniteClockedMeasure system level
      (sourceClockedLearningCylinder realization) := by
  rw [sourceClockedLearningCylinder_probability]
  exact ENNReal.mul_pos_iff.mpr
    ⟨ENNReal.ofReal_pos.mpr ((system.initial level).positive realization.source),
      ENNReal.ofReal_pos.mpr
        (realization.event_kernelTransition_positive realization.source_isLearningEvent)⟩

/-- Reciprocal thermal rate support also gives positive canonical-kernel
support to the physical reverse edge.  It does not make that edge learning. -/
theorem sourceReverseKernelTransition_positive
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    0 < (system.kernel level).transition realization.next realization.source := by
  simpa [Parameters.kernel] using
    (system.clock level).transition_positive_of_rate_positive
      (system.rates level)
      (realization.reverse_actualRate_positive realization.source_isLearningEvent)

/-- The physical reverse edge has positive probability in the same infinite
skeleton, independently of whether the learning selector admits it. -/
theorem sourceReverseCylinder_probability_positive
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    0 < skeletonMeasure (system.initial level) (system.kernel level)
      (firstTransitionCylinder realization.next realization.source) :=
  skeletonMeasure_firstTransitionCylinder_positive
    (system.initial level) (system.kernel level) realization.next realization.source
    (sourceReverseKernelTransition_positive realization)

/-- The physical reverse edge likewise has positive probability in the joint
all-time skeleton/clock law. -/
theorem sourceClockedReverseCylinder_probability_positive
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    0 < actualInfiniteClockedMeasure system level
      (clockedFirstTransitionCylinder realization.next realization.source) := by
  simpa [actualInfiniteClockedMeasure] using
    infiniteClockedMeasure_firstTransitionCylinder_positive
      (system.clockFrequencyNN level : ℝ)
      (actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)
      realization.next realization.source
      (sourceReverseKernelTransition_positive realization)

/-- The primitive carrier selected by the realization, now named at the same
process-learning seam. -/
abbrev sourcePrimitiveSystem
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :=
  primitiveSystem system level realization.primitiveCompatible

@[simp]
theorem sourcePrimitiveSystem_coupling_coe
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (configuration : system.State level) (i j : Fin system.sites) :
    (((sourcePrimitiveSystem realization).coupling configuration i j : ℝ)) =
      system.coupling i j :=
  primitiveSystem_coupling_coe system level realization.primitiveCompatible
    configuration i j

@[simp]
theorem sourcePrimitiveSystem_unitAmplitude
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (configuration : system.State level) (i : Fin system.sites) :
    ((sourcePrimitiveSystem realization).oscillator configuration i).amp = 1 :=
  primitiveSystem_unitAmplitude system level realization.primitiveCompatible
    configuration i

@[simp]
theorem sourcePrimitiveSystem_phase
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level)
    (configuration : system.State level) (i : Fin system.sites) :
    ((sourcePrimitiveSystem realization).oscillator configuration i).phase =
      cyclicPhaseValue (dyadicResolution level) (configuration i) :=
  rfl

/-- Derived process-level consequences of the nominated edge.  The source
witness stores none of these probability or learning conclusions. -/
structure ProcessLearningGuarantees
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) : Prop where
  skeletonProbability :
    skeletonMeasure (system.initial level) (system.kernel level)
        (sourceLearningCylinder realization) =
      ENNReal.ofReal ((system.initial level).probability realization.source) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next)
  skeletonPositive :
    0 < skeletonMeasure (system.initial level) (system.kernel level)
      (sourceLearningCylinder realization)
  gibbsSkeletonProbability :
    skeletonMeasure (system.initial level) (system.kernel level)
        (sourceLearningCylinder realization) =
      ENNReal.ofReal
          (Real.exp (-system.beta * system.energy level realization.source) /
            gibbsPartition system.beta (system.energy level)) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next)
  allTimeProbability :
    actualInfiniteClockedMeasure system level
        (sourceClockedLearningCylinder realization) =
      ENNReal.ofReal ((system.initial level).probability realization.source) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next)
  allTimePositive :
    0 < actualInfiniteClockedMeasure system level
      (sourceClockedLearningCylinder realization)
  reverseKernelPositive :
    0 < (system.kernel level).transition realization.next realization.source
  reverseSkeletonPositive :
    0 < skeletonMeasure (system.initial level) (system.kernel level)
      (firstTransitionCylinder realization.next realization.source)
  reverseAllTimePositive :
    0 < actualInfiniteClockedMeasure system level
      (clockedFirstTransitionCylinder realization.next realization.source)
  gibbsAllTimeProbability :
    actualInfiniteClockedMeasure system level
        (sourceClockedLearningCylinder realization) =
      ENNReal.ofReal
          (Real.exp (-system.beta * system.energy level realization.source) /
            gibbsPartition system.beta (system.energy level)) *
        ENNReal.ofReal
          ((system.kernel level).transition realization.source realization.next)
  nonexplosive :
    actualInfiniteClockedMeasure system level
      {sample | InfiniteClockedMarkovProcess.Nonexplosive sample.2} = 1
  learning : OscillatorLearningRealization.EventGuarantees realization
    realization.source realization.next
  reverseSelection :
    system.energy level realization.next < system.energy level realization.source →
      0 < (system.rates level).rate realization.next realization.source ∧
        ¬ realization.learningEvent realization.next realization.source
  primitiveCoupling : ∀ configuration i j,
    (((sourcePrimitiveSystem realization).coupling configuration i j : ℝ)) =
      system.coupling i j
  primitiveUnitAmplitude : ∀ configuration i,
    ((sourcePrimitiveSystem realization).oscillator configuration i).amp = 1
  primitivePhase : ∀ configuration i,
    ((sourcePrimitiveSystem realization).oscillator configuration i).phase =
      cyclicPhaseValue (dyadicResolution level) (configuration i)

/-- The process-learning package is derived from the strict Gibbs law,
Ionescu--Tulcea factorization, and the existing realization witness. -/
theorem processLearningGuarantees
    (realization : Realization
      (V := V) (Address := Address) (ThermalState := ThermalState) system level) :
    ProcessLearningGuarantees realization where
  skeletonProbability := sourceLearningCylinder_probability realization
  skeletonPositive := sourceLearningCylinder_probability_positive realization
  gibbsSkeletonProbability := sourceLearningCylinder_probability_gibbs realization
  allTimeProbability := sourceClockedLearningCylinder_probability realization
  allTimePositive := sourceClockedLearningCylinder_probability_positive realization
  reverseKernelPositive := sourceReverseKernelTransition_positive realization
  reverseSkeletonPositive := sourceReverseCylinder_probability_positive realization
  reverseAllTimePositive := sourceClockedReverseCylinder_probability_positive realization
  gibbsAllTimeProbability := sourceClockedLearningCylinder_probability_gibbs realization
  nonexplosive := actualInfiniteClockedMeasure_nonexplosive system level
  learning := realization.eventGuarantees realization.source_isLearningEvent
  reverseSelection henergy :=
    realization.reverse_not_learningEvent_of_strict_energyDecrease
      realization.source_isLearningEvent henergy
  primitiveCoupling := sourcePrimitiveSystem_coupling_coe realization
  primitiveUnitAmplitude := sourcePrimitiveSystem_unitAmplitude realization
  primitivePhase := sourcePrimitiveSystem_phase realization

def node_oscillatorProcessLearningBinding : NodeMeta :=
  { decl := ``processLearningGuarantees
    rung := 0
    kind := .proven
    root := .unrooted
    title := "OSCILLATOR PROCESS LEARNING BINDING: the exact nominated learning edge has positive Gibbs-initialized probability in the infinite Ionescu--Tulcea skeleton and joint clocked law, while retaining exact contraction, protected readouts, capital legality, reciprocal-support selection, nonexplosion, and primitive-carrier identity"
    paper := "Conditional on the supplied learning-event decoder/selection witness; no claim that arbitrary thermal trajectories learn or have monotone coherence capital" }

def oscillatorProcessLearningBindingScope : String :=
  "one exact nominated source-to-next edge; exact first-cylinder probability equals strict finite Gibbs source mass times canonical transition mass; positive support in infinite state skeleton and joint independent-clock law; positive physical reverse-path support; almost-sure nonexplosion; same-edge addressed-error contraction, task-fit increase, protected readouts, capital legality, and reciprocal thermal support with strict-descent reverse exclusion; exact primitive nonnegative coupling, phase, and unit-amplitude binding; supplied learningEvent and semantic decoder remain assumptions; no arbitrary-trajectory capital monotonicity, runtime binding, quantitative event-frequency lower bound, state independent increments, restart, cadlag, or process convergence"

end

end OscillatorProcessLearningBinding

end Foundation.Rung0

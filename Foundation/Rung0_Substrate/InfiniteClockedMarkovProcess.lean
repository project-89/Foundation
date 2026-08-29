/-
Rung 0 — an honest all-time uniformized Markov carrier.

The finite clocked-word modules stop at one time horizon.  Here a finite
normalized transition matrix is first turned into a Mathlib Markov kernel and
then fed to Ionescu--Tulcea's `Kernel.trajMeasure`.  Independently, the holding
times are sampled from an infinite product of exponential laws.  Their product
is therefore one probability measure on an infinite state skeleton and one
infinite clock sequence.

This file proves the exact skeleton prefix/next-state factorization, the clock
marginals and independence, and almost-sure nonexplosion.  Holding times are
totalized by `max wait 0` away from their almost-sure positive support.  No
state-process independent-increment statement is made: a Markov state process
normally does not have independent increments.  Nor do the results below claim
a stopping-time restart theorem, a physical-time Dynkin formula, a cadlag law,
or process convergence.
-/
import Foundation.Rung0_Substrate.OscillatorContinuumRestingPoint
import Mathlib.MeasureTheory.MeasurableSpace.MeasurablyGenerated
import Mathlib.Probability.BorelCantelli
import Mathlib.Probability.Distributions.Exponential
import Mathlib.Probability.Independence.InfinitePi
import Mathlib.Probability.Kernel.IonescuTulcea.Traj

namespace Foundation.Rung0

open Foundation.Meta Filter MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Topology

namespace InfiniteClockedMarkovProcess

open FiniteMarkovThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseKuramotoGibbsLimitBinding

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## The infinite Markov skeleton -/

/-- One normalized transition row, as a genuine probability mass function. -/
noncomputable def transitionPMF
    (kernel : ReversibleSparseMarkovKernel State) (state : State) : PMF State :=
  PMF.ofFintype
    (fun nextState ↦ ENNReal.ofReal (kernel.transition state nextState)) (by
      rw [← ENNReal.ofReal_sum_of_nonneg
        (fun nextState _ ↦ kernel.nonnegative state nextState), kernel.row_total]
      norm_num)

omit [Nonempty State] [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem transitionPMF_apply
    (kernel : ReversibleSparseMarkovKernel State) (state nextState : State) :
    transitionPMF kernel state nextState =
      ENNReal.ofReal (kernel.transition state nextState) := by
  rfl

/-- The finite transition matrix, promoted to a Mathlib Markov kernel. -/
noncomputable def transitionMeasureKernel
    (kernel : ReversibleSparseMarkovKernel State) : Kernel State State :=
  Kernel.ofFunOfCountable (fun state ↦ (transitionPMF kernel state).toMeasure)

instance transitionMeasureKernel_isMarkov
    (kernel : ReversibleSparseMarkovKernel State) :
    IsMarkovKernel (transitionMeasureKernel kernel) := by
  constructor
  intro state
  change IsProbabilityMeasure ((transitionPMF kernel state).toMeasure)
  infer_instance

omit [Nonempty State] in
@[simp]
theorem transitionMeasureKernel_apply
    (kernel : ReversibleSparseMarkovKernel State) (state : State) :
    transitionMeasureKernel kernel state = (transitionPMF kernel state).toMeasure := by
  rfl

/-- At step `n`, only the last state of the observed prefix selects the next
transition row. -/
noncomputable def prefixTransitionKernel
    (kernel : ReversibleSparseMarkovKernel State) (n : ℕ) :
    Kernel ((i : Finset.Iic n) → State) State :=
  (transitionMeasureKernel kernel).comap
    (fun history ↦ history ⟨n, Finset.mem_Iic.mpr le_rfl⟩) (by fun_prop)

instance prefixTransitionKernel_isMarkov
    (kernel : ReversibleSparseMarkovKernel State) (n : ℕ) :
    IsMarkovKernel (prefixTransitionKernel kernel n) := by
  unfold prefixTransitionKernel
  infer_instance

omit [Nonempty State] in
@[simp]
theorem prefixTransitionKernel_apply
    (kernel : ReversibleSparseMarkovKernel State) (n : ℕ)
    (history : (i : Finset.Iic n) → State) :
    prefixTransitionKernel kernel n history =
      (transitionPMF kernel
        (history ⟨n, Finset.mem_Iic.mpr le_rfl⟩)).toMeasure := by
  rfl

/-- Ionescu--Tulcea law of the infinite homogeneous Markov skeleton. -/
noncomputable def skeletonMeasure
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) : Measure (ℕ → State) :=
  Kernel.trajMeasure
    (strictDistributionProbabilityMeasure initial : Measure State)
    (fun n ↦ prefixTransitionKernel kernel n)

instance skeletonMeasure_isProbabilityMeasure
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    IsProbabilityMeasure (skeletonMeasure initial kernel) := by
  unfold skeletonMeasure
  infer_instance

omit [Nonempty State] in
/-- Exact finite-prefix/next-state factorization of the infinite skeleton law.
This is the non-vacuous one-step Markov statement supplied by the trajectory
construction; it does not assume a restart conclusion as record data. -/
theorem skeleton_prefix_next_factorization
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (n : ℕ) :
    (skeletonMeasure initial kernel).map (Preorder.frestrictLe n) ⊗ₘ
        prefixTransitionKernel kernel n =
      (skeletonMeasure initial kernel).map
        (fun path ↦ (Preorder.frestrictLe n path, path (n + 1))) := by
  simpa [skeletonMeasure] using
    (Kernel.map_frestrictLe_trajMeasure_compProd_eq_map_trajMeasure
      (X := fun _ ↦ State)
      (μ₀ := (strictDistributionProbabilityMeasure initial : Measure State))
      (κ := fun n ↦ prefixTransitionKernel kernel n) (a := n))

/-! ## Independent exponential holding times -/

set_option linter.unusedVariables false in
/-- Infinite iid exponential holding-time law at a strictly positive rate. -/
noncomputable def waitSequenceMeasure (frequency : ℝ) (hfrequency : 0 < frequency) :
    Measure (ℕ → ℝ) := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  exact Measure.infinitePi (fun _ : ℕ ↦ expMeasure frequency)

instance waitSequenceMeasure_isProbabilityMeasure
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    IsProbabilityMeasure (waitSequenceMeasure frequency hfrequency) := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  unfold waitSequenceMeasure
  infer_instance

/-- A state skeleton paired with its independent holding-time sequence. -/
abbrev InfiniteClockedSample (State : Type*) := (ℕ → State) × (ℕ → ℝ)

/-- The all-time clocked Markov law. -/
noncomputable def infiniteClockedMeasure
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure (InfiniteClockedSample State) :=
  (skeletonMeasure initial kernel).prod (waitSequenceMeasure frequency hfrequency)

instance infiniteClockedMeasure_isProbabilityMeasure
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    IsProbabilityMeasure
      (infiniteClockedMeasure frequency hfrequency initial kernel) := by
  unfold infiniteClockedMeasure
  infer_instance

omit [Nonempty State] in
theorem infiniteClockedMeasure_map_skeleton
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map Prod.fst
        (infiniteClockedMeasure frequency hfrequency initial kernel) =
      skeletonMeasure initial kernel := by
  simp [infiniteClockedMeasure]

omit [Nonempty State] in
theorem infiniteClockedMeasure_map_waits
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map Prod.snd
        (infiniteClockedMeasure frequency hfrequency initial kernel) =
      waitSequenceMeasure frequency hfrequency := by
  simp [infiniteClockedMeasure]

omit [Nonempty State] in
/-- The skeleton and complete waiting-time sequence are independent. -/
theorem skeleton_waits_independent
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    IndepFun Prod.fst Prod.snd
      (infiniteClockedMeasure frequency hfrequency initial kernel) := by
  simpa [infiniteClockedMeasure] using
    (indepFun_prod (X := id) (Y := id)
      (μ := skeletonMeasure initial kernel)
      (ν := waitSequenceMeasure frequency hfrequency)
      measurable_id measurable_id)

omit [Nonempty State] in
/-- Every holding-time coordinate has exactly the requested exponential law. -/
theorem infiniteClockedMeasure_map_waitCoordinate
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (n : ℕ) :
    Measure.map (fun sample : InfiniteClockedSample State ↦ sample.2 n)
        (infiniteClockedMeasure frequency hfrequency initial kernel) =
      expMeasure frequency := by
  rw [show (fun sample : InfiniteClockedSample State ↦ sample.2 n) =
      (fun waits : ℕ → ℝ ↦ waits n) ∘ Prod.snd by rfl,
    ← Measure.map_map (by fun_prop) (by fun_prop),
    infiniteClockedMeasure_map_waits]
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  unfold waitSequenceMeasure
  exact Measure.infinitePi_map_eval (fun _ : ℕ ↦ expMeasure frequency) n

/-- The coordinate projections are mutually independent under the complete
waiting-time law.  Together with the coordinate marginal theorem this is the
precise iid exponential statement. -/
theorem waitCoordinates_iIndep
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    iIndepFun (fun n (waits : ℕ → ℝ) ↦ waits n)
      (waitSequenceMeasure frequency hfrequency) := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  unfold waitSequenceMeasure
  simpa using
    (iIndepFun_infinitePi
      (P := fun _ : ℕ ↦ expMeasure frequency)
      (X := fun _ : ℕ ↦ id) (fun _ ↦ measurable_id))

theorem waitSequenceMeasure_map_coordinate
    (frequency : ℝ) (hfrequency : 0 < frequency) (n : ℕ) :
    Measure.map (fun waits : ℕ → ℝ ↦ waits n)
        (waitSequenceMeasure frequency hfrequency) = expMeasure frequency := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  unfold waitSequenceMeasure
  exact Measure.infinitePi_map_eval (fun _ : ℕ ↦ expMeasure frequency) n

theorem expMeasure_apply_Iic_zero
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    expMeasure frequency (Set.Iic (0 : ℝ)) = 0 := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  rw [← ofReal_cdf, cdf_expMeasure_eq hfrequency]
  norm_num

/-- Every raw exponential holding-time coordinate is strictly positive almost
surely. -/
theorem waitCoordinates_positive_ae
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    ∀ᵐ waits ∂(waitSequenceMeasure frequency hfrequency),
      ∀ n, 0 < waits n := by
  apply ae_all_iff.mpr
  intro n
  rw [ae_iff]
  have hset : {waits : ℕ → ℝ | ¬ 0 < waits n} =
      (fun waits : ℕ → ℝ ↦ waits n) ⁻¹' Set.Iic (0 : ℝ) := by
    ext waits
    simp
  rw [hset, ← Measure.map_apply (measurable_pi_apply n) measurableSet_Iic,
    waitSequenceMeasure_map_coordinate frequency hfrequency n,
    expMeasure_apply_Iic_zero frequency hfrequency]

/-! ## Almost-sure nonexplosion -/

/-- Null-set totalization of a raw holding-time coordinate.  Exponential
coordinates are strictly positive almost surely, while `max wait 0` makes the
arrival sequence monotone for every raw sample in the carrier. -/
def holdingTime (waits : ℕ → ℝ) (n : ℕ) : ℝ := max (waits n) 0

/-- The null-set totalization is literally the raw exponential coordinate on
its almost-sure positive support. -/
theorem holdingTime_eq_wait_ae
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    ∀ᵐ waits ∂(waitSequenceMeasure frequency hfrequency),
      ∀ n, holdingTime waits n = waits n := by
  exact (waitCoordinates_positive_ae frequency hfrequency).mono fun waits hwaits n ↦ by
    simp [holdingTime, max_eq_left (hwaits n).le]

/-- Time of the `n`th skeleton transition, with transition zero at time zero. -/
def arrivalTime (waits : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.range n, holdingTime waits k

theorem arrivalTime_eq_rawSum_ae
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    ∀ᵐ waits ∂(waitSequenceMeasure frequency hfrequency),
      ∀ n, arrivalTime waits n = ∑ k ∈ Finset.range n, waits k := by
  exact (holdingTime_eq_wait_ae frequency hfrequency).mono fun waits hwaits n ↦ by
    unfold arrivalTime
    apply Finset.sum_congr rfl
    intro k _hk
    exact hwaits k

/-- A clock sample is nonexplosive when its transition times escape every
finite physical horizon. -/
def Nonexplosive (waits : ℕ → ℝ) : Prop :=
  Tendsto (arrivalTime waits) atTop atTop

/-- A fixed positive-size holding-time event used to prove nonexplosion by the
second Borel--Cantelli lemma. -/
def longWaitEvent (n : ℕ) : Set (ℕ → ℝ) := {waits | 1 < waits n}

theorem measurableSet_longWaitEvent (n : ℕ) : MeasurableSet (longWaitEvent n) := by
  exact measurableSet_Ioi.preimage (measurable_pi_apply n)

/-- Exact positive mass of a holding time larger than one. -/
theorem waitSequenceMeasure_longWaitEvent
    (frequency : ℝ) (hfrequency : 0 < frequency) (n : ℕ) :
    waitSequenceMeasure frequency hfrequency (longWaitEvent n) =
      ENNReal.ofReal (Real.exp (-frequency)) := by
  letI : IsProbabilityMeasure (expMeasure frequency) :=
    isProbabilityMeasure_expMeasure hfrequency
  have hcdf : expMeasure frequency (Set.Iic (1 : ℝ)) =
      ENNReal.ofReal (1 - Real.exp (-frequency)) := by
    rw [← ofReal_cdf, cdf_expMeasure_eq hfrequency]
    norm_num
  calc
    waitSequenceMeasure frequency hfrequency (longWaitEvent n) =
        expMeasure frequency (Set.Ioi (1 : ℝ)) := by
      rw [← waitSequenceMeasure_map_coordinate frequency hfrequency n,
        Measure.map_apply (by fun_prop) measurableSet_Ioi]
      rfl
    _ = 1 - expMeasure frequency (Set.Iic (1 : ℝ)) := by
      rw [← Set.compl_Iic,
        measure_compl measurableSet_Iic (measure_ne_top _ _), measure_univ]
    _ = 1 - ENNReal.ofReal (1 - Real.exp (-frequency)) := by rw [hcdf]
    _ = ENNReal.ofReal (Real.exp (-frequency)) := by
      have hexp_le_one : Real.exp (-frequency) ≤ 1 :=
        Real.exp_le_one_iff.mpr (neg_nonpos.mpr hfrequency.le)
      rw [← ENNReal.ofReal_one,
        ← ENNReal.ofReal_sub 1 (sub_nonneg.mpr hexp_le_one)]
      congr 1
      ring

/-- The long-wait events inherit independence from the iid coordinate
projections. -/
theorem longWaitEvents_iIndep
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    iIndepSet longWaitEvent (waitSequenceMeasure frequency hfrequency) := by
  apply (iIndepSet_iff_meas_biInter measurableSet_longWaitEvent).mpr
  intro indices
  apply (waitCoordinates_iIndep frequency hfrequency).meas_biInter
  intro n _hn
  change MeasurableSet[(borel ℝ).comap (fun waits : ℕ → ℝ ↦ waits n)]
    ((fun waits : ℕ → ℝ ↦ waits n) ⁻¹' Set.Ioi (1 : ℝ))
  exact MeasurableSpace.measurableSet_comap.mpr
    ⟨Set.Ioi (1 : ℝ), measurableSet_Ioi, rfl⟩

theorem tsum_longWaitEvent_measure_eq_top
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    (∑' n, waitSequenceMeasure frequency hfrequency (longWaitEvent n)) = ∞ := by
  simp_rw [waitSequenceMeasure_longWaitEvent frequency hfrequency]
  exact ENNReal.tsum_const_eq_top_of_ne_zero (by positivity)

/-- Infinitely many holding times exceed one, with probability one. -/
theorem longWait_limsup_measure_eq_one
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    waitSequenceMeasure frequency hfrequency (atTop.limsup longWaitEvent) = 1 :=
  measure_limsup_eq_one measurableSet_longWaitEvent
    (longWaitEvents_iIndep frequency hfrequency)
    (tsum_longWaitEvent_measure_eq_top frequency hfrequency)

/-- Infinitely many holding times larger than one force the totalized arrival
times to escape to infinity. -/
theorem limsup_longWaitEvent_subset_nonexplosive :
    atTop.limsup longWaitEvent ⊆ {waits | Nonexplosive waits} := by
  intro waits hwaits
  rw [Set.limsup_eq_tendsto_sum_indicator_atTop
    (R := ℝ) zero_lt_one longWaitEvent] at hwaits
  apply tendsto_atTop_mono (g := arrivalTime waits) _ hwaits
  intro n
  unfold arrivalTime
  apply Finset.sum_le_sum
  intro k _hk
  by_cases hlong : 1 < waits k
  · simp [longWaitEvent, hlong, holdingTime,
      max_eq_left (le_trans zero_le_one hlong.le)]
    exact hlong.le
  · simp [longWaitEvent, hlong, holdingTime]

/-- The iid exponential clock is nonexplosive almost surely. -/
theorem waitSequenceMeasure_nonexplosive
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    waitSequenceMeasure frequency hfrequency {waits | Nonexplosive waits} = 1 := by
  apply le_antisymm
  · calc
      waitSequenceMeasure frequency hfrequency {waits | Nonexplosive waits} ≤
          waitSequenceMeasure frequency hfrequency Set.univ :=
        measure_mono (Set.subset_univ _)
      _ = 1 := measure_univ
  · rw [← longWait_limsup_measure_eq_one frequency hfrequency]
    exact measure_mono limsup_longWaitEvent_subset_nonexplosive

theorem waitSequence_nonexplosive_ae
    (frequency : ℝ) (hfrequency : 0 < frequency) :
    ∀ᵐ waits ∂(waitSequenceMeasure frequency hfrequency), Nonexplosive waits := by
  have hevent : MeasurableSet (atTop.limsup longWaitEvent) :=
    MeasurableSet.measurableSet_limsup measurableSet_longWaitEvent
  have hlimsup : ∀ᵐ waits ∂(waitSequenceMeasure frequency hfrequency),
      waits ∈ atTop.limsup longWaitEvent :=
    (mem_ae_iff_prob_eq_one hevent).mpr
      (longWait_limsup_measure_eq_one frequency hfrequency)
  exact hlimsup.mono fun _waits hwaits ↦
    limsup_longWaitEvent_subset_nonexplosive hwaits

omit [Nonempty State] in
/-- Nonexplosion lifted to the joint skeleton/clock law. -/
theorem infiniteClockedMeasure_nonexplosive
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    infiniteClockedMeasure frequency hfrequency initial kernel
        {sample | Nonexplosive sample.2} = 1 := by
  let event : Set (ℕ → ℝ) := atTop.limsup longWaitEvent
  have hevent : MeasurableSet event :=
    MeasurableSet.measurableSet_limsup measurableSet_longWaitEvent
  have hpreimage :
      infiniteClockedMeasure frequency hfrequency initial kernel
          (Prod.snd ⁻¹' event) = 1 := by
    rw [← Measure.map_apply measurable_snd hevent,
      infiniteClockedMeasure_map_waits]
    exact longWait_limsup_measure_eq_one frequency hfrequency
  apply le_antisymm
  · calc
      infiniteClockedMeasure frequency hfrequency initial kernel
          {sample | Nonexplosive sample.2} ≤
          infiniteClockedMeasure frequency hfrequency initial kernel Set.univ :=
        measure_mono (Set.subset_univ _)
      _ = 1 := measure_univ
  · rw [← hpreimage]
    apply measure_mono
    intro sample hsample
    exact limsup_longWaitEvent_subset_nonexplosive hsample

omit [Nonempty State] in
theorem infiniteClocked_nonexplosive_ae
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    ∀ᵐ sample ∂(infiniteClockedMeasure frequency hfrequency initial kernel),
      Nonexplosive sample.2 := by
  let event : Set (ℕ → ℝ) := atTop.limsup longWaitEvent
  have hevent : MeasurableSet event :=
    MeasurableSet.measurableSet_limsup measurableSet_longWaitEvent
  have hpreimage :
      infiniteClockedMeasure frequency hfrequency initial kernel
          (Prod.snd ⁻¹' event) = 1 := by
    rw [← Measure.map_apply measurable_snd hevent,
      infiniteClockedMeasure_map_waits]
    exact longWait_limsup_measure_eq_one frequency hfrequency
  have hlimsup : ∀ᵐ sample
      ∂(infiniteClockedMeasure frequency hfrequency initial kernel),
      sample.2 ∈ event :=
    (mem_ae_iff_prob_eq_one (hevent.preimage measurable_snd)).mpr hpreimage
  exact hlimsup.mono fun _sample hsample ↦
    limsup_longWaitEvent_subset_nonexplosive hsample

/-! ## Totalized physical-time evaluation -/

theorem measurable_holdingTime (n : ℕ) :
    Measurable (fun waits : ℕ → ℝ ↦ holdingTime waits n) := by
  exact (measurable_pi_apply n).max measurable_const

theorem measurable_arrivalTime (n : ℕ) :
    Measurable (fun waits : ℕ → ℝ ↦ arrivalTime waits n) := by
  unfold arrivalTime
  exact Finset.measurable_fun_sum (Finset.range n)
    (fun k _hk ↦ measurable_holdingTime k)

/-- The `(n+1)`st arrival lies strictly after the queried time. -/
def crosses (waits : ℕ → ℝ) (time : ℝ) (n : ℕ) : Prop :=
  time < arrivalTime waits (n + 1)

theorem measurableSet_crosses (time : ℝ) (n : ℕ) :
    MeasurableSet {waits : ℕ → ℝ | crosses waits time n} := by
  exact measurableSet_lt measurable_const (measurable_arrivalTime (n + 1))

/-- Fallback proposition used only for explosive raw samples. -/
def noCrossing (waits : ℕ → ℝ) (time : ℝ) : Prop :=
  ¬ ∃ n, crosses waits time n

theorem measurableSet_noCrossing (time : ℝ) :
    MeasurableSet {waits : ℕ → ℝ | noCrossing waits time} := by
  have hunion : MeasurableSet
      (⋃ n, {waits : ℕ → ℝ | crosses waits time n}) :=
    MeasurableSet.iUnion (measurableSet_crosses time)
  have heq : {waits : ℕ → ℝ | noCrossing waits time} =
      (⋃ n, {waits : ℕ → ℝ | crosses waits time n})ᶜ := by
    ext waits
    simp [noCrossing]
  rw [heq]
  exact hunion.compl

/-- A total search predicate: genuine first crossing when one exists, and the
value zero exactly when the raw sample never crosses. -/
def crossingSearchPredicate (waits : ℕ → ℝ) (time : ℝ) (n : ℕ) : Prop :=
  crosses waits time n ∨ (n = 0 ∧ noCrossing waits time)

theorem crossingSearch_exists (waits : ℕ → ℝ) (time : ℝ) :
    ∃ n, crossingSearchPredicate waits time n := by
  classical
  by_cases hcross : ∃ n, crosses waits time n
  · obtain ⟨n, hn⟩ := hcross
    exact ⟨n, Or.inl hn⟩
  · exact ⟨0, Or.inr ⟨rfl, hcross⟩⟩

/-- Number of transitions elapsed by `time`.  On nonexplosive samples this is
the first arrival strictly after `time`; explosive raw samples totalize to
zero. -/
noncomputable def elapsedCount (waits : ℕ → ℝ) (time : ℝ) : ℕ := by
  classical
  exact Nat.find (crossingSearch_exists waits time)

theorem measurable_elapsedCount (time : ℝ) :
    Measurable (fun waits : ℕ → ℝ ↦ elapsedCount waits time) := by
  classical
  unfold elapsedCount
  apply measurable_find (fun waits ↦ crossingSearch_exists waits time)
  intro n
  by_cases hn : n = 0
  · subst n
    have heq : {waits : ℕ → ℝ | crossingSearchPredicate waits time 0} =
        {waits | crosses waits time 0} ∪ {waits | noCrossing waits time} := by
      ext waits
      simp [crossingSearchPredicate]
    rw [heq]
    exact (measurableSet_crosses time 0).union (measurableSet_noCrossing time)
  · have heq : {waits : ℕ → ℝ | crossingSearchPredicate waits time n} =
        {waits | crosses waits time n} := by
      ext waits
      simp [crossingSearchPredicate, hn]
    rw [heq]
    exact measurableSet_crosses time n

/-- Nonexplosion supplies a crossing above every finite time. -/
theorem exists_crossing_of_nonexplosive
    {waits : ℕ → ℝ} (hwaits : Nonexplosive waits) (time : ℝ) :
    ∃ n, crosses waits time n := by
  obtain ⟨N, hN⟩ := tendsto_atTop_atTop.mp hwaits (time + 1)
  refine ⟨N, ?_⟩
  exact lt_of_lt_of_le (lt_add_one time) (hN (N + 1) (Nat.le_succ N))

theorem elapsedCount_crosses_of_nonexplosive
    {waits : ℕ → ℝ} (hwaits : Nonexplosive waits) (time : ℝ) :
    crosses waits time (elapsedCount waits time) := by
  classical
  have hspec := Nat.find_spec (crossingSearch_exists waits time)
  rcases hspec with hcross | ⟨_count_zero, hnone⟩
  · exact hcross
  · exact (hnone (exists_crossing_of_nonexplosive hwaits time)).elim

/-- The all-time state evaluation selected by the measurable elapsed count. -/
def stateAt (sample : InfiniteClockedSample State) (time : ℝ) : State :=
  sample.1 (elapsedCount sample.2 time)

omit [Fintype State] [Nonempty State] [MeasurableSingletonClass State] in
theorem measurable_stateAt (time : ℝ) :
    Measurable (fun sample : InfiniteClockedSample State ↦ stateAt sample time) := by
  intro target htarget
  have hcount : Measurable
      (fun sample : InfiniteClockedSample State ↦ elapsedCount sample.2 time) :=
    (measurable_elapsedCount time).comp measurable_snd
  have hpreimage :
      (fun sample : InfiniteClockedSample State ↦ stateAt sample time) ⁻¹' target =
        ⋃ n : ℕ,
          {sample | elapsedCount sample.2 time = n} ∩
            {sample | sample.1 n ∈ target} := by
    ext sample
    simp [stateAt]
  rw [hpreimage]
  apply MeasurableSet.iUnion
  intro n
  exact ((MeasurableSet.singleton n).preimage hcount).inter
    (htarget.preimage ((measurable_pi_apply n).comp measurable_fst))

/-! ## Exact dyadic oscillator specialization -/

open OscillatorContinuumRestingPoint

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- The infinite carrier over the exact dyadic cyclic state selected by the
common oscillator parameter spine. -/
abbrev ActualInfiniteClockedSample
    (system : Parameters ObservableMode) (level : ℕ) :=
  InfiniteClockedSample (system.State level)

theorem actualClockFrequency_positive
    (system : Parameters ObservableMode) (level : ℕ) :
    0 < (system.clockFrequencyNN level : ℝ) := by
  change 0 < (system.clock level).frequency
  exact (system.clock level).frequency_positive (system.rates level)

/-- The all-time law using definitionally the same finite Gibbs initial law,
actual uniformized kernel, and canonical clock frequency as the resting-point
and finite-horizon timed-word modules. -/
noncomputable def actualInfiniteClockedMeasure
    (system : Parameters ObservableMode) (level : ℕ) :
    Measure (ActualInfiniteClockedSample system level) :=
  infiniteClockedMeasure (system.clockFrequencyNN level : ℝ)
    (actualClockFrequency_positive system level)
    (system.initial level) (system.kernel level)

instance actualInfiniteClockedMeasure_isProbabilityMeasure
    (system : Parameters ObservableMode) (level : ℕ) :
    IsProbabilityMeasure (actualInfiniteClockedMeasure system level) := by
  unfold actualInfiniteClockedMeasure
  infer_instance

theorem actualInfiniteClockedMeasure_map_skeleton
    (system : Parameters ObservableMode) (level : ℕ) :
    Measure.map Prod.fst (actualInfiniteClockedMeasure system level) =
      skeletonMeasure (system.initial level) (system.kernel level) := by
  simpa [actualInfiniteClockedMeasure] using
    infiniteClockedMeasure_map_skeleton
      (system.clockFrequencyNN level : ℝ)
      (actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)

theorem actualSkeleton_prefix_next_factorization
    (system : Parameters ObservableMode) (level n : ℕ) :
    (skeletonMeasure (system.initial level) (system.kernel level)).map
          (Preorder.frestrictLe n) ⊗ₘ
        prefixTransitionKernel (system.kernel level) n =
      (skeletonMeasure (system.initial level) (system.kernel level)).map
        (fun path ↦ (Preorder.frestrictLe n path, path (n + 1))) :=
  skeleton_prefix_next_factorization
    (system.initial level) (system.kernel level) n

theorem actualInfiniteClockedMeasure_map_waitCoordinate
    (system : Parameters ObservableMode) (level n : ℕ) :
    Measure.map
        (fun sample : ActualInfiniteClockedSample system level ↦ sample.2 n)
        (actualInfiniteClockedMeasure system level) =
      expMeasure (system.clockFrequencyNN level : ℝ) := by
  simpa [actualInfiniteClockedMeasure] using
    infiniteClockedMeasure_map_waitCoordinate
      (system.clockFrequencyNN level : ℝ)
      (actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level) n

theorem actualSkeleton_waits_independent
    (system : Parameters ObservableMode) (level : ℕ) :
    IndepFun Prod.fst Prod.snd (actualInfiniteClockedMeasure system level) := by
  simpa [actualInfiniteClockedMeasure] using
    skeleton_waits_independent
      (system.clockFrequencyNN level : ℝ)
      (actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)

theorem actualInfiniteClockedMeasure_nonexplosive
    (system : Parameters ObservableMode) (level : ℕ) :
    actualInfiniteClockedMeasure system level
        {sample | Nonexplosive sample.2} = 1 := by
  simpa [actualInfiniteClockedMeasure] using
    infiniteClockedMeasure_nonexplosive
      (system.clockFrequencyNN level : ℝ)
      (actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)

theorem actualInfiniteClocked_nonexplosive_ae
    (system : Parameters ObservableMode) (level : ℕ) :
    ∀ᵐ sample ∂(actualInfiniteClockedMeasure system level),
      Nonexplosive sample.2 := by
  simpa [actualInfiniteClockedMeasure] using
    infiniteClocked_nonexplosive_ae
      (system.clockFrequencyNN level : ℝ)
      (actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)

/-- Actual physical-time state evaluation. -/
def actualStateAt (system : Parameters ObservableMode) (level : ℕ)
    (sample : ActualInfiniteClockedSample system level) (time : ℝ) :
    system.State level :=
  stateAt sample time

theorem measurable_actualStateAt
    (system : Parameters ObservableMode) (level : ℕ) (time : ℝ) :
    Measurable
      (fun sample : ActualInfiniteClockedSample system level ↦
        actualStateAt system level sample time) := by
  exact measurable_stateAt time

/-- Scope fence.  The exponential-arrival/Poisson-count and conditional
ordered-arrival identities needed to identify a finite-horizon projection with
`TimedFiniteWordLaw` are not present in Mathlib and are not assumed here. -/
def infiniteClockedMarkovProcessScope : String :=
  "one all-time probability law on the exact Gibbs-initialized uniformized Markov skeleton and an independent iid exponential holding-time sequence at the same canonical clock frequency; exact prefix/next-state factorization, coordinate exponential laws, measurable elapsed-count/state evaluation, and almost-sure nonexplosion; no assertion that oscillator-state increments are independent; no proved exponential-arrival Poisson count or finite-horizon timed-word projection, stopping-time restart, physical-time Dynkin formula, cadlag theorem, tightness, or process convergence"

end

end InfiniteClockedMarkovProcess

end Foundation.Rung0

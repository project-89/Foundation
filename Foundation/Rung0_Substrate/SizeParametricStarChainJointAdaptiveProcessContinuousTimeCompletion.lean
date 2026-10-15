/-
Rung 0 -- physical completion for the direct size-parametric star-chain jump
process.

The discrete completion clock counts genuine direct jumps.  Physical
completion is the stopped sum of holding times with indices strictly below
that clock.  In particular, the infinite hold at the first terminal state is
not multiplied by a zero indicator and never enters the completion sum.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock

namespace Foundation.Rung0

open Foundation.Meta Filter MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Topology

namespace SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion

open FiniteRecordBudgetAdaptiveProcess
open FiniteBlockAbsorption
open FinitePushedRateJumpProcess
open FinitePushedRateJumpProcessClock
open SizeParametricStarChainCLRWitness
open SizeParametricStarChainJointAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics
open SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption

noncomputable section

/-! ## The genuine direct-jump completion clock -/

/-- First terminal coordinate of the genuine direct-jump skeleton. -/
noncomputable def directCompletionClock (m : ℕ)
    (skeleton : ℕ → CanonicalJointState m) : ℕ∞ :=
  hittingAfter (fun steps path ↦ path steps)
    {state | state.history.Terminal} 0 skeleton

/-- The direct completion clock is a measurable extended-natural random
variable on skeleton space. -/
theorem measurable_directCompletionClock (m : ℕ) : Measurable
    (directCompletionClock m : (ℕ → CanonicalJointState m) → ℕ∞) := by
  let filtration : Filtration ℕ
      (inferInstance : MeasurableSpace (ℕ → CanonicalJointState m)) :=
    Filtration.const ℕ
      (inferInstance : MeasurableSpace (ℕ → CanonicalJointState m)) le_rfl
  have hadapted : Adapted filtration
      (fun steps (skeleton : ℕ → CanonicalJointState m) ↦ skeleton steps) := by
    intro steps
    exact measurable_pi_apply steps
  have hterminal : MeasurableSet
      {state : CanonicalJointState m | state.history.Terminal} :=
    MeasurableSet.of_discrete
  have hstopping := hadapted.isStoppingTime_hittingAfter (n := 0) hterminal
  rw [ENat.measurable_iff]
  intro steps
  change MeasurableSet
    {skeleton : ℕ → CanonicalJointState m |
      directCompletionClock m skeleton = (steps : ℕ∞)}
  have heq := hstopping.measurableSet_eq steps
  have hambient := filtration.le steps _ heq
  convert hambient using 1

/-- Coercion of the completion clock to `ENNReal` remains measurable. -/
theorem measurable_directCompletionClock_toENNReal (m : ℕ) : Measurable
    (fun skeleton : ℕ → CanonicalJointState m ↦
      (directCompletionClock m skeleton : ℝ≥0∞)) :=
  (Measurable.of_discrete : Measurable (fun clock : ℕ∞ ↦
      (clock : ℝ≥0∞))).comp (measurable_directCompletionClock m)

/-- Every coordinate strictly before the first terminal coordinate is
active.  No support or almost-sure premise is needed. -/
theorem directCompletionClock_lt_implies_active {m steps : ℕ}
    {skeleton : ℕ → CanonicalJointState m}
    (hclock : (steps : ℕ∞) < directCompletionClock m skeleton) :
    ¬ (skeleton steps).history.Terminal := by
  intro hterminal
  exact notMem_of_lt_hittingAfter hclock (Nat.zero_le steps) hterminal

/-! ## Exact tail counting -/

/-- One tail-count unit for the event that the named jump occurs before
completion. -/
noncomputable def directCompletionIndicator (m steps : ℕ)
    (skeleton : ℕ → CanonicalJointState m) : ℝ≥0∞ := by
  classical
  exact if (steps : ℕ∞) < directCompletionClock m skeleton then 1 else 0

theorem measurable_directCompletionIndicator (m steps : ℕ) : Measurable
    (directCompletionIndicator m steps) := by
  classical
  unfold directCompletionIndicator
  have hevent : MeasurableSet
      {skeleton : ℕ → CanonicalJointState m |
        (steps : ℕ∞) < directCompletionClock m skeleton} :=
    (MeasurableSet.of_discrete : MeasurableSet
      {clock : ℕ∞ | (steps : ℕ∞) < clock}).preimage
        (measurable_directCompletionClock m)
  exact Measurable.ite hevent measurable_const measurable_const

/-- Every extended-natural clock is exactly the number of strict-preclock
natural indices, including the infinite case. -/
theorem enat_toENNReal_eq_tsum_lt (clock : ℕ∞) :
    (clock : ℝ≥0∞) =
      ∑' steps : ℕ, if (steps : ℕ∞) < clock then 1 else 0 := by
  classical
  by_cases htop : clock = ⊤
  · rw [htop, ENat.toENNReal_top]
    have hfunction :
        (fun steps : ℕ ↦
          if (steps : ℕ∞) < (⊤ : ℕ∞) then (1 : ℝ≥0∞) else 0) =
            fun _ : ℕ ↦ (1 : ℝ≥0∞) := by
      funext steps
      simp
    rw [hfunction,
      ENNReal.tsum_const_eq_top_of_ne_zero one_ne_zero]
  · obtain ⟨finiteClock, hfiniteClock⟩ := ENat.ne_top_iff_exists.mp htop
    rw [← hfiniteClock]
    rw [ENat.toENNReal_coe]
    have houtside : ∀ steps ∉ Finset.range finiteClock,
        (if (steps : ℕ∞) < (finiteClock : ℕ∞)
          then (1 : ℝ≥0∞) else 0) = 0 := by
      intro steps hsteps
      have hle : finiteClock ≤ steps := by
        simpa [Finset.mem_range, not_lt] using hsteps
      have hnot : ¬ (steps : ℕ∞) < (finiteClock : ℕ∞) := by
        exact_mod_cast (not_lt.mpr hle)
      simp [hnot]
    calc
      (finiteClock : ℝ≥0∞) =
          ∑ _steps ∈ Finset.range finiteClock, (1 : ℝ≥0∞) := by simp
      _ = ∑ steps ∈ Finset.range finiteClock,
          if (steps : ℕ∞) < (finiteClock : ℕ∞) then 1 else 0 := by
        apply Finset.sum_congr rfl
        intro steps hsteps
        have hlt : (steps : ℕ∞) < (finiteClock : ℕ∞) := by
          exact_mod_cast Finset.mem_range.mp hsteps
        rw [if_pos hlt]
      _ = ∑' steps : ℕ,
          if (steps : ℕ∞) < (finiteClock : ℕ∞) then 1 else 0 :=
        (tsum_eq_sum (s := Finset.range finiteClock) houtside).symm

/-- Pointwise exact tail-sum identity for the direct completion clock. -/
theorem directCompletionClock_toENNReal_eq_tsum (m : ℕ)
    (skeleton : ℕ → CanonicalJointState m) :
    (directCompletionClock m skeleton : ℝ≥0∞) =
      ∑' steps : ℕ, directCompletionIndicator m steps skeleton := by
  simpa [directCompletionIndicator] using
    enat_toENNReal_eq_tsum_lt (directCompletionClock m skeleton)

/-- Exact layer-cake identity for the discrete direct completion clock. -/
theorem directCompletionClock_lintegral_eq_tailSum (m : ℕ)
    (initial : CanonicalJointState m) :
    (∫⁻ skeleton,
        (directCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) initial) =
      ∑' steps : ℕ,
        skeletonMeasure (directJointRateSystem m) initial
          {skeleton | (steps : ℕ∞) < directCompletionClock m skeleton} := by
  classical
  calc
    (∫⁻ skeleton,
        (directCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) initial) =
        ∫⁻ skeleton, ∑' steps : ℕ,
          directCompletionIndicator m steps skeleton
            ∂skeletonMeasure (directJointRateSystem m) initial := by
      apply lintegral_congr
      intro skeleton
      exact directCompletionClock_toENNReal_eq_tsum m skeleton
    _ = ∑' steps : ℕ,
        ∫⁻ skeleton, directCompletionIndicator m steps skeleton
          ∂skeletonMeasure (directJointRateSystem m) initial :=
      lintegral_tsum fun steps ↦
        (measurable_directCompletionIndicator m steps).aemeasurable
    _ = ∑' steps : ℕ,
        skeletonMeasure (directJointRateSystem m) initial
          {skeleton | (steps : ℕ∞) < directCompletionClock m skeleton} := by
      congr 1
      funext steps
      have hset : MeasurableSet
          {skeleton : ℕ → CanonicalJointState m |
            (steps : ℕ∞) < directCompletionClock m skeleton} :=
        (MeasurableSet.of_discrete : MeasurableSet
          {clock : ℕ∞ | (steps : ℕ∞) < clock}).preimage
            (measurable_directCompletionClock m)
      have hindicator : directCompletionIndicator m steps =
          {skeleton : ℕ → CanonicalJointState m |
            (steps : ℕ∞) < directCompletionClock m skeleton}.indicator 1 := by
        funext skeleton
        by_cases hclock : (steps : ℕ∞) < directCompletionClock m skeleton <;>
          simp [directCompletionIndicator, hclock]
      rw [hindicator, lintegral_indicator_one hset]

/-- The true completion-clock expectation is bounded by the independently
iterated nonterminal occupation tail. -/
theorem directCompletionClock_lintegral_le_expectedClockTail (m : ℕ)
    (initial : CanonicalJointState m) :
    (∫⁻ skeleton,
        (directCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) initial) ≤
      Certificate.expectedClockTail (row := directJumpRow m)
        (Terminal := fun state : CanonicalJointState m ↦
          state.history.Terminal) initial := by
  rw [directCompletionClock_lintegral_eq_tailSum]
  unfold Certificate.expectedClockTail
  exact ENNReal.tsum_le_tsum fun steps ↦ by
    calc
      skeletonMeasure (directJointRateSystem m) initial
          {skeleton | (steps : ℕ∞) < directCompletionClock m skeleton} ≤
          skeletonMeasure (directJointRateSystem m) initial
            {skeleton | ¬ (skeleton steps).history.Terminal} :=
        measure_mono (fun _skeleton hclock ↦
          directCompletionClock_lt_implies_active hclock)
      _ = predicateMass
          (fun state : CanonicalJointState m ↦ ¬ state.history.Terminal)
          (iteratePMF (directJumpRow m) initial steps) :=
        skeleton_nonstopped_coordinate_exact
          (directJointRateSystem m) initial steps

/-! ## Physical completion excludes the terminal infinite hold -/

/-- The `steps`th physical completion summand.  The branch is an `if`, not
indicator multiplication, so the terminal `infinity` is never evaluated in
the stopped-out branch. -/
noncomputable def directPhysicalCompletionSummand (m steps : ℕ)
    (sample : SeededJumpSample (CanonicalJointState m)) : ℝ≥0∞ := by
  classical
  exact if (steps : ℕ∞) < directCompletionClock m sample.1 then
    physicalHolding (directJointRateSystem m) sample steps else 0

/-- Physical time at which the first terminal direct-jump state is reached. -/
noncomputable def directPhysicalCompletionTime (m : ℕ)
    (sample : SeededJumpSample (CanonicalJointState m)) : ℝ≥0∞ :=
  ∑' steps : ℕ, directPhysicalCompletionSummand m steps sample

theorem measurable_directPhysicalCompletionSummand (m steps : ℕ) :
    Measurable (directPhysicalCompletionSummand m steps) := by
  classical
  unfold directPhysicalCompletionSummand
  have hevent : MeasurableSet
      {sample : SeededJumpSample (CanonicalJointState m) |
        (steps : ℕ∞) < directCompletionClock m sample.1} :=
    ((MeasurableSet.of_discrete : MeasurableSet
      {clock : ℕ∞ | (steps : ℕ∞) < clock}).preimage
        (measurable_directCompletionClock m)).preimage measurable_fst
  exact Measurable.ite hevent
    (measurable_physicalHolding (directJointRateSystem m) steps)
    measurable_const

theorem measurable_directPhysicalCompletionTime (m : ℕ) :
    Measurable (directPhysicalCompletionTime m) := by
  unfold directPhysicalCompletionTime
  exact Measurable.tsum fun steps ↦
    measurable_directPhysicalCompletionSummand m steps

/-! ## Tonelli factorization of the independent unit seeds -/

/-- Nonnegative magnitude of one latent unit-exponential seed. -/
def directSeedMagnitude (steps : ℕ) (seeds : ℕ → ℝ) : ℝ≥0∞ :=
  ENNReal.ofReal (max (seeds steps) 0)

theorem measurable_directSeedMagnitude (steps : ℕ) :
    Measurable (directSeedMagnitude steps) := by
  unfold directSeedMagnitude
  fun_prop

/-- Every seed coordinate has ENNReal mean one. -/
theorem directSeedMagnitude_lintegral_eq_one (steps : ℕ) :
    ∫⁻ seeds, directSeedMagnitude steps seeds ∂seedSequenceMeasure = 1 := by
  calc
    (∫⁻ seeds, directSeedMagnitude steps seeds ∂seedSequenceMeasure) =
        ∫⁻ seed, ENNReal.ofReal (max seed 0)
          ∂Measure.map (fun seeds : ℕ → ℝ ↦ seeds steps)
            seedSequenceMeasure := by
      exact (lintegral_map
        (by fun_prop : Measurable
          (fun seed : ℝ ↦ ENNReal.ofReal (max seed 0)))
        (measurable_pi_apply steps)).symm
    _ = ∫⁻ seed, ENNReal.ofReal (max seed 0) ∂expMeasure 1 := by
      rw [InfiniteClockedMarkovProcess.waitSequenceMeasure_map_coordinate
        1 zero_lt_one steps]
    _ = 1 := lintegral_max_expMeasure_one

/-- Product of the strict-precompletion indicator and one independent seed
magnitude. -/
noncomputable def directSeedWorkSummand (m steps : ℕ)
    (sample : SeededJumpSample (CanonicalJointState m)) : ℝ≥0∞ :=
  directCompletionIndicator m steps sample.1 *
    directSeedMagnitude steps sample.2

theorem measurable_directSeedWorkSummand (m steps : ℕ) :
    Measurable (directSeedWorkSummand m steps) := by
  unfold directSeedWorkSummand
  exact ((measurable_directCompletionIndicator m steps).comp
      measurable_fst).mul
    ((measurable_directSeedMagnitude steps).comp measurable_snd)

/-- Independent seed work accumulated strictly before completion. -/
noncomputable def directSeedWork (m : ℕ)
    (sample : SeededJumpSample (CanonicalJointState m)) : ℝ≥0∞ :=
  ∑' steps : ℕ, directSeedWorkSummand m steps sample

theorem measurable_directSeedWork (m : ℕ) :
    Measurable (directSeedWork m) := by
  unfold directSeedWork
  exact Measurable.tsum fun steps ↦ measurable_directSeedWorkSummand m steps

/-- Tonelli and product independence reduce one seed-work coordinate to its
skeleton tail indicator. -/
theorem lintegral_directSeedWorkSummand (m steps : ℕ)
    (initial : CanonicalJointState m) :
    (∫⁻ sample, directSeedWorkSummand m steps sample
        ∂seededJumpMeasure (directJointRateSystem m) initial) =
      ∫⁻ skeleton, directCompletionIndicator m steps skeleton
        ∂skeletonMeasure (directJointRateSystem m) initial := by
  unfold directSeedWorkSummand seededJumpMeasure
  rw [lintegral_prod_mul
    (measurable_directCompletionIndicator m steps).aemeasurable
    (measurable_directSeedMagnitude steps).aemeasurable,
    directSeedMagnitude_lintegral_eq_one, mul_one]

/-- The independent seed work has exactly the same expectation as the
discrete completion clock.  This is a Tonelli/product calculation, not a
Wald lemma. -/
theorem directSeedWork_lintegral_eq_completionClock (m : ℕ)
    (initial : CanonicalJointState m) :
    (∫⁻ sample, directSeedWork m sample
        ∂seededJumpMeasure (directJointRateSystem m) initial) =
      ∫⁻ skeleton, (directCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (directJointRateSystem m) initial := by
  calc
    (∫⁻ sample, directSeedWork m sample
        ∂seededJumpMeasure (directJointRateSystem m) initial) =
        ∑' steps : ℕ,
          ∫⁻ sample, directSeedWorkSummand m steps sample
            ∂seededJumpMeasure (directJointRateSystem m) initial := by
      unfold directSeedWork
      exact lintegral_tsum fun steps ↦
        (measurable_directSeedWorkSummand m steps).aemeasurable
    _ = ∑' steps : ℕ,
        ∫⁻ skeleton, directCompletionIndicator m steps skeleton
          ∂skeletonMeasure (directJointRateSystem m) initial := by
      congr 1
      funext steps
      exact lintegral_directSeedWorkSummand m steps initial
    _ = ∫⁻ skeleton, ∑' steps : ℕ,
        directCompletionIndicator m steps skeleton
          ∂skeletonMeasure (directJointRateSystem m) initial := by
      symm
      exact lintegral_tsum fun steps ↦
        (measurable_directCompletionIndicator m steps).aemeasurable
    _ = ∫⁻ skeleton, (directCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (directJointRateSystem m) initial := by
      apply lintegral_congr
      intro skeleton
      exact (directCompletionClock_toENNReal_eq_tsum m skeleton).symm

/-! ## Physical-time domination by the adapted exit floor -/

/-- On an adapted skeleton, every strict-precompletion physical hold is at
most its unit seed divided by the uniform adapted exit floor. -/
theorem directPhysicalCompletionSummand_le_seedWork {m steps : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hadapted : ∀ n, ActualFieldAdapted m (sample.1 n)) :
    directPhysicalCompletionSummand m steps sample ≤
      directSeedWorkSummand m steps sample *
        (ENNReal.ofReal (adaptedRateLower m))⁻¹ := by
  classical
  by_cases hclock : (steps : ℕ∞) < directCompletionClock m sample.1
  · have hactive : ¬ (sample.1 steps).history.Terminal :=
      directCompletionClock_lt_implies_active hclock
    have hrate : adaptedRateLower m ≤
        directExitIntensity m (sample.1 steps) :=
      adaptedRateLower_le_directExitIntensity (hadapted steps) hactive
    rw [directPhysicalCompletionSummand, if_pos hclock,
      physicalHolding_active (directJointRateSystem m) sample steps hactive,
      directSeedWorkSummand, directCompletionIndicator, if_pos hclock, one_mul]
    have hdiv : max (sample.2 steps) 0 /
        directExitIntensity m (sample.1 steps) ≤
        max (sample.2 steps) 0 / adaptedRateLower m :=
      div_le_div_of_nonneg_left (le_max_right _ _)
        (adaptedRateLower_positive m) hrate
    calc
      ENNReal.ofReal
          (max (sample.2 steps) 0 /
            directExitIntensity m (sample.1 steps)) ≤
          ENNReal.ofReal
            (max (sample.2 steps) 0 / adaptedRateLower m) :=
        ENNReal.ofReal_le_ofReal hdiv
      _ = directSeedMagnitude steps sample.2 *
          (ENNReal.ofReal (adaptedRateLower m))⁻¹ := by
        rw [ENNReal.ofReal_div_of_pos (adaptedRateLower_positive m)]
        rfl
  · simp [directPhysicalCompletionSummand, directSeedWorkSummand,
      directCompletionIndicator, hclock]

/-- Pointwise stopped-sum domination on an adapted skeleton. -/
theorem directPhysicalCompletionTime_le_seedWork {m : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hadapted : ∀ n, ActualFieldAdapted m (sample.1 n)) :
    directPhysicalCompletionTime m sample ≤
      directSeedWork m sample *
        (ENNReal.ofReal (adaptedRateLower m))⁻¹ := by
  unfold directPhysicalCompletionTime directSeedWork
  calc
    (∑' steps : ℕ, directPhysicalCompletionSummand m steps sample) ≤
        ∑' steps : ℕ, directSeedWorkSummand m steps sample *
          (ENNReal.ofReal (adaptedRateLower m))⁻¹ :=
      ENNReal.tsum_le_tsum fun steps ↦
        directPhysicalCompletionSummand_le_seedWork sample hadapted
    _ = (∑' steps : ℕ, directSeedWorkSummand m steps sample) *
        (ENNReal.ofReal (adaptedRateLower m))⁻¹ :=
      ENNReal.tsum_mul_right

/-- Any almost-sure adaptedness theorem on the skeleton lifts through the
exact skeleton marginal of the seeded product law. -/
theorem directPhysicalCompletionTime_le_seedWork_ae {m : ℕ}
    (initial : CanonicalJointState m)
    (hadapted : ∀ᵐ skeleton
        ∂skeletonMeasure (directJointRateSystem m) initial,
          ∀ n, ActualFieldAdapted m (skeleton n)) :
    ∀ᵐ sample ∂seededJumpMeasure (directJointRateSystem m) initial,
      directPhysicalCompletionTime m sample ≤
        directSeedWork m sample *
          (ENNReal.ofReal (adaptedRateLower m))⁻¹ := by
  have hadaptedMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (directJointRateSystem m) initial),
        ∀ n, ActualFieldAdapted m (skeleton n) := by
    rw [seededJumpMeasure_map_skeleton]
    exact hadapted
  exact (ae_of_ae_map measurable_fst.aemeasurable hadaptedMap).mono
    fun sample hsample ↦
      directPhysicalCompletionTime_le_seedWork sample hsample

/-- Expected physical completion is at most expected genuine jump count
divided by the adapted exit floor. -/
theorem directPhysicalCompletionTime_lintegral_le_completionClock {m : ℕ}
    (initial : CanonicalJointState m)
    (hadapted : ∀ᵐ skeleton
        ∂skeletonMeasure (directJointRateSystem m) initial,
          ∀ n, ActualFieldAdapted m (skeleton n)) :
    (∫⁻ sample, directPhysicalCompletionTime m sample
        ∂seededJumpMeasure (directJointRateSystem m) initial) ≤
      (∫⁻ skeleton, (directCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) initial) *
        (ENNReal.ofReal (adaptedRateLower m))⁻¹ := by
  calc
    (∫⁻ sample, directPhysicalCompletionTime m sample
        ∂seededJumpMeasure (directJointRateSystem m) initial) ≤
        ∫⁻ sample, directSeedWork m sample *
          (ENNReal.ofReal (adaptedRateLower m))⁻¹
            ∂seededJumpMeasure (directJointRateSystem m) initial :=
      lintegral_mono_ae
        (directPhysicalCompletionTime_le_seedWork_ae initial hadapted)
    _ = (∫⁻ sample, directSeedWork m sample
          ∂seededJumpMeasure (directJointRateSystem m) initial) *
          (ENNReal.ofReal (adaptedRateLower m))⁻¹ :=
      lintegral_mul_const _ (measurable_directSeedWork m)
    _ = (∫⁻ skeleton, (directCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) initial) *
        (ENNReal.ofReal (adaptedRateLower m))⁻¹ := by
      rw [directSeedWork_lintegral_eq_completionClock]

/-- Certificate-ready form of the expected physical completion bound. -/
theorem directPhysicalCompletionTime_lintegral_le_expectedClockTail {m : ℕ}
    (initial : CanonicalJointState m)
    (hadapted : ∀ᵐ skeleton
        ∂skeletonMeasure (directJointRateSystem m) initial,
          ∀ n, ActualFieldAdapted m (skeleton n)) :
    (∫⁻ sample, directPhysicalCompletionTime m sample
        ∂seededJumpMeasure (directJointRateSystem m) initial) ≤
      Certificate.expectedClockTail (row := directJumpRow m)
          (Terminal := fun state : CanonicalJointState m ↦
            state.history.Terminal) initial *
        (ENNReal.ofReal (adaptedRateLower m))⁻¹ :=
  (directPhysicalCompletionTime_lintegral_le_completionClock initial
    hadapted).trans
      (mul_le_mul_left
        (directCompletionClock_lintegral_le_expectedClockTail m initial) _)

/-! ## Arrival semantics at the stopped boundary -/

/-- When the first terminal coordinate is the finite natural `clock`, the
stopped physical sum is exactly the ordinary arrival time of that
coordinate. -/
theorem directPhysicalCompletionTime_eq_arrival_of_clock_eq {m clock : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hclock : directCompletionClock m sample.1 = (clock : ℕ∞)) :
    directPhysicalCompletionTime m sample =
      physicalArrival (directJointRateSystem m) sample clock := by
  unfold directPhysicalCompletionTime physicalArrival
  rw [tsum_eq_sum (s := Finset.range clock)]
  · apply Finset.sum_congr rfl
    intro steps hsteps
    unfold directPhysicalCompletionSummand
    rw [if_pos]
    rw [hclock]
    exact_mod_cast Finset.mem_range.mp hsteps
  · intro steps hsteps
    unfold directPhysicalCompletionSummand
    rw [if_neg]
    intro hbefore
    apply hsteps
    rw [hclock] at hbefore
    exact Finset.mem_range.mpr (by exact_mod_cast hbefore)

/-- A finite first-hitting clock really names a terminal skeleton
coordinate. -/
theorem directCompletionState_terminal {m : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hfinite : directCompletionClock m sample.1 ≠ ⊤) :
    (sample.1 (directCompletionClock m sample.1).untopA).history.Terminal := by
  unfold directCompletionClock at hfinite ⊢
  exact hittingAfter_mem_set_of_ne_top hfinite

/-- The first terminal coordinate holds forever. -/
theorem directCompletionTerminal_hold {m : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hfinite : directCompletionClock m sample.1 ≠ ⊤) :
    physicalHolding (directJointRateSystem m) sample
        (directCompletionClock m sample.1).untopA = ∞ :=
  physicalHolding_stopped (directJointRateSystem m) sample _
    (directCompletionState_terminal sample hfinite)

/-- The infinite terminal hold first enters the next arrival, which is
therefore infinite.  It is absent from physical completion itself. -/
theorem directArrival_after_completion_eq_top {m : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hfinite : directCompletionClock m sample.1 ≠ ⊤) :
    physicalArrival (directJointRateSystem m) sample
        ((directCompletionClock m sample.1).untopA + 1) = ∞ := by
  rw [physicalArrival_succ,
    directCompletionTerminal_hold sample hfinite, add_top]

/-- On the finite-completion event, physical completion is the arrival time
of the first terminal skeleton coordinate. -/
theorem directPhysicalCompletionTime_eq_arrival_of_ne_top {m : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hfinite : directCompletionClock m sample.1 ≠ ⊤) :
    directPhysicalCompletionTime m sample =
      physicalArrival (directJointRateSystem m) sample
        (WithTop.untop (directCompletionClock m sample.1) hfinite) := by
  apply directPhysicalCompletionTime_eq_arrival_of_clock_eq sample
  exact (WithTop.coe_untop _ hfinite).symm

/-! ## The embedded skeleton is recovered at its physical arrivals -/

/-- Physical arrivals are monotone for every raw seeded sample. -/
theorem directPhysicalArrival_mono {m : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m)) :
    Monotone (physicalArrival (directJointRateSystem m) sample) := by
  intro first second hfirst
  unfold physicalArrival
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.range_mono hfirst) (fun _ _ _ ↦ bot_le)

/-- On a strictly precompletion coordinate with a positive seed, the current
physical hold is strictly positive. -/
theorem directPhysicalHolding_pos_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hbefore : (steps : ℕ∞) < directCompletionClock m sample.1)
    (hseed : 0 < sample.2 steps) :
    0 < physicalHolding (directJointRateSystem m) sample steps := by
  have hactive : ¬ (sample.1 steps).history.Terminal :=
    directCompletionClock_lt_implies_active hbefore
  rw [physicalHolding_active (directJointRateSystem m) sample steps hactive]
  apply ENNReal.ofReal_pos.mpr
  apply div_pos
  · exact hseed.trans_le (le_max_left _ _)
  · exact (directJointRateSystem m).exitIntensity_positive hactive

/-- Every strictly precompletion arrival is finite. -/
theorem directPhysicalArrival_ne_top_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hbefore : (steps : ℕ∞) < directCompletionClock m sample.1) :
    physicalArrival (directJointRateSystem m) sample steps ≠ ∞ := by
  unfold physicalArrival
  apply ENNReal.sum_ne_top.mpr
  intro earlier hearlier
  have hearlier_lt : earlier < steps := Finset.mem_range.mp hearlier
  have hearlier_le : (earlier : ℕ∞) ≤ (steps : ℕ∞) := by
    exact_mod_cast hearlier_lt.le
  have hactive : ¬ (sample.1 earlier).history.Terminal :=
    directCompletionClock_lt_implies_active (hearlier_le.trans_lt hbefore)
  rw [physicalHolding_active
    (directJointRateSystem m) sample earlier hactive]
  exact ENNReal.ofReal_ne_top

/-- With positive seeds, the elapsed-count search recovers every skeleton
index strictly before completion at its exact physical arrival. -/
theorem elapsedCount_physicalArrival_eq_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hseeds : ∀ n, 0 < sample.2 n)
    (hbefore : (steps : ℕ∞) < directCompletionClock m sample.1) :
    elapsedCount (directJointRateSystem m) sample
      (physicalArrival (directJointRateSystem m) sample steps) = steps := by
  classical
  let time := physicalArrival (directJointRateSystem m) sample steps
  have hholding : 0 <
      physicalHolding (directJointRateSystem m) sample steps :=
    directPhysicalHolding_pos_of_before_completion sample hbefore
      (hseeds steps)
  have harrivalFinite : time ≠ ∞ :=
    directPhysicalArrival_ne_top_of_before_completion sample hbefore
  have hcross : crosses (directJointRateSystem m) sample time steps := by
    unfold crosses time
    rw [physicalArrival_succ]
    exact ENNReal.lt_add_right harrivalFinite hholding.ne'
  unfold elapsedCount
  apply (Nat.find_eq_iff
    (crossingSearch_exists (directJointRateSystem m) sample time)).mpr
  refine ⟨Or.inl hcross, ?_⟩
  intro earlier hearlier hpredicate
  rcases hpredicate with hearlierCross | ⟨_hearlierZero, hnoCrossing⟩
  · have hmono : physicalArrival (directJointRateSystem m) sample
        (earlier + 1) ≤ time := by
      exact directPhysicalArrival_mono sample
        (Nat.succ_le_iff.mpr hearlier)
    exact (not_lt_of_ge hmono) hearlierCross
  · exact hnoCrossing ⟨steps, hcross⟩

/-- Pathwise skeleton-at-arrivals identity on positive seeds, up to but not
including the first terminal coordinate. -/
theorem stateAt_physicalArrival_eq_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hseeds : ∀ n, 0 < sample.2 n)
    (hbefore : (steps : ℕ∞) < directCompletionClock m sample.1) :
    stateAt (directJointRateSystem m) sample
        (physicalArrival (directJointRateSystem m) sample steps) =
      sample.1 steps := by
  unfold stateAt
  rw [elapsedCount_physicalArrival_eq_of_before_completion
    sample hseeds hbefore]

/-- All embedded direct-jump coordinates strictly before completion are
recovered by the real-time observable at their arrival times almost surely. -/
theorem stateAt_physicalArrival_eq_ae (m : ℕ)
    (initial : CanonicalJointState m) :
    ∀ᵐ sample ∂seededJumpMeasure (directJointRateSystem m) initial,
      ∀ steps : ℕ, (steps : ℕ∞) < directCompletionClock m sample.1 →
        stateAt (directJointRateSystem m) sample
            (physicalArrival (directJointRateSystem m) sample steps) =
          sample.1 steps := by
  have hpositive : ∀ᵐ seeds ∂seedSequenceMeasure,
      ∀ n, 0 < seeds n :=
    InfiniteClockedMarkovProcess.waitCoordinates_positive_ae 1 zero_lt_one
  have hpositiveMap : ∀ᵐ seeds
      ∂Measure.map Prod.snd
        (seededJumpMeasure (directJointRateSystem m) initial),
      ∀ n, 0 < seeds n := by
    rw [seededJumpMeasure_map_seeds]
    exact hpositive
  exact (ae_of_ae_map measurable_snd.aemeasurable hpositiveMap).mono
    fun sample hseeds steps hbefore ↦
      stateAt_physicalArrival_eq_of_before_completion
        sample hseeds hbefore

/-! ## The real-time observable at completion -/

/-- A finite first terminal coordinate has a finite arrival time: only its
strictly earlier active holds enter that arrival. -/
theorem directPhysicalArrival_ne_top_of_clock_eq {m clock : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hclock : directCompletionClock m sample.1 = (clock : ℕ∞)) :
    physicalArrival (directJointRateSystem m) sample clock ≠ ∞ := by
  unfold physicalArrival
  apply ENNReal.sum_ne_top.mpr
  intro steps hsteps
  have hlt : steps < clock := Finset.mem_range.mp hsteps
  have hbefore : (steps : ℕ∞) < directCompletionClock m sample.1 := by
    rw [hclock]
    exact_mod_cast hlt
  have hactive : ¬ (sample.1 steps).history.Terminal :=
    directCompletionClock_lt_implies_active hbefore
  rw [physicalHolding_active
    (directJointRateSystem m) sample steps hactive]
  exact ENNReal.ofReal_ne_top

/-- The natural coordinate named by a finite completion clock is terminal. -/
theorem directCompletionState_terminal_of_clock_eq {m clock : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hclock : directCompletionClock m sample.1 = (clock : ℕ∞)) :
    (sample.1 clock).history.Terminal := by
  have hfinite : directCompletionClock m sample.1 ≠ ⊤ := by
    rw [hclock]
    exact WithTop.coe_ne_top
  have hterminal := directCompletionState_terminal sample hfinite
  simpa [hclock] using hterminal

/-- At a finite first-terminal arrival, the elapsed-count search returns the
terminal skeleton coordinate itself.  Earlier arrivals cannot cross it, and
the terminal infinite hold makes the named crossing strict. -/
theorem elapsedCount_directPhysicalCompletionTime_eq {m clock : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hclock : directCompletionClock m sample.1 = (clock : ℕ∞)) :
    elapsedCount (directJointRateSystem m) sample
      (directPhysicalCompletionTime m sample) = clock := by
  classical
  have htime : directPhysicalCompletionTime m sample =
      physicalArrival (directJointRateSystem m) sample clock :=
    directPhysicalCompletionTime_eq_arrival_of_clock_eq sample hclock
  have hterminal : (sample.1 clock).history.Terminal :=
    directCompletionState_terminal_of_clock_eq sample hclock
  have hhold : physicalHolding (directJointRateSystem m) sample clock = ∞ :=
    physicalHolding_stopped (directJointRateSystem m) sample clock hterminal
  have harrivalFinite :
      physicalArrival (directJointRateSystem m) sample clock ≠ ∞ :=
    directPhysicalArrival_ne_top_of_clock_eq sample hclock
  have hcross : crosses (directJointRateSystem m) sample
      (directPhysicalCompletionTime m sample) clock := by
    unfold crosses
    rw [htime, physicalArrival_succ, hhold, add_top]
    exact harrivalFinite.lt_top
  unfold elapsedCount
  apply (Nat.find_eq_iff
    (crossingSearch_exists (directJointRateSystem m) sample
      (directPhysicalCompletionTime m sample))).mpr
  refine ⟨Or.inl hcross, ?_⟩
  intro earlier hearlier hpredicate
  rcases hpredicate with hearlierCross | ⟨_hearlierZero, hnoCrossing⟩
  · have hmono : physicalArrival (directJointRateSystem m) sample
        (earlier + 1) ≤ directPhysicalCompletionTime m sample := by
      rw [htime]
      exact directPhysicalArrival_mono sample
        (Nat.succ_le_iff.mpr hearlier)
    exact (not_lt_of_ge hmono) hearlierCross
  · exact hnoCrossing ⟨clock, hcross⟩

/-- The totalized real-time observable is exactly the terminal skeleton state
at physical completion. -/
theorem stateAt_directPhysicalCompletionTime_eq {m clock : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hclock : directCompletionClock m sample.1 = (clock : ℕ∞)) :
    stateAt (directJointRateSystem m) sample
        (directPhysicalCompletionTime m sample) = sample.1 clock := by
  unfold stateAt
  rw [elapsedCount_directPhysicalCompletionTime_eq sample hclock]

/-- Consequently the state observed at a finite physical completion time is
terminal. -/
theorem stateAt_directPhysicalCompletionTime_terminal {m clock : ℕ}
    (sample : SeededJumpSample (CanonicalJointState m))
    (hclock : directCompletionClock m sample.1 = (clock : ℕ∞)) :
    (stateAt (directJointRateSystem m) sample
      (directPhysicalCompletionTime m sample)).history.Terminal := by
  rw [stateAt_directPhysicalCompletionTime_eq sample hclock]
  exact directCompletionState_terminal_of_clock_eq sample hclock

/-! ## The zero-budget boundary -/

/-- Under any direct skeleton law, coordinate zero is the supplied initial
state almost surely. -/
theorem directSkeleton_zero_eq_initial_ae {m : ℕ}
    (initial : CanonicalJointState m) :
    ∀ᵐ skeleton ∂skeletonMeasure (directJointRateSystem m) initial,
      skeleton 0 = initial := by
  let event : Set (ℕ → CanonicalJointState m) :=
    {skeleton | skeleton 0 = initial}
  have hevent : MeasurableSet event := by
    exact (MeasurableSet.singleton initial).preimage (measurable_pi_apply 0)
  apply (mem_ae_iff_prob_eq_one hevent).mpr
  have hmap := skeletonMeasure_map_zero (directJointRateSystem m) initial
  have hvalue := congrArg
    (fun measure : Measure (CanonicalJointState m) ↦ measure {initial}) hmap
  rw [Measure.map_apply (measurable_pi_apply 0)
    (MeasurableSet.singleton initial)] at hvalue
  have heventEq : event =
      (fun skeleton : ℕ → CanonicalJointState m ↦ skeleton 0) ⁻¹'
        {initial} := by
    ext skeleton
    simp [event]
  rw [heventEq]
  exact hvalue.trans (by simp)

/-- If coordinate zero is already terminal, its first-hitting clock is
exactly zero. -/
theorem directCompletionClock_eq_zero_of_initial_terminal {m : ℕ}
    (skeleton : ℕ → CanonicalJointState m)
    (hterminal : (skeleton 0).history.Terminal) :
    directCompletionClock m skeleton = 0 := by
  apply le_antisymm
  · unfold directCompletionClock
    exact hittingAfter_le_of_mem le_rfl hterminal
  · exact bot_le

/-- The `m=0` canonical process is terminal at coordinate zero almost
surely, so both its genuine jump count and physical completion time are
exactly zero. -/
theorem zeroBudget_completion_exact_ae :
    ∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem 0) (canonicalState 0 0),
      directCompletionClock 0 sample.1 = 0 ∧
        directPhysicalCompletionTime 0 sample = 0 := by
  have hzeroSkeleton : ∀ᵐ skeleton
      ∂skeletonMeasure (directJointRateSystem 0) (canonicalState 0 0),
      skeleton 0 = canonicalState 0 0 :=
    directSkeleton_zero_eq_initial_ae (canonicalState 0 0)
  have hzeroMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (directJointRateSystem 0) (canonicalState 0 0)),
      skeleton 0 = canonicalState 0 0 := by
    rw [seededJumpMeasure_map_skeleton]
    exact hzeroSkeleton
  exact (ae_of_ae_map measurable_fst.aemeasurable hzeroMap).mono
    fun sample hsample ↦ by
      have hterminal : (sample.1 0).history.Terminal := by
        rw [hsample]
        exact canonical_terminal
      have hclock := directCompletionClock_eq_zero_of_initial_terminal
        sample.1 hterminal
      refine ⟨hclock, ?_⟩
      rw [directPhysicalCompletionTime_eq_arrival_of_clock_eq sample hclock]
      simp [physicalArrival]

/-! ## Canonical adaptedness and quantitative physical completion -/

/-- At every fixed direct-jump coordinate, failure of the actual-field
invariant has probability zero. -/
theorem directSkeleton_coordinate_not_actualFieldAdapted_zero
    (m steps : ℕ) :
    skeletonMeasure (directJointRateSystem m) (canonicalState m 0)
      {skeleton | ¬ ActualFieldAdapted m (skeleton steps)} = 0 := by
  have hmap := skeletonMeasure_map_coordinate
    (directJointRateSystem m) (canonicalState m 0) steps
  have hmeas : MeasurableSet
      {state : CanonicalJointState m | ¬ ActualFieldAdapted m state} :=
    MeasurableSet.of_discrete
  have hcoordinate := congrArg
    (fun measure : Measure (CanonicalJointState m) ↦
      measure {state | ¬ ActualFieldAdapted m state}) hmap
  rw [Measure.map_apply (measurable_pi_apply steps) hmeas] at hcoordinate
  have hexact :
      skeletonMeasure (directJointRateSystem m) (canonicalState m 0)
          {skeleton | ¬ ActualFieldAdapted m (skeleton steps)} =
        (iteratePMF (directJumpRow m) (canonicalState m 0) steps).toMeasure
          {state | ¬ ActualFieldAdapted m state} := by
    simpa only [Set.preimage_setOf_eq] using hcoordinate
  rw [hexact, PMF.toMeasure_apply_fintype]
  apply Finset.sum_eq_zero
  intro state _
  by_cases hadapted : ActualFieldAdapted m state
  · simp [hadapted]
  · have hzero :
        iteratePMF (directJumpRow m) (canonicalState m 0) steps state = 0 :=
      Certificate.iteratePMF_good_support
        (directActualFieldAbsorptionCertificate m)
        (canonical_initial_actualFieldAdapted m) steps state hadapted
    simp [hadapted, hzero]

/-- The canonical direct skeleton remains in the actual-field replay
invariant at every coordinate almost surely. -/
theorem directSkeleton_actualFieldAdapted_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0),
      ∀ steps, ActualFieldAdapted m (skeleton steps) := by
  apply ae_all_iff.mpr
  intro steps
  rw [ae_iff]
  exact directSkeleton_coordinate_not_actualFieldAdapted_zero m steps

/-- Explicit expected genuine-jump completion bound from the direct finite
block certificate. -/
theorem directCompletionClock_expectation_le (m : ℕ) :
    (∫⁻ skeleton, (directCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0)) ≤
      (directCompletionBlockLength m : ℝ≥0∞) *
        (directCompletionEpsilon m)⁻¹ := by
  calc
    (∫⁻ skeleton, (directCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0)) ≤
        Certificate.expectedClockTail (row := directJumpRow m)
          (Terminal := fun state : CanonicalJointState m ↦
            state.history.Terminal) (canonicalState m 0) :=
      directCompletionClock_lintegral_le_expectedClockTail
        m (canonicalState m 0)
    _ ≤ (directCompletionBlockLength m : ℝ≥0∞) *
        (1 - (directActualFieldAbsorptionCertificate m).failureRatio)⁻¹ :=
      Certificate.expectedClockTail_le
        (directActualFieldAbsorptionCertificate m)
        (canonical_initial_actualFieldAdapted m)
    _ = (directCompletionBlockLength m : ℝ≥0∞) *
        (directCompletionEpsilon m)⁻¹ := by
      congr 1
      unfold Certificate.failureRatio
      change (1 - (1 - directCompletionEpsilon m))⁻¹ =
        (directCompletionEpsilon m)⁻¹
      rw [ENNReal.sub_sub_cancel ENNReal.one_ne_top
        (directCompletionEpsilon_le_one m)]

/-- The genuine direct-jump completion clock has finite expectation. -/
theorem directCompletionClock_expectation_lt_top (m : ℕ) :
    (∫⁻ skeleton, (directCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0)) <
      ∞ := by
  refine (directCompletionClock_expectation_le m).trans_lt ?_
  apply ENNReal.mul_lt_top
  · simp
  · exact ENNReal.inv_lt_top.mpr (directCompletionEpsilon_positive m)

/-- The physical completion expectation is bounded by the certified direct
jump count times the inverse adapted exit floor. -/
theorem directPhysicalCompletionTime_expectation_le (m : ℕ) :
    (∫⁻ sample, directPhysicalCompletionTime m sample
        ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) ≤
      ((directCompletionBlockLength m : ℝ≥0∞) *
          (directCompletionEpsilon m)⁻¹) *
        (ENNReal.ofReal (adaptedRateLower m))⁻¹ := by
  exact (directPhysicalCompletionTime_lintegral_le_completionClock
    (canonicalState m 0) (directSkeleton_actualFieldAdapted_ae m)).trans
      (mul_le_mul_left (directCompletionClock_expectation_le m) _)

/-- In particular, physical completion has finite expectation. -/
theorem directPhysicalCompletionTime_expectation_lt_top (m : ℕ) :
    (∫⁻ sample, directPhysicalCompletionTime m sample
        ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) <
      ∞ := by
  refine (directPhysicalCompletionTime_expectation_le m).trans_lt ?_
  apply ENNReal.mul_lt_top
  · apply ENNReal.mul_lt_top
    · simp
    · exact ENNReal.inv_lt_top.mpr (directCompletionEpsilon_positive m)
  · exact ENNReal.inv_lt_top.mpr
      (ENNReal.ofReal_pos.mpr (adaptedRateLower_positive m))

/-- The canonical direct completion clock is finite almost surely. -/
theorem directCompletionClock_ne_top_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0),
      directCompletionClock m skeleton ≠ ⊤ := by
  have hfinite := ae_lt_top
    (measurable_directCompletionClock_toENNReal m)
    (directCompletionClock_expectation_lt_top m).ne
  exact hfinite.mono fun skeleton hlt htop ↦ by
    rw [htop, ENat.toENNReal_top] at hlt
    exact (lt_irrefl ∞ hlt)

/-- The physical completion time is finite almost surely. -/
theorem directPhysicalCompletionTime_ne_top_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0),
      directPhysicalCompletionTime m sample ≠ ∞ := by
  have hfinite := ae_lt_top (measurable_directPhysicalCompletionTime m)
    (directPhysicalCompletionTime_expectation_lt_top m).ne
  exact hfinite.mono fun _ hlt ↦ hlt.ne

/-- Canonical direct-jump adaptedness lifted to the full seeded law. -/
theorem directSeeded_actualFieldAdapted_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0),
      ∀ steps, ActualFieldAdapted m (sample.1 steps) := by
  have hadaptedMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)),
      ∀ steps, ActualFieldAdapted m (skeleton steps) := by
    rw [seededJumpMeasure_map_skeleton]
    exact directSkeleton_actualFieldAdapted_ae m
  exact ae_of_ae_map measurable_fst.aemeasurable hadaptedMap

/-- Almost-sure finiteness of the direct completion clock lifted to the full
seeded law. -/
theorem directCompletionClock_ne_top_seeded_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0),
      directCompletionClock m sample.1 ≠ ⊤ := by
  have hfiniteMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)),
      directCompletionClock m skeleton ≠ ⊤ := by
    rw [seededJumpMeasure_map_skeleton]
    exact directCompletionClock_ne_top_ae m
  exact ae_of_ae_map measurable_fst.aemeasurable hfiniteMap

/-- Physical completion reaches, in finite time almost surely, a terminal
real-time state whose decoded coupling is exactly the Phase42 actual field
and whose task selector is empty. -/
theorem directPhysicalCompletion_terminal_recovery_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0),
      ∃ clock : ℕ,
        directCompletionClock m sample.1 = (clock : ℕ∞) ∧
        directPhysicalCompletionTime m sample < ∞ ∧
        directPhysicalCompletionTime m sample =
          physicalArrival (directJointRateSystem m) sample clock ∧
        stateAt (directJointRateSystem m) sample
            (directPhysicalCompletionTime m sample) = sample.1 clock ∧
        (sample.1 clock).history.Terminal ∧
        preCoupling (jointLaw m)
            (stateAt (directJointRateSystem m) sample
              (directPhysicalCompletionTime m sample)) = actualField m m ∧
        selectUniqueHot
            (preCoupling (jointLaw m)
              (stateAt (directJointRateSystem m) sample
                (directPhysicalCompletionTime m sample))) = none := by
  filter_upwards [directCompletionClock_ne_top_seeded_ae m,
    directPhysicalCompletionTime_ne_top_ae m,
    directSeeded_actualFieldAdapted_ae m] with sample hclockFinite htimeFinite
      hadapted
  obtain ⟨clock, hclockReverse⟩ := ENat.ne_top_iff_exists.mp hclockFinite
  have hclock : directCompletionClock m sample.1 = (clock : ℕ∞) :=
    hclockReverse.symm
  have hterminal : (sample.1 clock).history.Terminal :=
    directCompletionState_terminal_of_clock_eq sample hclock
  have hstate : stateAt (directJointRateSystem m) sample
      (directPhysicalCompletionTime m sample) = sample.1 clock :=
    stateAt_directPhysicalCompletionTime_eq sample hclock
  have hdecode : preCoupling (jointLaw m) (sample.1 clock) =
      actualField m m :=
    actualFieldAdapted_terminal_decode (hadapted clock) hterminal
  have hselector : selectUniqueHot
      (preCoupling (jointLaw m) (sample.1 clock)) = none :=
    actualFieldAdapted_terminal_selector_none (hadapted clock) hterminal
  refine ⟨clock, hclock, htimeFinite.lt_top,
    directPhysicalCompletionTime_eq_arrival_of_clock_eq sample hclock,
    hstate, hterminal, ?_, ?_⟩
  · simpa [hstate] using hdecode
  · simpa [hstate] using hselector

/-! ## Concrete probability, conditional law, and nonexplosion -/

/-- The concrete direct skeleton/seed carrier is a probability law. -/
theorem directSeededJumpMeasure_isProbability (m : ℕ) :
    IsProbabilityMeasure
      (seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) := by
  infer_instance

/-- Independent seeds preserve the exact normalized direct-jump skeleton
marginal. -/
theorem directSeededJumpMeasure_map_skeleton (m : ℕ) :
    Measure.map Prod.fst
        (seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) =
      skeletonMeasure (directJointRateSystem m) (canonicalState m 0) :=
  seededJumpMeasure_map_skeleton _ _

/-- Concrete exact joint conditional holding law at the true state exit
intensity, on every measurable skeleton rectangle pinned at an active state. -/
theorem directActiveHolding_rectangle_factorization {m : ℕ}
    (state : CanonicalJointState m) (hactive : ¬ state.history.Terminal)
    (steps : ℕ) {skeletonEvent : Set (ℕ → CanonicalJointState m)}
    (hskeleton : MeasurableSet skeletonEvent)
    (hcoordinate : skeletonEvent ⊆ {path | path steps = state})
    {holdingEvent : Set ℝ} (hholding : MeasurableSet holdingEvent) :
    seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)
        {sample | sample.1 ∈ skeletonEvent ∧
          activeHoldingReal (directJointRateSystem m) sample steps ∈
            holdingEvent} =
      skeletonMeasure (directJointRateSystem m) (canonicalState m 0)
          skeletonEvent *
        expMeasure (directExitIntensity m state) holdingEvent := by
  exact activeHolding_rectangle_factorization
    (directJointRateSystem m) (canonicalState m 0) state hactive steps
      hskeleton hcoordinate hholding

/-- The concrete state-dependent direct clock is nonexplosive almost surely. -/
theorem directPhysical_nonexplosive_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0),
      Nonexplosive (directJointRateSystem m) sample :=
  seededJump_nonexplosive_ae (directJointRateSystem m) (canonicalState m 0)

/-! ## A budget-independent physical exponential-quadratic envelope -/

/-- Extra linear exponent paid when discrete jump count is converted to
physical time through the adapted exit-rate floor. -/
noncomputable def physicalHoldingExponentConstant : ℝ :=
  |Real.log phaseRatePrefactor| + 4 * b

theorem physicalHoldingExponentConstant_nonnegative :
    0 ≤ physicalHoldingExponentConstant := by
  unfold physicalHoldingExponentConstant
  exact add_nonneg (abs_nonneg _)
    (mul_nonneg (by norm_num) b_positive.le)

/-- One model-dependent exponent constant, independent of the record budget
`m`, controls expected physical completion. -/
noncomputable def physicalCompletionQuadraticExponentConstant : ℝ :=
  directCompletionQuadraticExponentConstant + physicalHoldingExponentConstant

theorem physicalCompletionQuadraticExponentConstant_positive :
    0 < physicalCompletionQuadraticExponentConstant := by
  unfold physicalCompletionQuadraticExponentConstant
  exact add_pos_of_pos_of_nonneg
    directCompletionQuadraticExponentConstant_positive
    physicalHoldingExponentConstant_nonnegative

/-- The inverse adapted exit floor costs at most a model-dependent linear
exponential in `m+1`. -/
theorem adaptedRateLower_ofReal_inv_le_exp (m : ℕ) :
    (ENNReal.ofReal (adaptedRateLower m))⁻¹ ≤
      ENNReal.ofReal
        (Real.exp (physicalHoldingExponentConstant * (m + 1 : ℝ))) := by
  have hlower := adaptedRateLower_exp_lower m
  have hofReal : ENNReal.ofReal
        (Real.exp
          (-physicalHoldingExponentConstant * (m + 1 : ℝ))) ≤
      ENNReal.ofReal (adaptedRateLower m) := by
    apply ENNReal.ofReal_le_ofReal
    simpa [physicalHoldingExponentConstant] using hlower
  calc
    (ENNReal.ofReal (adaptedRateLower m))⁻¹ ≤
        (ENNReal.ofReal
          (Real.exp
            (-physicalHoldingExponentConstant * (m + 1 : ℝ))))⁻¹ :=
      ENNReal.inv_le_inv.mpr hofReal
    _ = ENNReal.ofReal
        (Real.exp (physicalHoldingExponentConstant * (m + 1 : ℝ))) := by
      rw [← ENNReal.ofReal_inv_of_pos (Real.exp_pos _)]
      congr 1
      calc
        (Real.exp
          (-physicalHoldingExponentConstant * (m + 1 : ℝ)))⁻¹ =
            Real.exp
              (-(-physicalHoldingExponentConstant * (m + 1 : ℝ))) :=
          (Real.exp_neg
            (-physicalHoldingExponentConstant * (m + 1 : ℝ))).symm
        _ = Real.exp
            (physicalHoldingExponentConstant * (m + 1 : ℝ)) := by
          congr 1
          ring

/-- Formal `exp(O(m^2))` bound for expected physical completion time, with a
single model-dependent constant independent of `m`. -/
theorem directPhysicalCompletionTime_expectation_exp_quadratic_le (m : ℕ) :
    (∫⁻ sample, directPhysicalCompletionTime m sample
        ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) ≤
      ENNReal.ofReal
        (Real.exp
          (physicalCompletionQuadraticExponentConstant *
            (m + 1 : ℝ) ^ 2)) := by
  apply (directPhysicalCompletionTime_expectation_le m).trans
  have hproduct :
      ((directCompletionBlockLength m : ℝ≥0∞) *
          (directCompletionEpsilon m)⁻¹) *
          (ENNReal.ofReal (adaptedRateLower m))⁻¹ ≤
        ENNReal.ofReal
            (Real.exp
              (directCompletionQuadraticExponentConstant *
                (m + 1 : ℝ) ^ 2)) *
          ENNReal.ofReal
            (Real.exp
              (physicalHoldingExponentConstant * (m + 1 : ℝ))) :=
    mul_le_mul (directCompletionCost_exp_quadratic_le m)
      (adaptedRateLower_ofReal_inv_le_exp m) bot_le bot_le
  refine hproduct.trans ?_
  rw [← ENNReal.ofReal_mul (Real.exp_pos _).le, ← Real.exp_add]
  apply ENNReal.ofReal_le_ofReal
  apply Real.exp_le_exp.mpr
  have hu : (1 : ℝ) ≤ (m + 1 : ℝ) := by norm_num
  have hC := directCompletionQuadraticExponentConstant_positive.le
  have hD := physicalHoldingExponentConstant_nonnegative
  have hu_nonnegative : (0 : ℝ) ≤ (m + 1 : ℝ) := by positivity
  have hu_square : (m + 1 : ℝ) ≤ (m + 1 : ℝ) ^ 2 := by
    nlinarith
  have hDscaled : physicalHoldingExponentConstant * (m + 1 : ℝ) ≤
      physicalHoldingExponentConstant * (m + 1 : ℝ) ^ 2 :=
    mul_le_mul_of_nonneg_left hu_square hD
  unfold physicalCompletionQuadraticExponentConstant
  calc
    directCompletionQuadraticExponentConstant * (m + 1 : ℝ) ^ 2 +
        physicalHoldingExponentConstant * (m + 1 : ℝ) ≤
        directCompletionQuadraticExponentConstant * (m + 1 : ℝ) ^ 2 +
          physicalHoldingExponentConstant * (m + 1 : ℝ) ^ 2 :=
      add_le_add le_rfl hDscaled
    _ = (directCompletionQuadraticExponentConstant +
          physicalHoldingExponentConstant) * (m + 1 : ℝ) ^ 2 := by ring

/-! ## Capstone and scope -/

/-- Concrete continuous-time completion package for every fixed star-chain
budget.  The embedded row is the exact direct-jump row; physical time uses
true state exit intensities; completion and nonexplosion are almost sure; and
the expected physical time has one budget-independent exponential-quadratic
envelope. -/
theorem sizeParametricStarChain_continuousTimeCompletion_capstone (m : ℕ) :
    IsProbabilityMeasure
        (seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) ∧
    Measure.map Prod.fst
        (seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) =
      skeletonMeasure (directJointRateSystem m) (canonicalState m 0) ∧
    (∀ (state : CanonicalJointState m)
        (_hactive : ¬ state.history.Terminal) (steps : ℕ)
        (skeletonEvent : Set (ℕ → CanonicalJointState m)),
      MeasurableSet skeletonEvent →
      skeletonEvent ⊆ {path | path steps = state} →
      ∀ holdingEvent : Set ℝ, MeasurableSet holdingEvent →
        seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)
            {sample | sample.1 ∈ skeletonEvent ∧
              activeHoldingReal (directJointRateSystem m) sample steps ∈
                holdingEvent} =
          skeletonMeasure (directJointRateSystem m) (canonicalState m 0)
              skeletonEvent *
            expMeasure (directExitIntensity m state) holdingEvent) ∧
    (∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0),
      Nonexplosive (directJointRateSystem m) sample) ∧
    (∫⁻ sample, directPhysicalCompletionTime m sample
        ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0)) ≤
      ENNReal.ofReal
        (Real.exp
          (physicalCompletionQuadraticExponentConstant *
            (m + 1 : ℝ) ^ 2)) ∧
    (∀ᵐ sample
      ∂seededJumpMeasure (directJointRateSystem m) (canonicalState m 0),
      ∃ clock : ℕ,
        directCompletionClock m sample.1 = (clock : ℕ∞) ∧
        directPhysicalCompletionTime m sample < ∞ ∧
        stateAt (directJointRateSystem m) sample
            (directPhysicalCompletionTime m sample) = sample.1 clock ∧
        (sample.1 clock).history.Terminal ∧
        preCoupling (jointLaw m)
            (stateAt (directJointRateSystem m) sample
              (directPhysicalCompletionTime m sample)) = actualField m m ∧
        selectUniqueHot
            (preCoupling (jointLaw m)
              (stateAt (directJointRateSystem m) sample
                (directPhysicalCompletionTime m sample))) = none) := by
  refine ⟨directSeededJumpMeasure_isProbability m,
    directSeededJumpMeasure_map_skeleton m, ?_,
    directPhysical_nonexplosive_ae m,
    directPhysicalCompletionTime_expectation_exp_quadratic_le m, ?_⟩
  · intro state hactive steps skeletonEvent hskeleton hcoordinate
      holdingEvent hholding
    exact directActiveHolding_rectangle_factorization state hactive steps
      hskeleton hcoordinate hholding
  exact (directPhysicalCompletion_terminal_recovery_ae m).mono
    fun _sample recovery ↦ by
      rcases recovery with
        ⟨clock, hclock, hfinite, _harrival, hstate, hterminal,
          hdecode, hselector⟩
      exact ⟨clock, hclock, hfinite, hstate, hterminal, hdecode, hselector⟩

def node_sizeParametricStarChain_continuousTimeCompletion_capstone : NodeMeta :=
  { decl := ``sizeParametricStarChain_continuousTimeCompletion_capstone
    rung := 0
    kind := .proven
    root := .unrooted
    title := "DIRECT CONTINUOUS-TIME COMPLETION FOR EVERY FIXED STAR-CHAIN BUDGET: true pushed exit rates give conditional exponential holds, almost-sure nonexplosion and finite terminal recovery, with an explicit budget-independent exp-quadratic physical-time envelope"
    paper := "OSCILLATORY_SYSTEM_REALIZATION Phase45 continuous-time frontier" }

def sizeParametricStarChainContinuousTimeCompletionScope : String :=
  "for every fixed record budget m, the normalized direct pushed-rate skeleton is paired with independent Exp(1) seeds and active holds scaled by the true state exit intensity; the exact conditional holding law is stated by measurable skeleton/holding rectangles; stopped states have infinite holds, never Exp(0); the direct clock is nonexplosive almost surely; physical completion is the measurable sum over n<N only, equals arrival_N, is finite almost surely, and its real-time state is the terminal Phase42 actual-field recovery with selector none; the expectation is at most directBlockLength*directEpsilon^-1*adaptedRateLower^-1 and also exp(C_phys*(m+1)^2) for one model-dependent C_phys independent of m; m=0 has N=T=0 almost surely; no proposal-epoch interpretation, active self-padding, cadlag theorem, semigroup, generator-domain, strong-Markov property, cross-budget projectivity, continuum/process limit, runtime-conformance, or receipt claim"

end

end SizeParametricStarChainJointAdaptiveProcessContinuousTimeCompletion
end Foundation.Rung0

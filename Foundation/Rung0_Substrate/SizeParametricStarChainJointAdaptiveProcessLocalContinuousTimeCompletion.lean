/-
Rung 0 -- polynomial physical completion for the phase-local direct
size-parametric star-chain jump process.

The discrete completion clock counts genuine direct jumps.  Physical
completion is the stopped sum of holding times with indices strictly below
that clock.  In particular, the infinite hold at the first terminal state is
not multiplied by a zero indicator and never enters the completion sum.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock

namespace Foundation.Rung0

open Foundation.Meta Filter MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Topology

namespace SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion

open FiniteRecordBudgetAdaptiveProcess
open FiniteBlockAbsorption
open FinitePushedRateJumpProcess
open FinitePushedRateJumpProcessClock
open SizeParametricStarChainCLRWitness
open SizeParametricStarChainJointAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics
open SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption

noncomputable section

/-! ## The genuine direct-jump completion clock -/

/-- First terminal coordinate of the genuine direct-jump skeleton. -/
noncomputable def localDirectCompletionClock (m : ℕ)
    (skeleton : ℕ → LocalJointState m) : ℕ∞ :=
  hittingAfter (fun steps path ↦ path steps)
    {state | state.history.Terminal} 0 skeleton

theorem localDirectCompletionClock_eq_completionClock (m : ℕ)
    (skeleton : ℕ → LocalJointState m) :
    localDirectCompletionClock m skeleton = completionClock skeleton := rfl

/-- The local direct completion clock is a measurable extended-natural random
variable on skeleton space. -/
theorem measurable_localDirectCompletionClock (m : ℕ) : Measurable
    (localDirectCompletionClock m : (ℕ → LocalJointState m) → ℕ∞) := by
  let filtration : Filtration ℕ
      (inferInstance : MeasurableSpace (ℕ → LocalJointState m)) :=
    Filtration.const ℕ
      (inferInstance : MeasurableSpace (ℕ → LocalJointState m)) le_rfl
  have hadapted : Adapted filtration
      (fun steps (skeleton : ℕ → LocalJointState m) ↦ skeleton steps) := by
    intro steps
    exact measurable_pi_apply steps
  have hterminal : MeasurableSet
      {state : LocalJointState m | state.history.Terminal} :=
    MeasurableSet.of_discrete
  have hstopping := hadapted.isStoppingTime_hittingAfter (n := 0) hterminal
  rw [ENat.measurable_iff]
  intro steps
  change MeasurableSet
    {skeleton : ℕ → LocalJointState m |
      localDirectCompletionClock m skeleton = (steps : ℕ∞)}
  have heq := hstopping.measurableSet_eq steps
  have hambient := filtration.le steps _ heq
  convert hambient using 1

/-- Coercion of the completion clock to `ENNReal` remains measurable. -/
theorem measurable_localDirectCompletionClock_toENNReal (m : ℕ) : Measurable
    (fun skeleton : ℕ → LocalJointState m ↦
      (localDirectCompletionClock m skeleton : ℝ≥0∞)) :=
  (Measurable.of_discrete : Measurable (fun clock : ℕ∞ ↦
      (clock : ℝ≥0∞))).comp (measurable_localDirectCompletionClock m)

/-- Every coordinate strictly before the first terminal coordinate is
active.  No support or almost-sure premise is needed. -/
theorem localDirectCompletionClock_lt_implies_active {m steps : ℕ}
    {skeleton : ℕ → LocalJointState m}
    (hclock : (steps : ℕ∞) < localDirectCompletionClock m skeleton) :
    ¬ (skeleton steps).history.Terminal := by
  intro hterminal
  exact notMem_of_lt_hittingAfter hclock (Nat.zero_le steps) hterminal

/-! ## Exact tail counting -/

/-- One tail-count unit for the event that the named jump occurs before
completion. -/
noncomputable def localDirectCompletionIndicator (m steps : ℕ)
    (skeleton : ℕ → LocalJointState m) : ℝ≥0∞ := by
  classical
  exact if (steps : ℕ∞) < localDirectCompletionClock m skeleton then 1 else 0

theorem measurable_localDirectCompletionIndicator (m steps : ℕ) : Measurable
    (localDirectCompletionIndicator m steps) := by
  classical
  unfold localDirectCompletionIndicator
  have hevent : MeasurableSet
      {skeleton : ℕ → LocalJointState m |
        (steps : ℕ∞) < localDirectCompletionClock m skeleton} :=
    (MeasurableSet.of_discrete : MeasurableSet
      {clock : ℕ∞ | (steps : ℕ∞) < clock}).preimage
        (measurable_localDirectCompletionClock m)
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

/-- Pointwise exact tail-sum identity for the local direct completion clock. -/
theorem localDirectCompletionClock_toENNReal_eq_tsum (m : ℕ)
    (skeleton : ℕ → LocalJointState m) :
    (localDirectCompletionClock m skeleton : ℝ≥0∞) =
      ∑' steps : ℕ, localDirectCompletionIndicator m steps skeleton := by
  simpa [localDirectCompletionIndicator] using
    enat_toENNReal_eq_tsum_lt (localDirectCompletionClock m skeleton)

/-- Exact layer-cake identity for the discrete local direct completion clock. -/
theorem localDirectCompletionClock_lintegral_eq_tailSum (m : ℕ)
    (initial : LocalJointState m) :
    (∫⁻ skeleton,
        (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) initial) =
      ∑' steps : ℕ,
        skeletonMeasure (localDirectJointRateSystem m) initial
          {skeleton | (steps : ℕ∞) < localDirectCompletionClock m skeleton} := by
  classical
  calc
    (∫⁻ skeleton,
        (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) initial) =
        ∫⁻ skeleton, ∑' steps : ℕ,
          localDirectCompletionIndicator m steps skeleton
            ∂skeletonMeasure (localDirectJointRateSystem m) initial := by
      apply lintegral_congr
      intro skeleton
      exact localDirectCompletionClock_toENNReal_eq_tsum m skeleton
    _ = ∑' steps : ℕ,
        ∫⁻ skeleton, localDirectCompletionIndicator m steps skeleton
          ∂skeletonMeasure (localDirectJointRateSystem m) initial :=
      lintegral_tsum fun steps ↦
        (measurable_localDirectCompletionIndicator m steps).aemeasurable
    _ = ∑' steps : ℕ,
        skeletonMeasure (localDirectJointRateSystem m) initial
          {skeleton | (steps : ℕ∞) < localDirectCompletionClock m skeleton} := by
      congr 1
      funext steps
      have hset : MeasurableSet
          {skeleton : ℕ → LocalJointState m |
            (steps : ℕ∞) < localDirectCompletionClock m skeleton} :=
        (MeasurableSet.of_discrete : MeasurableSet
          {clock : ℕ∞ | (steps : ℕ∞) < clock}).preimage
            (measurable_localDirectCompletionClock m)
      have hindicator : localDirectCompletionIndicator m steps =
          {skeleton : ℕ → LocalJointState m |
            (steps : ℕ∞) < localDirectCompletionClock m skeleton}.indicator 1 := by
        funext skeleton
        by_cases hclock : (steps : ℕ∞) < localDirectCompletionClock m skeleton <;>
          simp [localDirectCompletionIndicator, hclock]
      rw [hindicator, lintegral_indicator_one hset]

/-- The true completion-clock expectation is bounded by the independently
iterated nonterminal occupation tail. -/
theorem localDirectCompletionClock_lintegral_le_expectedClockTail (m : ℕ)
    (initial : LocalJointState m) :
    (∫⁻ skeleton,
        (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) initial) ≤
      Certificate.expectedClockTail (row := localDirectJumpRow m)
        (Terminal := fun state : LocalJointState m ↦
          state.history.Terminal) initial := by
  rw [localDirectCompletionClock_lintegral_eq_tailSum]
  unfold Certificate.expectedClockTail
  exact ENNReal.tsum_le_tsum fun steps ↦ by
    calc
      skeletonMeasure (localDirectJointRateSystem m) initial
          {skeleton | (steps : ℕ∞) < localDirectCompletionClock m skeleton} ≤
          skeletonMeasure (localDirectJointRateSystem m) initial
            {skeleton | ¬ (skeleton steps).history.Terminal} :=
        measure_mono (fun _skeleton hclock ↦
          localDirectCompletionClock_lt_implies_active hclock)
      _ = predicateMass
          (fun state : LocalJointState m ↦ ¬ state.history.Terminal)
          (iteratePMF (localDirectJumpRow m) initial steps) :=
        skeleton_nonstopped_coordinate_exact
          (localDirectJointRateSystem m) initial steps

/-! ## Physical completion excludes the terminal infinite hold -/

/-- The `steps`th physical completion summand.  The branch is an `if`, not
indicator multiplication, so the terminal `infinity` is never evaluated in
the stopped-out branch. -/
noncomputable def localDirectPhysicalCompletionSummand (m steps : ℕ)
    (sample : SeededJumpSample (LocalJointState m)) : ℝ≥0∞ := by
  classical
  exact if (steps : ℕ∞) < localDirectCompletionClock m sample.1 then
    physicalHolding (localDirectJointRateSystem m) sample steps else 0

/-- Physical time at which the first terminal direct-jump state is reached. -/
noncomputable def localDirectPhysicalCompletionTime (m : ℕ)
    (sample : SeededJumpSample (LocalJointState m)) : ℝ≥0∞ :=
  ∑' steps : ℕ, localDirectPhysicalCompletionSummand m steps sample

theorem measurable_localDirectPhysicalCompletionSummand (m steps : ℕ) :
    Measurable (localDirectPhysicalCompletionSummand m steps) := by
  classical
  unfold localDirectPhysicalCompletionSummand
  have hevent : MeasurableSet
      {sample : SeededJumpSample (LocalJointState m) |
        (steps : ℕ∞) < localDirectCompletionClock m sample.1} :=
    ((MeasurableSet.of_discrete : MeasurableSet
      {clock : ℕ∞ | (steps : ℕ∞) < clock}).preimage
        (measurable_localDirectCompletionClock m)).preimage measurable_fst
  exact Measurable.ite hevent
    (measurable_physicalHolding (localDirectJointRateSystem m) steps)
    measurable_const

theorem measurable_localDirectPhysicalCompletionTime (m : ℕ) :
    Measurable (localDirectPhysicalCompletionTime m) := by
  unfold localDirectPhysicalCompletionTime
  exact Measurable.tsum fun steps ↦
    measurable_localDirectPhysicalCompletionSummand m steps

/-! ## Tonelli factorization of the independent unit seeds -/

/-- Nonnegative magnitude of one latent unit-exponential seed. -/
def localDirectSeedMagnitude (steps : ℕ) (seeds : ℕ → ℝ) : ℝ≥0∞ :=
  ENNReal.ofReal (max (seeds steps) 0)

theorem measurable_localDirectSeedMagnitude (steps : ℕ) :
    Measurable (localDirectSeedMagnitude steps) := by
  unfold localDirectSeedMagnitude
  fun_prop

/-- Every seed coordinate has ENNReal mean one. -/
theorem localDirectSeedMagnitude_lintegral_eq_one (steps : ℕ) :
    ∫⁻ seeds, localDirectSeedMagnitude steps seeds ∂seedSequenceMeasure = 1 := by
  calc
    (∫⁻ seeds, localDirectSeedMagnitude steps seeds ∂seedSequenceMeasure) =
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
noncomputable def localDirectSeedWorkSummand (m steps : ℕ)
    (sample : SeededJumpSample (LocalJointState m)) : ℝ≥0∞ :=
  localDirectCompletionIndicator m steps sample.1 *
    localDirectSeedMagnitude steps sample.2

theorem measurable_localDirectSeedWorkSummand (m steps : ℕ) :
    Measurable (localDirectSeedWorkSummand m steps) := by
  unfold localDirectSeedWorkSummand
  exact ((measurable_localDirectCompletionIndicator m steps).comp
      measurable_fst).mul
    ((measurable_localDirectSeedMagnitude steps).comp measurable_snd)

/-- Independent seed work accumulated strictly before completion. -/
noncomputable def localDirectSeedWork (m : ℕ)
    (sample : SeededJumpSample (LocalJointState m)) : ℝ≥0∞ :=
  ∑' steps : ℕ, localDirectSeedWorkSummand m steps sample

theorem measurable_localDirectSeedWork (m : ℕ) :
    Measurable (localDirectSeedWork m) := by
  unfold localDirectSeedWork
  exact Measurable.tsum fun steps ↦ measurable_localDirectSeedWorkSummand m steps

/-- Tonelli and product independence reduce one seed-work coordinate to its
skeleton tail indicator. -/
theorem lintegral_localDirectSeedWorkSummand (m steps : ℕ)
    (initial : LocalJointState m) :
    (∫⁻ sample, localDirectSeedWorkSummand m steps sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) initial) =
      ∫⁻ skeleton, localDirectCompletionIndicator m steps skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m) initial := by
  unfold localDirectSeedWorkSummand seededJumpMeasure
  rw [lintegral_prod_mul
    (measurable_localDirectCompletionIndicator m steps).aemeasurable
    (measurable_localDirectSeedMagnitude steps).aemeasurable,
    localDirectSeedMagnitude_lintegral_eq_one, mul_one]

/-- The independent seed work has exactly the same expectation as the
discrete completion clock.  This is a Tonelli/product calculation, not a
Wald lemma. -/
theorem localDirectSeedWork_lintegral_eq_completionClock (m : ℕ)
    (initial : LocalJointState m) :
    (∫⁻ sample, localDirectSeedWork m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) initial) =
      ∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m) initial := by
  calc
    (∫⁻ sample, localDirectSeedWork m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) initial) =
        ∑' steps : ℕ,
          ∫⁻ sample, localDirectSeedWorkSummand m steps sample
            ∂seededJumpMeasure (localDirectJointRateSystem m) initial := by
      unfold localDirectSeedWork
      exact lintegral_tsum fun steps ↦
        (measurable_localDirectSeedWorkSummand m steps).aemeasurable
    _ = ∑' steps : ℕ,
        ∫⁻ skeleton, localDirectCompletionIndicator m steps skeleton
          ∂skeletonMeasure (localDirectJointRateSystem m) initial := by
      congr 1
      funext steps
      exact lintegral_localDirectSeedWorkSummand m steps initial
    _ = ∫⁻ skeleton, ∑' steps : ℕ,
        localDirectCompletionIndicator m steps skeleton
          ∂skeletonMeasure (localDirectJointRateSystem m) initial := by
      symm
      exact lintegral_tsum fun steps ↦
        (measurable_localDirectCompletionIndicator m steps).aemeasurable
    _ = ∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m) initial := by
      apply lintegral_congr
      intro skeleton
      exact (localDirectCompletionClock_toENNReal_eq_tsum m skeleton).symm

/-! ## Physical-time domination by the full active exit floor -/

/-- Uniform lower bound on the *whole* active exit intensity.  The linear
factor is the number of genuine one-coordinate cyclic neighbors; this is
strictly stronger than a one-edge rate floor and is what removes one power of
`m+1` when sampled jumps are converted to physical time. -/
noncomputable def localDirectActiveExitFloor (m : ℕ) : ℝ :=
  4 * (m + 1 : ℝ) * localDirectRateLower

theorem localDirectActiveExitFloor_positive (m : ℕ) :
    0 < localDirectActiveExitFloor m := by
  unfold localDirectActiveExitFloor
  exact mul_pos (mul_pos (by norm_num) (by positivity))
    localDirectRateLower_positive

theorem localDirectActiveExitFloor_le_exitIntensity {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    localDirectActiveExitFloor m ≤ localDirectExitIntensity m state := by
  exact localDirectExitIntensity_lower hadapted hactive

/-- On an adapted skeleton, every strict-precompletion physical hold is at
most its unit seed divided by the full linear active exit floor. -/
theorem localDirectPhysicalCompletionSummand_le_seedWork {m steps : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hadapted : ∀ n, LocalActualFieldAdapted m (sample.1 n)) :
    localDirectPhysicalCompletionSummand m steps sample ≤
      localDirectSeedWorkSummand m steps sample *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ := by
  classical
  by_cases hclock : (steps : ℕ∞) < localDirectCompletionClock m sample.1
  · have hactive : ¬ (sample.1 steps).history.Terminal :=
      localDirectCompletionClock_lt_implies_active hclock
    have hrate : localDirectActiveExitFloor m ≤
        localDirectExitIntensity m (sample.1 steps) :=
      localDirectActiveExitFloor_le_exitIntensity (hadapted steps) hactive
    rw [localDirectPhysicalCompletionSummand, if_pos hclock,
      physicalHolding_active (localDirectJointRateSystem m) sample steps hactive,
      localDirectSeedWorkSummand, localDirectCompletionIndicator, if_pos hclock, one_mul]
    have hdiv : max (sample.2 steps) 0 /
        localDirectExitIntensity m (sample.1 steps) ≤
        max (sample.2 steps) 0 / localDirectActiveExitFloor m :=
      div_le_div_of_nonneg_left (le_max_right _ _)
        (localDirectActiveExitFloor_positive m) hrate
    calc
      ENNReal.ofReal
          (max (sample.2 steps) 0 /
            localDirectExitIntensity m (sample.1 steps)) ≤
          ENNReal.ofReal
            (max (sample.2 steps) 0 / localDirectActiveExitFloor m) :=
        ENNReal.ofReal_le_ofReal hdiv
      _ = localDirectSeedMagnitude steps sample.2 *
          (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ := by
        rw [ENNReal.ofReal_div_of_pos (localDirectActiveExitFloor_positive m)]
        rfl
  · simp [localDirectPhysicalCompletionSummand, localDirectSeedWorkSummand,
      localDirectCompletionIndicator, hclock]

/-- Pointwise stopped-sum domination on an adapted skeleton. -/
theorem localDirectPhysicalCompletionTime_le_seedWork {m : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hadapted : ∀ n, LocalActualFieldAdapted m (sample.1 n)) :
    localDirectPhysicalCompletionTime m sample ≤
      localDirectSeedWork m sample *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ := by
  unfold localDirectPhysicalCompletionTime localDirectSeedWork
  calc
    (∑' steps : ℕ, localDirectPhysicalCompletionSummand m steps sample) ≤
        ∑' steps : ℕ, localDirectSeedWorkSummand m steps sample *
          (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ :=
      ENNReal.tsum_le_tsum fun steps ↦
        localDirectPhysicalCompletionSummand_le_seedWork sample hadapted
    _ = (∑' steps : ℕ, localDirectSeedWorkSummand m steps sample) *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ :=
      ENNReal.tsum_mul_right

/-- Any almost-sure adaptedness theorem on the skeleton lifts through the
exact skeleton marginal of the seeded product law. -/
theorem localDirectPhysicalCompletionTime_le_seedWork_ae {m : ℕ}
    (initial : LocalJointState m)
    (hadapted : ∀ᵐ skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m) initial,
          ∀ n, LocalActualFieldAdapted m (skeleton n)) :
    ∀ᵐ sample ∂seededJumpMeasure (localDirectJointRateSystem m) initial,
      localDirectPhysicalCompletionTime m sample ≤
        localDirectSeedWork m sample *
          (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ := by
  have hadaptedMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (localDirectJointRateSystem m) initial),
        ∀ n, LocalActualFieldAdapted m (skeleton n) := by
    rw [seededJumpMeasure_map_skeleton]
    exact hadapted
  exact (ae_of_ae_map measurable_fst.aemeasurable hadaptedMap).mono
    fun sample hsample ↦
      localDirectPhysicalCompletionTime_le_seedWork sample hsample

/-- Expected physical completion is at most expected genuine jump count
divided by the full active exit floor. -/
theorem localDirectPhysicalCompletionTime_lintegral_le_completionClock {m : ℕ}
    (initial : LocalJointState m)
    (hadapted : ∀ᵐ skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m) initial,
          ∀ n, LocalActualFieldAdapted m (skeleton n)) :
    (∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) initial) ≤
      (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) initial) *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ := by
  calc
    (∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) initial) ≤
        ∫⁻ sample, localDirectSeedWork m sample *
          (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹
            ∂seededJumpMeasure (localDirectJointRateSystem m) initial :=
      lintegral_mono_ae
        (localDirectPhysicalCompletionTime_le_seedWork_ae initial hadapted)
    _ = (∫⁻ sample, localDirectSeedWork m sample
          ∂seededJumpMeasure (localDirectJointRateSystem m) initial) *
          (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ :=
      lintegral_mul_const _ (measurable_localDirectSeedWork m)
    _ = (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) initial) *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ := by
      rw [localDirectSeedWork_lintegral_eq_completionClock]

/-- Certificate-ready form of the expected physical completion bound. -/
theorem localDirectPhysicalCompletionTime_lintegral_le_expectedClockTail {m : ℕ}
    (initial : LocalJointState m)
    (hadapted : ∀ᵐ skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m) initial,
          ∀ n, LocalActualFieldAdapted m (skeleton n)) :
    (∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) initial) ≤
      Certificate.expectedClockTail (row := localDirectJumpRow m)
          (Terminal := fun state : LocalJointState m ↦
            state.history.Terminal) initial *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ :=
  (localDirectPhysicalCompletionTime_lintegral_le_completionClock initial
    hadapted).trans
      (mul_le_mul_left
        (localDirectCompletionClock_lintegral_le_expectedClockTail m initial) _)

/-! ## Arrival semantics at the stopped boundary -/

/-- When the first terminal coordinate is the finite natural `clock`, the
stopped physical sum is exactly the ordinary arrival time of that
coordinate. -/
theorem localDirectPhysicalCompletionTime_eq_arrival_of_clock_eq {m clock : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hclock : localDirectCompletionClock m sample.1 = (clock : ℕ∞)) :
    localDirectPhysicalCompletionTime m sample =
      physicalArrival (localDirectJointRateSystem m) sample clock := by
  unfold localDirectPhysicalCompletionTime physicalArrival
  rw [tsum_eq_sum (s := Finset.range clock)]
  · apply Finset.sum_congr rfl
    intro steps hsteps
    unfold localDirectPhysicalCompletionSummand
    rw [if_pos]
    rw [hclock]
    exact_mod_cast Finset.mem_range.mp hsteps
  · intro steps hsteps
    unfold localDirectPhysicalCompletionSummand
    rw [if_neg]
    intro hbefore
    apply hsteps
    rw [hclock] at hbefore
    exact Finset.mem_range.mpr (by exact_mod_cast hbefore)

/-- A finite first-hitting clock really names a terminal skeleton
coordinate. -/
theorem localDirectCompletionState_terminal {m : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hfinite : localDirectCompletionClock m sample.1 ≠ ⊤) :
    (sample.1 (localDirectCompletionClock m sample.1).untopA).history.Terminal := by
  unfold localDirectCompletionClock at hfinite ⊢
  exact hittingAfter_mem_set_of_ne_top hfinite

/-- The first terminal coordinate holds forever. -/
theorem localDirectCompletionTerminal_hold {m : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hfinite : localDirectCompletionClock m sample.1 ≠ ⊤) :
    physicalHolding (localDirectJointRateSystem m) sample
        (localDirectCompletionClock m sample.1).untopA = ∞ :=
  physicalHolding_stopped (localDirectJointRateSystem m) sample _
    (localDirectCompletionState_terminal sample hfinite)

/-- The infinite terminal hold first enters the next arrival, which is
therefore infinite.  It is absent from physical completion itself. -/
theorem localDirectArrival_after_completion_eq_top {m : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hfinite : localDirectCompletionClock m sample.1 ≠ ⊤) :
    physicalArrival (localDirectJointRateSystem m) sample
        ((localDirectCompletionClock m sample.1).untopA + 1) = ∞ := by
  rw [physicalArrival_succ,
    localDirectCompletionTerminal_hold sample hfinite, add_top]

/-- On the finite-completion event, physical completion is the arrival time
of the first terminal skeleton coordinate. -/
theorem localDirectPhysicalCompletionTime_eq_arrival_of_ne_top {m : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hfinite : localDirectCompletionClock m sample.1 ≠ ⊤) :
    localDirectPhysicalCompletionTime m sample =
      physicalArrival (localDirectJointRateSystem m) sample
        (WithTop.untop (localDirectCompletionClock m sample.1) hfinite) := by
  apply localDirectPhysicalCompletionTime_eq_arrival_of_clock_eq sample
  exact (WithTop.coe_untop _ hfinite).symm

/-! ## The embedded skeleton is recovered at its physical arrivals -/

/-- Physical arrivals are monotone for every raw seeded sample. -/
theorem localDirectPhysicalArrival_mono {m : ℕ}
    (sample : SeededJumpSample (LocalJointState m)) :
    Monotone (physicalArrival (localDirectJointRateSystem m) sample) := by
  intro first second hfirst
  unfold physicalArrival
  exact Finset.sum_le_sum_of_subset_of_nonneg
    (Finset.range_mono hfirst) (fun _ _ _ ↦ bot_le)

/-- On a strictly precompletion coordinate with a positive seed, the current
physical hold is strictly positive. -/
theorem localDirectPhysicalHolding_pos_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hbefore : (steps : ℕ∞) < localDirectCompletionClock m sample.1)
    (hseed : 0 < sample.2 steps) :
    0 < physicalHolding (localDirectJointRateSystem m) sample steps := by
  have hactive : ¬ (sample.1 steps).history.Terminal :=
    localDirectCompletionClock_lt_implies_active hbefore
  rw [physicalHolding_active (localDirectJointRateSystem m) sample steps hactive]
  apply ENNReal.ofReal_pos.mpr
  apply div_pos
  · exact hseed.trans_le (le_max_left _ _)
  · exact (localDirectJointRateSystem m).exitIntensity_positive hactive

/-- Every strictly precompletion arrival is finite. -/
theorem localDirectPhysicalArrival_ne_top_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hbefore : (steps : ℕ∞) < localDirectCompletionClock m sample.1) :
    physicalArrival (localDirectJointRateSystem m) sample steps ≠ ∞ := by
  unfold physicalArrival
  apply ENNReal.sum_ne_top.mpr
  intro earlier hearlier
  have hearlier_lt : earlier < steps := Finset.mem_range.mp hearlier
  have hearlier_le : (earlier : ℕ∞) ≤ (steps : ℕ∞) := by
    exact_mod_cast hearlier_lt.le
  have hactive : ¬ (sample.1 earlier).history.Terminal :=
    localDirectCompletionClock_lt_implies_active (hearlier_le.trans_lt hbefore)
  rw [physicalHolding_active
    (localDirectJointRateSystem m) sample earlier hactive]
  exact ENNReal.ofReal_ne_top

/-- With positive seeds, the elapsed-count search recovers every skeleton
index strictly before completion at its exact physical arrival. -/
theorem elapsedCount_physicalArrival_eq_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hseeds : ∀ n, 0 < sample.2 n)
    (hbefore : (steps : ℕ∞) < localDirectCompletionClock m sample.1) :
    elapsedCount (localDirectJointRateSystem m) sample
      (physicalArrival (localDirectJointRateSystem m) sample steps) = steps := by
  classical
  let time := physicalArrival (localDirectJointRateSystem m) sample steps
  have hholding : 0 <
      physicalHolding (localDirectJointRateSystem m) sample steps :=
    localDirectPhysicalHolding_pos_of_before_completion sample hbefore
      (hseeds steps)
  have harrivalFinite : time ≠ ∞ :=
    localDirectPhysicalArrival_ne_top_of_before_completion sample hbefore
  have hcross : crosses (localDirectJointRateSystem m) sample time steps := by
    unfold crosses time
    rw [physicalArrival_succ]
    exact ENNReal.lt_add_right harrivalFinite hholding.ne'
  unfold elapsedCount
  apply (Nat.find_eq_iff
    (crossingSearch_exists (localDirectJointRateSystem m) sample time)).mpr
  refine ⟨Or.inl hcross, ?_⟩
  intro earlier hearlier hpredicate
  rcases hpredicate with hearlierCross | ⟨_hearlierZero, hnoCrossing⟩
  · have hmono : physicalArrival (localDirectJointRateSystem m) sample
        (earlier + 1) ≤ time := by
      exact localDirectPhysicalArrival_mono sample
        (Nat.succ_le_iff.mpr hearlier)
    exact (not_lt_of_ge hmono) hearlierCross
  · exact hnoCrossing ⟨steps, hcross⟩

/-- Pathwise skeleton-at-arrivals identity on positive seeds, up to but not
including the first terminal coordinate. -/
theorem stateAt_physicalArrival_eq_of_before_completion {m steps : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hseeds : ∀ n, 0 < sample.2 n)
    (hbefore : (steps : ℕ∞) < localDirectCompletionClock m sample.1) :
    stateAt (localDirectJointRateSystem m) sample
        (physicalArrival (localDirectJointRateSystem m) sample steps) =
      sample.1 steps := by
  unfold stateAt
  rw [elapsedCount_physicalArrival_eq_of_before_completion
    sample hseeds hbefore]

/-- All embedded direct-jump coordinates strictly before completion are
recovered by the real-time observable at their arrival times almost surely. -/
theorem stateAt_physicalArrival_eq_ae (m : ℕ)
    (initial : LocalJointState m) :
    ∀ᵐ sample ∂seededJumpMeasure (localDirectJointRateSystem m) initial,
      ∀ steps : ℕ, (steps : ℕ∞) < localDirectCompletionClock m sample.1 →
        stateAt (localDirectJointRateSystem m) sample
            (physicalArrival (localDirectJointRateSystem m) sample steps) =
          sample.1 steps := by
  have hpositive : ∀ᵐ seeds ∂seedSequenceMeasure,
      ∀ n, 0 < seeds n :=
    InfiniteClockedMarkovProcess.waitCoordinates_positive_ae 1 zero_lt_one
  have hpositiveMap : ∀ᵐ seeds
      ∂Measure.map Prod.snd
        (seededJumpMeasure (localDirectJointRateSystem m) initial),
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
theorem localDirectPhysicalArrival_ne_top_of_clock_eq {m clock : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hclock : localDirectCompletionClock m sample.1 = (clock : ℕ∞)) :
    physicalArrival (localDirectJointRateSystem m) sample clock ≠ ∞ := by
  unfold physicalArrival
  apply ENNReal.sum_ne_top.mpr
  intro steps hsteps
  have hlt : steps < clock := Finset.mem_range.mp hsteps
  have hbefore : (steps : ℕ∞) < localDirectCompletionClock m sample.1 := by
    rw [hclock]
    exact_mod_cast hlt
  have hactive : ¬ (sample.1 steps).history.Terminal :=
    localDirectCompletionClock_lt_implies_active hbefore
  rw [physicalHolding_active
    (localDirectJointRateSystem m) sample steps hactive]
  exact ENNReal.ofReal_ne_top

/-- The natural coordinate named by a finite completion clock is terminal. -/
theorem localDirectCompletionState_terminal_of_clock_eq {m clock : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hclock : localDirectCompletionClock m sample.1 = (clock : ℕ∞)) :
    (sample.1 clock).history.Terminal := by
  have hfinite : localDirectCompletionClock m sample.1 ≠ ⊤ := by
    rw [hclock]
    exact WithTop.coe_ne_top
  have hterminal := localDirectCompletionState_terminal sample hfinite
  simpa [hclock] using hterminal

/-- At a finite first-terminal arrival, the elapsed-count search returns the
terminal skeleton coordinate itself.  Earlier arrivals cannot cross it, and
the terminal infinite hold makes the named crossing strict. -/
theorem elapsedCount_localDirectPhysicalCompletionTime_eq {m clock : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hclock : localDirectCompletionClock m sample.1 = (clock : ℕ∞)) :
    elapsedCount (localDirectJointRateSystem m) sample
      (localDirectPhysicalCompletionTime m sample) = clock := by
  classical
  have htime : localDirectPhysicalCompletionTime m sample =
      physicalArrival (localDirectJointRateSystem m) sample clock :=
    localDirectPhysicalCompletionTime_eq_arrival_of_clock_eq sample hclock
  have hterminal : (sample.1 clock).history.Terminal :=
    localDirectCompletionState_terminal_of_clock_eq sample hclock
  have hhold : physicalHolding (localDirectJointRateSystem m) sample clock = ∞ :=
    physicalHolding_stopped (localDirectJointRateSystem m) sample clock hterminal
  have harrivalFinite :
      physicalArrival (localDirectJointRateSystem m) sample clock ≠ ∞ :=
    localDirectPhysicalArrival_ne_top_of_clock_eq sample hclock
  have hcross : crosses (localDirectJointRateSystem m) sample
      (localDirectPhysicalCompletionTime m sample) clock := by
    unfold crosses
    rw [htime, physicalArrival_succ, hhold, add_top]
    exact harrivalFinite.lt_top
  unfold elapsedCount
  apply (Nat.find_eq_iff
    (crossingSearch_exists (localDirectJointRateSystem m) sample
      (localDirectPhysicalCompletionTime m sample))).mpr
  refine ⟨Or.inl hcross, ?_⟩
  intro earlier hearlier hpredicate
  rcases hpredicate with hearlierCross | ⟨_hearlierZero, hnoCrossing⟩
  · have hmono : physicalArrival (localDirectJointRateSystem m) sample
        (earlier + 1) ≤ localDirectPhysicalCompletionTime m sample := by
      rw [htime]
      exact localDirectPhysicalArrival_mono sample
        (Nat.succ_le_iff.mpr hearlier)
    exact (not_lt_of_ge hmono) hearlierCross
  · exact hnoCrossing ⟨clock, hcross⟩

/-- The totalized real-time observable is exactly the terminal skeleton state
at physical completion. -/
theorem stateAt_localDirectPhysicalCompletionTime_eq {m clock : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hclock : localDirectCompletionClock m sample.1 = (clock : ℕ∞)) :
    stateAt (localDirectJointRateSystem m) sample
        (localDirectPhysicalCompletionTime m sample) = sample.1 clock := by
  unfold stateAt
  rw [elapsedCount_localDirectPhysicalCompletionTime_eq sample hclock]

/-- Consequently the state observed at a finite physical completion time is
terminal. -/
theorem stateAt_localDirectPhysicalCompletionTime_terminal {m clock : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hclock : localDirectCompletionClock m sample.1 = (clock : ℕ∞)) :
    (stateAt (localDirectJointRateSystem m) sample
      (localDirectPhysicalCompletionTime m sample)).history.Terminal := by
  rw [stateAt_localDirectPhysicalCompletionTime_eq sample hclock]
  exact localDirectCompletionState_terminal_of_clock_eq sample hclock

/-! ## The zero-budget boundary -/

/-- Under any local direct skeleton law, coordinate zero is the supplied initial
state almost surely. -/
theorem localDirectSkeleton_zero_eq_initial_ae {m : ℕ}
    (initial : LocalJointState m) :
    ∀ᵐ skeleton ∂skeletonMeasure (localDirectJointRateSystem m) initial,
      skeleton 0 = initial := by
  let event : Set (ℕ → LocalJointState m) :=
    {skeleton | skeleton 0 = initial}
  have hevent : MeasurableSet event := by
    exact (MeasurableSet.singleton initial).preimage (measurable_pi_apply 0)
  apply (mem_ae_iff_prob_eq_one hevent).mpr
  have hmap := skeletonMeasure_map_zero (localDirectJointRateSystem m) initial
  have hvalue := congrArg
    (fun measure : Measure (LocalJointState m) ↦ measure {initial}) hmap
  rw [Measure.map_apply (measurable_pi_apply 0)
    (MeasurableSet.singleton initial)] at hvalue
  have heventEq : event =
      (fun skeleton : ℕ → LocalJointState m ↦ skeleton 0) ⁻¹'
        {initial} := by
    ext skeleton
    simp [event]
  rw [heventEq]
  exact hvalue.trans (by simp)

/-- If coordinate zero is already terminal, its first-hitting clock is
exactly zero. -/
theorem localDirectCompletionClock_eq_zero_of_initial_terminal {m : ℕ}
    (skeleton : ℕ → LocalJointState m)
    (hterminal : (skeleton 0).history.Terminal) :
    localDirectCompletionClock m skeleton = 0 := by
  apply le_antisymm
  · unfold localDirectCompletionClock
    exact hittingAfter_le_of_mem le_rfl hterminal
  · exact bot_le

/-- At `m=0`, every raw skeleton is terminal at coordinate zero.  Thus both
the genuine-jump clock and the strict-preclock physical sum are pointwise
zero, stronger than an almost-sure boundary statement. -/
theorem localDirectZeroBudget_completion_exact
    (sample : SeededJumpSample (LocalJointState 0)) :
    localDirectCompletionClock 0 sample.1 = 0 ∧
      localDirectPhysicalCompletionTime 0 sample = 0 := by
  have hclock : localDirectCompletionClock 0 sample.1 = 0 := by
    change completionClock sample.1 = 0
    exact completionClock_budget_zero sample.1
  refine ⟨hclock, ?_⟩
  rw [localDirectPhysicalCompletionTime_eq_arrival_of_clock_eq sample hclock]
  simp [physicalArrival]

theorem localDirectZeroBudget_completion_exact_ae :
    ∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem 0) (canonicalState 0 0),
      localDirectCompletionClock 0 sample.1 = 0 ∧
        localDirectPhysicalCompletionTime 0 sample = 0 := by
  filter_upwards [] with sample
  exact localDirectZeroBudget_completion_exact sample

/-! ## Canonical adaptedness and quantitative physical completion -/

/-- At every fixed direct-jump coordinate, failure of the actual-field
invariant has probability zero. -/
theorem localDirectSkeleton_coordinate_not_actualFieldAdapted_zero
    (m steps : ℕ) :
    skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)
      {skeleton | ¬ LocalActualFieldAdapted m (skeleton steps)} = 0 := by
  have hmap := skeletonMeasure_map_coordinate
    (localDirectJointRateSystem m) (canonicalState m 0) steps
  have hmeas : MeasurableSet
      {state : LocalJointState m | ¬ LocalActualFieldAdapted m state} :=
    MeasurableSet.of_discrete
  have hcoordinate := congrArg
    (fun measure : Measure (LocalJointState m) ↦
      measure {state | ¬ LocalActualFieldAdapted m state}) hmap
  rw [Measure.map_apply (measurable_pi_apply steps) hmeas] at hcoordinate
  have hexact :
      skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)
          {skeleton | ¬ LocalActualFieldAdapted m (skeleton steps)} =
        (iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps).toMeasure
          {state | ¬ LocalActualFieldAdapted m state} := by
    simpa only [Set.preimage_setOf_eq] using hcoordinate
  rw [hexact, PMF.toMeasure_apply_fintype]
  apply Finset.sum_eq_zero
  intro state _
  by_cases hadapted : LocalActualFieldAdapted m state
  · simp [hadapted]
  · have hzero :
        iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps state = 0 :=
      FiniteRankedProgressAbsorption.Certificate.iteratePMF_good_support
        (localDirectRankedCertificate m)
        (local_canonical_initial_actualFieldAdapted m) steps state hadapted
    simp [hadapted, hzero]

/-- The canonical local direct skeleton remains in the actual-field replay
invariant at every coordinate almost surely. -/
theorem localDirectSkeleton_actualFieldAdapted_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ steps, LocalActualFieldAdapted m (skeleton steps) := by
  apply ae_all_iff.mpr
  intro steps
  rw [ae_iff]
  exact localDirectSkeleton_coordinate_not_actualFieldAdapted_zero m steps

/-- The true hitting clock inherits the ranked four-row drift bound.  This is
`O((m+1)^5)` after expanding the direct atom minorant, but the displayed form
keeps the exact `4*m/q_m` certificate visible. -/
theorem localDirectCompletionClock_expectation_le (m : ℕ) :
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤
      (4 : ℝ≥0∞) * (m : ℝ≥0∞) *
        (localDirectRankProgressProbability m)⁻¹ := by
  change (∫⁻ skeleton, (completionClock skeleton : ℝ≥0∞)
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤ _
  exact
    _root_.Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption.localDirectCompletionClock_expectation_le m

/-- The genuine direct-jump completion clock has finite expectation. -/
theorem localDirectCompletionClock_expectation_lt_top (m : ℕ) :
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) <
      ∞ := by
  change (∫⁻ skeleton, (completionClock skeleton : ℝ≥0∞)
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) < ∞
  exact
    _root_.Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption.localDirectCompletionClock_expectation_lt_top m

/-- Closed `O((m+1)^5)` form of the ranked jump-clock bound. -/
theorem localDirectCompletionClock_expectation_polynomial_fifth_le (m : ℕ) :
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤
      localDirectPolynomialJumpConstant * (m + 1 : ℝ≥0∞) ^ 5 := by
  change (∫⁻ skeleton, (completionClock skeleton : ℝ≥0∞)
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤ _
  exact
    _root_.Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption.localDirectCompletionClock_expectation_polynomial_fifth_le m

/-- Expected physical completion is bounded by the ranked genuine-jump count
divided by the full lower bound `4*(m+1)*r_-` on the active exit intensity. -/
theorem localDirectPhysicalCompletionTime_expectation_le (m : ℕ) :
    (∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤
      ((4 : ℝ≥0∞) * (m : ℝ≥0∞) *
          (localDirectRankProgressProbability m)⁻¹) *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ := by
  exact (localDirectPhysicalCompletionTime_lintegral_le_completionClock
    (canonicalState m 0) (localDirectSkeleton_actualFieldAdapted_ae m)).trans
      (mul_le_mul_left (localDirectCompletionClock_expectation_le m) _)

/-- In particular, physical completion has finite expectation. -/
theorem localDirectPhysicalCompletionTime_expectation_lt_top (m : ℕ) :
    (∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) <
      ∞ := by
  refine (localDirectPhysicalCompletionTime_expectation_le m).trans_lt ?_
  apply ENNReal.mul_lt_top
  · apply ENNReal.mul_lt_top
    · apply ENNReal.mul_lt_top <;> simp
    · exact ENNReal.inv_lt_top.mpr
        (localDirectRankProgressProbability_positive m)
  · exact ENNReal.inv_lt_top.mpr
      (ENNReal.ofReal_pos.mpr (localDirectActiveExitFloor_positive m))

/-- The canonical local direct completion clock is finite almost surely. -/
theorem localDirectCompletionClock_ne_top_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      localDirectCompletionClock m skeleton ≠ ⊤ := by
  have hfinite := ae_lt_top
    (measurable_localDirectCompletionClock_toENNReal m)
    (localDirectCompletionClock_expectation_lt_top m).ne
  exact hfinite.mono fun skeleton hlt htop ↦ by
    rw [htop, ENat.toENNReal_top] at hlt
    exact (lt_irrefl ∞ hlt)

/-- The physical completion time is finite almost surely. -/
theorem localDirectPhysicalCompletionTime_ne_top_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      localDirectPhysicalCompletionTime m sample ≠ ∞ := by
  have hfinite := ae_lt_top (measurable_localDirectPhysicalCompletionTime m)
    (localDirectPhysicalCompletionTime_expectation_lt_top m).ne
  exact hfinite.mono fun _ hlt ↦ hlt.ne

/-- Canonical direct-jump adaptedness lifted to the full seeded law. -/
theorem localDirectSeeded_actualFieldAdapted_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ steps, LocalActualFieldAdapted m (sample.1 steps) := by
  have hadaptedMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)),
      ∀ steps, LocalActualFieldAdapted m (skeleton steps) := by
    rw [seededJumpMeasure_map_skeleton]
    exact localDirectSkeleton_actualFieldAdapted_ae m
  exact ae_of_ae_map measurable_fst.aemeasurable hadaptedMap

/-- Almost-sure finiteness of the local direct completion clock lifted to the full
seeded law. -/
theorem localDirectCompletionClock_ne_top_seeded_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      localDirectCompletionClock m sample.1 ≠ ⊤ := by
  have hfiniteMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)),
      localDirectCompletionClock m skeleton ≠ ⊤ := by
    rw [seededJumpMeasure_map_skeleton]
    exact localDirectCompletionClock_ne_top_ae m
  exact ae_of_ae_map measurable_fst.aemeasurable hfiniteMap

/-- Physical completion reaches, in finite time almost surely, a terminal
real-time state whose decoded coupling is exactly the Phase42 actual field
and whose task selector is empty. -/
theorem localDirectPhysicalCompletion_terminal_recovery_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∃ clock : ℕ,
        localDirectCompletionClock m sample.1 = (clock : ℕ∞) ∧
        localDirectPhysicalCompletionTime m sample < ∞ ∧
        localDirectPhysicalCompletionTime m sample =
          physicalArrival (localDirectJointRateSystem m) sample clock ∧
        stateAt (localDirectJointRateSystem m) sample
            (localDirectPhysicalCompletionTime m sample) = sample.1 clock ∧
        (sample.1 clock).history.Terminal ∧
        preCoupling (localJointLaw m)
            (stateAt (localDirectJointRateSystem m) sample
              (localDirectPhysicalCompletionTime m sample)) = actualField m m ∧
        selectUniqueHot
            (preCoupling (localJointLaw m)
              (stateAt (localDirectJointRateSystem m) sample
                (localDirectPhysicalCompletionTime m sample))) = none := by
  filter_upwards [localDirectCompletionClock_ne_top_seeded_ae m,
    localDirectPhysicalCompletionTime_ne_top_ae m,
    localDirectSeeded_actualFieldAdapted_ae m] with sample hclockFinite htimeFinite
      hadapted
  obtain ⟨clock, hclockReverse⟩ := ENat.ne_top_iff_exists.mp hclockFinite
  have hclock : localDirectCompletionClock m sample.1 = (clock : ℕ∞) :=
    hclockReverse.symm
  have hterminal : (sample.1 clock).history.Terminal :=
    localDirectCompletionState_terminal_of_clock_eq sample hclock
  have hstate : stateAt (localDirectJointRateSystem m) sample
      (localDirectPhysicalCompletionTime m sample) = sample.1 clock :=
    stateAt_localDirectPhysicalCompletionTime_eq sample hclock
  have hdecode : preCoupling (localJointLaw m) (sample.1 clock) =
      actualField m m :=
    localActualFieldAdapted_terminal_decode (hadapted clock) hterminal
  have hselector : selectUniqueHot
      (preCoupling (localJointLaw m) (sample.1 clock)) = none :=
    localActualFieldAdapted_terminal_selector_none (hadapted clock) hterminal
  refine ⟨clock, hclock, htimeFinite.lt_top,
    localDirectPhysicalCompletionTime_eq_arrival_of_clock_eq sample hclock,
    hstate, hterminal, ?_, ?_⟩
  · simpa [hstate] using hdecode
  · simpa [hstate] using hselector

/-! ## Concrete probability, conditional law, and nonexplosion -/

/-- The concrete local direct skeleton/seed carrier is a probability law. -/
theorem localDirectSeededJumpMeasure_isProbability (m : ℕ) :
    IsProbabilityMeasure
      (seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) := by
  infer_instance

/-- Independent seeds preserve the exact normalized direct-jump skeleton
marginal. -/
theorem localDirectSeededJumpMeasure_map_skeleton (m : ℕ) :
    Measure.map Prod.fst
        (seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) =
      skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0) :=
  seededJumpMeasure_map_skeleton _ _

/-- Concrete exact joint conditional holding law at the true state exit
intensity, on every measurable skeleton rectangle pinned at an active state. -/
theorem localDirectActiveHolding_rectangle_factorization {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal)
    (steps : ℕ) {skeletonEvent : Set (ℕ → LocalJointState m)}
    (hskeleton : MeasurableSet skeletonEvent)
    (hcoordinate : skeletonEvent ⊆ {path | path steps = state})
    {holdingEvent : Set ℝ} (hholding : MeasurableSet holdingEvent) :
    seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)
        {sample | sample.1 ∈ skeletonEvent ∧
          activeHoldingReal (localDirectJointRateSystem m) sample steps ∈
            holdingEvent} =
      skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)
          skeletonEvent *
        expMeasure (localDirectExitIntensity m state) holdingEvent := by
  exact activeHolding_rectangle_factorization
    (localDirectJointRateSystem m) (canonicalState m 0) state hactive steps
      hskeleton hcoordinate hholding

/-- The concrete state-dependent local direct clock is nonexplosive almost surely. -/
theorem localDirectPhysical_nonexplosive_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      Nonexplosive (localDirectJointRateSystem m) sample :=
  seededJump_nonexplosive_ae (localDirectJointRateSystem m) (canonicalState m 0)

/-! ## A budget-independent fourth-degree physical envelope -/

theorem localDirectActiveExitFloor_toENNReal (m : ℕ) :
    ENNReal.ofReal (localDirectActiveExitFloor m) =
      (4 : ℝ≥0∞) * (m + 1 : ℝ≥0∞) *
        ENNReal.ofReal localDirectRateLower := by
  unfold localDirectActiveExitFloor
  rw [ENNReal.ofReal_mul (by positivity :
    (0 : ℝ) ≤ 4 * (m + 1 : ℝ))]
  rw [ENNReal.ofReal_mul (by norm_num : (0 : ℝ) ≤ 4)]
  have hnat : ENNReal.ofReal (m + 1 : ℝ) = (m + 1 : ℝ≥0∞) := by
    calc
      ENNReal.ofReal (m + 1 : ℝ) =
          ENNReal.ofReal (((m + 1 : ℕ) : ℝ)) := by
            congr 1
            norm_cast
      _ = ((m + 1 : ℕ) : ℝ≥0∞) := ENNReal.ofReal_natCast (m + 1)
      _ = (m + 1 : ℝ≥0∞) := by norm_cast
  rw [hnat, ENNReal.ofReal_ofNat]

/-- Model-dependent coefficient for physical completion.  It contains no
record-budget parameter. -/
noncomputable def localDirectPolynomialPhysicalConstant : ℝ≥0∞ :=
  localDirectPolynomialJumpConstant * (4 : ℝ≥0∞)⁻¹ *
    (ENNReal.ofReal localDirectRateLower)⁻¹

theorem localDirectPolynomialPhysicalConstant_positive :
    0 < localDirectPolynomialPhysicalConstant := by
  unfold localDirectPolynomialPhysicalConstant
  exact ENNReal.mul_pos_iff.mpr
    ⟨ENNReal.mul_pos_iff.mpr
      ⟨localDirectPolynomialJumpConstant_positive,
        ENNReal.inv_pos.mpr (by norm_num)⟩,
      ENNReal.inv_pos.mpr ENNReal.ofReal_ne_top⟩

theorem localDirectPolynomialPhysicalConstant_lt_top :
    localDirectPolynomialPhysicalConstant < ∞ := by
  unfold localDirectPolynomialPhysicalConstant
  apply ENNReal.mul_lt_top
  · apply ENNReal.mul_lt_top
    · exact localDirectPolynomialJumpConstant_lt_top
    · exact ENNReal.inv_lt_top.mpr (by norm_num)
  · exact ENNReal.inv_lt_top.mpr
      (ENNReal.ofReal_pos.mpr localDirectRateLower_positive)

/-- Dividing the fifth-degree jump envelope by the full linear exit floor
removes exactly one power of `m+1`. -/
theorem localDirectPolynomialJumpEnvelope_mul_exitFloor_inv_eq (m : ℕ) :
    (localDirectPolynomialJumpConstant * (m + 1 : ℝ≥0∞) ^ 5) *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ =
      localDirectPolynomialPhysicalConstant * (m + 1 : ℝ≥0∞) ^ 4 := by
  let u : ℝ≥0∞ := (m + 1 : ℝ≥0∞)
  let r : ℝ≥0∞ := ENNReal.ofReal localDirectRateLower
  have hfourZero : (4 : ℝ≥0∞) ≠ 0 := by norm_num
  have hfourTop : (4 : ℝ≥0∞) ≠ ∞ := by norm_num
  have huZero : u ≠ 0 := by
    dsimp [u]
    positivity
  have huTop : u ≠ ∞ := by simp [u]
  rw [localDirectActiveExitFloor_toENNReal]
  change (localDirectPolynomialJumpConstant * u ^ 5) *
      ((4 : ℝ≥0∞) * u * r)⁻¹ =
    localDirectPolynomialPhysicalConstant * u ^ 4
  rw [ENNReal.mul_inv
      (Or.inl (mul_ne_zero hfourZero huZero))
      (Or.inl (ENNReal.mul_ne_top hfourTop huTop)),
    ENNReal.mul_inv (Or.inl hfourZero) (Or.inl hfourTop)]
  unfold localDirectPolynomialPhysicalConstant
  calc
    (localDirectPolynomialJumpConstant * u ^ 5) *
        ((4 : ℝ≥0∞)⁻¹ * u⁻¹ * r⁻¹) =
      (localDirectPolynomialJumpConstant * (4 : ℝ≥0∞)⁻¹ * r⁻¹) *
        u ^ 4 * (u * u⁻¹) := by ring
    _ = (localDirectPolynomialJumpConstant * (4 : ℝ≥0∞)⁻¹ * r⁻¹) *
        u ^ 4 := by rw [ENNReal.mul_inv_cancel huZero huTop, mul_one]

/-- Formal `O((m+1)^4)` physical-time bound.  The coefficient is fixed by
the model, and the proof uses the full exit intensity rather than one edge. -/
theorem localDirectPhysicalCompletionTime_expectation_polynomial_fourth_le
    (m : ℕ) :
    (∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤
      localDirectPolynomialPhysicalConstant * (m + 1 : ℝ≥0∞) ^ 4 := by
  refine (localDirectPhysicalCompletionTime_lintegral_le_completionClock
    (canonicalState m 0) (localDirectSkeleton_actualFieldAdapted_ae m)).trans ?_
  calc
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ ≤
      (localDirectPolynomialJumpConstant * (m + 1 : ℝ≥0∞) ^ 5) *
        (ENNReal.ofReal (localDirectActiveExitFloor m))⁻¹ :=
      mul_le_mul_left (by
        exact localDirectCompletionClock_expectation_polynomial_fifth_le m) _
    _ = localDirectPolynomialPhysicalConstant *
        (m + 1 : ℝ≥0∞) ^ 4 :=
      localDirectPolynomialJumpEnvelope_mul_exitFloor_inv_eq m

/-! ## Capstone and scope -/

/-- Phase-local continuous-time completion for every fixed star-chain budget.
The embedded skeleton is exact, active holds are conditionally exponential at
the true state exit intensity, the local replay invariant holds at every
coordinate almost surely, and the full linear exit floor converts the ranked
fifth-degree jump bound into a fourth-degree physical-time bound. -/
theorem sizeParametricStarChain_localPolynomialCompletion_capstone (m : ℕ) :
    IsProbabilityMeasure
        (seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ∧
    Measure.map Prod.fst
        (seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) =
      skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0) ∧
    (∀ (state : LocalJointState m)
        (_hactive : ¬ state.history.Terminal) (steps : ℕ)
        (skeletonEvent : Set (ℕ → LocalJointState m)),
      MeasurableSet skeletonEvent →
      skeletonEvent ⊆ {path | path steps = state} →
      ∀ holdingEvent : Set ℝ, MeasurableSet holdingEvent →
        seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)
            {sample | sample.1 ∈ skeletonEvent ∧
              activeHoldingReal (localDirectJointRateSystem m) sample steps ∈
                holdingEvent} =
          skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)
              skeletonEvent *
            expMeasure (localDirectExitIntensity m state) holdingEvent) ∧
    (∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      Nonexplosive (localDirectJointRateSystem m) sample) ∧
    (∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ steps, LocalActualFieldAdapted m (skeleton steps)) ∧
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤
      (4 : ℝ≥0∞) * (m : ℝ≥0∞) *
        (localDirectRankProgressProbability m)⁻¹ ∧
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤
      localDirectPolynomialJumpConstant * (m + 1 : ℝ≥0∞) ^ 5 ∧
    (∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)) ≤
      localDirectPolynomialPhysicalConstant * (m + 1 : ℝ≥0∞) ^ 4 ∧
    (∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∃ clock : ℕ,
        localDirectCompletionClock m sample.1 = (clock : ℕ∞) ∧
        localDirectPhysicalCompletionTime m sample < ∞ ∧
        stateAt (localDirectJointRateSystem m) sample
            (localDirectPhysicalCompletionTime m sample) = sample.1 clock ∧
        (sample.1 clock).history.Terminal ∧
        preCoupling (localJointLaw m)
            (stateAt (localDirectJointRateSystem m) sample
              (localDirectPhysicalCompletionTime m sample)) = actualField m m ∧
        selectUniqueHot
            (preCoupling (localJointLaw m)
              (stateAt (localDirectJointRateSystem m) sample
                (localDirectPhysicalCompletionTime m sample))) = none) := by
  refine ⟨localDirectSeededJumpMeasure_isProbability m,
    localDirectSeededJumpMeasure_map_skeleton m, ?_,
    localDirectPhysical_nonexplosive_ae m,
    localDirectSkeleton_actualFieldAdapted_ae m,
    localDirectCompletionClock_expectation_le m,
    localDirectCompletionClock_expectation_polynomial_fifth_le m,
    localDirectPhysicalCompletionTime_expectation_polynomial_fourth_le m, ?_⟩
  · intro state hactive steps skeletonEvent hskeleton hcoordinate
      holdingEvent hholding
    exact localDirectActiveHolding_rectangle_factorization state hactive steps
      hskeleton hcoordinate hholding
  exact (localDirectPhysicalCompletion_terminal_recovery_ae m).mono
    fun _sample recovery ↦ by
      rcases recovery with
        ⟨clock, hclock, hfinite, _harrival, hstate, hterminal,
          hdecode, hselector⟩
      exact ⟨clock, hclock, hfinite, hstate, hterminal, hdecode, hselector⟩

def node_sizeParametricStarChain_localPolynomialCompletion_capstone : NodeMeta :=
  { decl := ``sizeParametricStarChain_localPolynomialCompletion_capstone
    rung := 0
    kind := .proven
    root := .unrooted
    title := "PHASE-LOCAL POLYNOMIAL CONTINUOUS-TIME COMPLETION: exact direct skeleton, true conditional exponential holds, almost-sure terminal recovery, O((m+1)^5) genuine jumps and O((m+1)^4) physical time"
    paper := "OSCILLATORY_SYSTEM_REALIZATION Phase46 local sufficient-statistic sibling" }

def sizeParametricStarChainLocalPolynomialCompletionScope : String :=
  "for every fixed record budget m, the phase-local normalized direct pushed-rate skeleton is paired with independent Exp(1) seeds and active holds scaled by the true localDirectExitIntensity; the active conditional law is stated only on measurable skeleton rectangles pinned at one active state and is Exp(localDirectExitIntensity), not an unconditional exponential mixture; stopped states have infinite holds; the true completion clock N has expectation at most 4*m*q_m^-1 with q_m=(kappa/(m+1))^4 and hence at most C_jump*(m+1)^5; physical completion is the measurable tsum over n<N only, never 0*infinity, and the full active exit lower 4*(m+1)*r_- gives expected T at most C_phys*(m+1)^4 for a finite positive budget-independent constant; the skeleton is LocalActualFieldAdapted at every coordinate almost surely; m=0 has N=T=0 exactly; stateAt(T) is terminal, decodes actualField m m, and has selector none; no active self padding, cadlag theorem, semigroup, generator-domain theorem, strong-Markov property, cross-budget projectivity, infinite-volume or continuum limit, runtime conformance, receipt, or optimality claim"

end

end SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion
end Foundation.Rung0

/-
Rung 0 — final all-count assembly for finite-horizon timed-word projectivity.

The preceding module proves the exact fixed-count restriction mixture and the
Poisson thinning infinite sum.  This file performs the remaining dependent
sum regrouping and proves the full strict-interior horizon pushforward law.
Only auxiliary clock labels are thinned; Markov state suffixes are
marginalized, never declared independent.
-/
import Foundation.Rung0_Substrate.TimedFiniteWordLawFullProjectivity

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Nat ProbabilityTheory

namespace TimedFiniteWordLawFinalProjectivity

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem
open TimedFiniteWordLaw
open TimedFiniteWordLawFullProjectivity
open TimedFiniteWordLawProjectivity
open TimedFiniteWordRestriction

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## Generic countable-sum reindexing for measures -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measure_sum_sigma {α ι : Type*} [MeasurableSpace α] [Countable ι]
    {β : ι → Type*} [∀ i, Countable (β i)]
    (μ : (Σ i, β i) → Measure α) :
    Measure.sum μ =
      Measure.sum (fun i ↦ Measure.sum (fun x : β i ↦ μ ⟨i, x⟩)) := by
  ext target htarget
  simp only [Measure.sum_apply _ htarget]
  rw [ENNReal.tsum_sigma']

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measure_sum_equiv {α ι κ : Type*} [MeasurableSpace α]
    [Countable ι] [Countable κ] (e : ι ≃ κ) (μ : ι → Measure α) :
    Measure.sum μ = Measure.sum (fun k ↦ μ (e.symm k)) := by
  ext target htarget
  simp only [Measure.sum_apply _ htarget]
  exact (e.symm.tsum_eq (fun i : ι ↦ μ i target)).symm

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measure_sum_smul_const {α ι : Type*} [MeasurableSpace α]
    [Countable ι] (weight : ι → ℝ≥0∞) (μ : Measure α) :
    Measure.sum (fun i ↦ weight i • μ) = (∑' i, weight i) • μ := by
  ext target htarget
  simp only [Measure.sum_apply _ htarget, Measure.smul_apply, smul_eq_mul]
  rw [ENNReal.tsum_mul_right]

/-! ## Poisson mixture decomposition of the timed law -/

omit [Nonempty State] [DecidableEq State] in
/-- The full timed law is the genuine Poisson mixture of the normalized
fixed-count timed laws. -/
theorem timedFiniteWordMeasure_eq_poisson_fixedCount_sum
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    timedFiniteWordMeasure frequency duration initial kernel =
      Measure.sum (fun steps : ℕ ↦
        poissonClockCountLaw frequency duration {steps} •
          fixedCountTimedWordMeasure duration initial kernel steps) := by
  unfold timedFiniteWordMeasure
  rw [Measure.comp_eq_sum_of_countable]
  rw [measure_sum_sigma]
  congr 1
  funext steps
  calc
    Measure.sum (fun path : FinitePath State steps ↦
        (clockedFiniteWordPMF frequency duration initial kernel).toMeasure
            {(⟨steps, path⟩ : ClockedFiniteWord State)} •
          attachTimesKernel duration
            (⟨steps, path⟩ : ClockedFiniteWord State)) =
        Measure.sum (fun path : FinitePath State steps ↦
          (poissonClockCountLaw frequency duration {steps} *
            fixedStepPathPMF initial kernel steps path) •
              attachTimesKernel duration
                (⟨steps, path⟩ : ClockedFiniteWord State)) := by
          congr 1
          funext path
          rw [(clockedFiniteWordPMF frequency duration initial kernel).toMeasure_apply_singleton
            _ (MeasurableSet.singleton _)]
          rw [clockedFiniteWordPMF_apply, poissonClockCountPMF_apply]
    _ = Measure.sum (fun path : FinitePath State steps ↦
          poissonClockCountLaw frequency duration {steps} •
            (fixedStepPathPMF initial kernel steps path •
              attachTimesKernel duration
                (⟨steps, path⟩ : ClockedFiniteWord State))) := by
          congr 1
          funext path
          rw [mul_smul]
    _ = poissonClockCountLaw frequency duration {steps} •
        Measure.sum (fun path : FinitePath State steps ↦
          fixedStepPathPMF initial kernel steps path •
            attachTimesKernel duration
              (⟨steps, path⟩ : ClockedFiniteWord State)) := by
          rw [measure_sum_smul]
    _ = _ := by
      rw [← attach_comp_map_fixedStepPath_eq_sum
        duration initial kernel steps
          (fun path : FinitePath State steps ↦
            (⟨steps, path⟩ : ClockedFiniteWord State))
          Measurable.of_discrete]
      rfl

/-! ## Grouping finite survivor-label sets by cardinality -/

omit [Nonempty State] [DecidableEq State] in
/-- Summing a fixed-count restriction mixture over every label set is exactly
the finite binomial mixture indexed by the survivor count. -/
theorem labelSum_eq_survivorCountSum
    (larger smaller : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    Measure.sum (fun labels : Finset (Fin steps) ↦
      (survivorMass larger smaller ^ labels.card *
        lateMass larger smaller ^ (steps - labels.card)) •
          fixedCountTimedWordMeasure smaller initial kernel labels.card) =
      Measure.sum (fun survivors : Fin (steps + 1) ↦
        ((steps.choose survivors : ℝ≥0∞) *
          survivorMass larger smaller ^ (survivors : ℕ) *
          lateMass larger smaller ^ (steps - (survivors : ℕ))) •
            fixedCountTimedWordMeasure smaller initial kernel survivors) := by
  classical
  rw [Measure.sum_fintype, Measure.sum_fintype]
  have huniv :
      (Finset.univ : Finset (Finset (Fin steps))) =
        (Finset.univ : Finset (Fin steps)).powerset := by
    ext labels
    simp
  rw [huniv]
  let grouped : ℕ → Measure (TimedFiniteWord State) := fun survivors ↦
    (survivorMass larger smaller ^ survivors *
      lateMass larger smaller ^ (steps - survivors)) •
        fixedCountTimedWordMeasure smaller initial kernel survivors
  change (∑ labels ∈ (Finset.univ : Finset (Fin steps)).powerset,
      grouped labels.card) = _
  rw [Finset.sum_powerset_apply_card]
  dsimp only [grouped]
  simp only [Finset.card_univ, Fintype.card_fin]
  rw [Finset.sum_fin_eq_sum_range]
  apply Finset.sum_congr rfl
  intro survivors hsurvivors
  have hlt : survivors < steps + 1 := Finset.mem_range.1 hsurvivors
  rw [dif_pos hlt]
  simp only [Fin.val_mk]
  rw [← Nat.cast_smul_eq_nsmul ℝ≥0∞]
  rw [smul_smul]
  congr 1
  ring

/-! ## Reindex total count as survivor plus late count -/

/-- A total count together with a survivor count not exceeding it is
equivalent to an unconstrained survivor/late-count pair. -/
def totalSurvivorEquiv : (Σ steps : ℕ, Fin (steps + 1)) ≃ ℕ × ℕ where
  toFun indexed := (indexed.2, indexed.1 - indexed.2)
  invFun counts :=
    ⟨counts.1 + counts.2,
      ⟨counts.1, by omega⟩⟩
  left_inv := by
    rintro ⟨steps, survivors⟩
    apply Sigma.ext
    · dsimp
      omega
    · apply (Fin.heq_ext_iff (by dsimp; omega)).2
      rfl
  right_inv := by
    rintro ⟨survivors, late⟩
    apply Prod.ext
    · rfl
    · dsimp
      omega

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The full Poisson/binomial fixed-count mixture collapses to the
smaller-horizon Poisson mixture. -/
theorem poisson_binomial_fixedCount_measure_sum
    {α : Type*} [MeasurableSpace α]
    (frequency larger smaller : ℝ≥0) (hfrequency : 0 < frequency)
    (hsmaller : 0 < smaller) (hstrict : smaller < larger)
    (family : ℕ → Measure α) :
    Measure.sum (fun steps : ℕ ↦
      Measure.sum (fun survivors : Fin (steps + 1) ↦
        (poissonClockCountLaw frequency larger {steps} *
          ((steps.choose survivors : ℝ≥0∞) *
            survivorMass larger smaller ^ (survivors : ℕ) *
            lateMass larger smaller ^ (steps - (survivors : ℕ)))) •
              family survivors)) =
      Measure.sum (fun survivors : ℕ ↦
        poissonClockCountLaw frequency smaller {survivors} •
          family survivors) := by
  calc
    Measure.sum (fun steps : ℕ ↦
        Measure.sum (fun survivors : Fin (steps + 1) ↦
          (poissonClockCountLaw frequency larger {steps} *
            ((steps.choose survivors : ℝ≥0∞) *
              survivorMass larger smaller ^ (survivors : ℕ) *
              lateMass larger smaller ^ (steps - (survivors : ℕ)))) •
                family survivors)) =
        Measure.sum (fun indexed : Σ steps : ℕ, Fin (steps + 1) ↦
          (poissonClockCountLaw frequency larger {indexed.1} *
            ((indexed.1.choose indexed.2 : ℝ≥0∞) *
              survivorMass larger smaller ^ (indexed.2 : ℕ) *
              lateMass larger smaller ^
                (indexed.1 - (indexed.2 : ℕ)))) •
                  family indexed.2) := by
            rw [measure_sum_sigma]
    _ = Measure.sum (fun counts : ℕ × ℕ ↦
          (poissonClockCountLaw frequency larger
              {counts.1 + counts.2} *
            (((counts.1 + counts.2).choose counts.1 : ℝ≥0∞) *
              survivorMass larger smaller ^ counts.1 *
              lateMass larger smaller ^ counts.2)) •
                family counts.1) := by
          rw [measure_sum_equiv totalSurvivorEquiv]
          congr 1
          funext counts
          simp [totalSurvivorEquiv]
    _ = Measure.sum (fun survivors : ℕ ↦
          Measure.sum (fun late : ℕ ↦
            (poissonClockCountLaw frequency larger {survivors + late} *
              (((survivors + late).choose survivors : ℝ≥0∞) *
                survivorMass larger smaller ^ survivors *
                lateMass larger smaller ^ late)) •
                  family survivors)) := by
          rw [Measure.sum_sum]
    _ = Measure.sum (fun survivors : ℕ ↦
          poissonClockCountLaw frequency smaller {survivors} •
            family survivors) := by
          congr 1
          funext survivors
          rw [measure_sum_smul_const]
          congr 1
          rw [← poisson_horizon_thinning_tsum
            frequency larger smaller hfrequency hsmaller hstrict survivors]
          apply tsum_congr
          intro late
          ring

/-! ## Full strict-interior timed-law projectivity -/

/-- The separately constructed finite-horizon timed-word laws form an exact
projective family on strict interior horizons.  This is obtained by thinning
the independent auxiliary Poisson clock labels and marginalizing Markov state
suffixes; it does not assert independent oscillator-state increments. -/
theorem timedFiniteWordMeasure_map_restrictHorizon
    (frequency larger smaller : ℝ≥0) (hfrequency : 0 < frequency)
    (hsmaller : 0 < smaller) (hstrict : smaller < larger)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map (restrictHorizon (smaller : ℝ))
        (timedFiniteWordMeasure frequency larger initial kernel) =
      timedFiniteWordMeasure frequency smaller initial kernel := by
  rw [timedFiniteWordMeasure_eq_poisson_fixedCount_sum]
  rw [timedFiniteWordMeasure_eq_poisson_fixedCount_sum]
  rw [Measure.map_sum
    (measurable_restrictHorizon (State := State) (smaller : ℝ)).aemeasurable]
  simp_rw [Measure.map_smul]
  simp_rw [fixedCountTimedWordMeasure_map_restrictHorizon
    larger smaller hsmaller hstrict initial kernel]
  simp_rw [labelSum_eq_survivorCountSum
    larger smaller initial kernel]
  simp_rw [smul_measure_sum]
  simp_rw [smul_smul]
  exact poisson_binomial_fixedCount_measure_sum
    frequency larger smaller hfrequency hsmaller hstrict
      (fun survivors ↦
        fixedCountTimedWordMeasure smaller initial kernel survivors)

/-- Scope boundary: full strict-interior finite-horizon projectivity is now a
theorem, but endpoint seams and process-level consequences remain separate. -/
def timedFiniteWordLawFinalProjectivityScope : String :=
  "exact full timed-word law pushforward from every positive larger horizon to every positive strict smaller horizon; auxiliary Poisson clock thinning and Markov suffix marginalization only; endpoint horizons S=0 or S=T remain separate, and there is no oscillator-state independent increments, restart, cadlag realization, tightness, or process-convergence claim"

end

end TimedFiniteWordLawFinalProjectivity

end Foundation.Rung0

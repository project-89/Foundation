/-
Rung 0 — distributional ingredients for finite-horizon timed-word projectivity.

Raw horizon restriction was proved earlier.  The law-level theorem additionally
requires two facts which must not be hidden in a receipt: fixed-step Markov
words marginalize to their chronological prefixes, and iid uniform time labels
thin with the exact Poisson/binomial weights.  This file develops those two
ingredients and uses them to compare the separately constructed horizon laws.

The labels remain auxiliary and exchangeable.  No oscillator-state
independent-increment statement is made.
-/
import Foundation.Rung0_Substrate.InfiniteClockedFiniteShadow
import Foundation.Rung0_Substrate.TimedFiniteWordRestriction

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Nat ProbabilityTheory

namespace TimedFiniteWordLawProjectivity

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open FiniteOscillatorFluctuationTheorem
open FiniteMarkovThermodynamics
open InfiniteClockedFiniteShadow
open SparseOscillatorFluctuationTheorem
open TimedFiniteWordLaw
open TimedFiniteWordRestriction

noncomputable section

/-! ## Fixed-step Markov suffix marginalization -/

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-- Chronological prefix of a finite path. -/
def finitePathPrefix {smaller larger : ℕ} (h : smaller ≤ larger)
    (path : FinitePath State larger) : FinitePath State smaller :=
  fun i ↦ path (Fin.castLE (Nat.succ_le_succ h) i)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem measurable_finitePathPrefix {smaller larger : ℕ} (h : smaller ≤ larger) :
    Measurable (finitePathPrefix (State := State) h) := by
  apply measurable_pi_lambda
  intro i
  exact measurable_pi_apply _

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem finitePathPrefix_finiteSkeletonPrefix
    {smaller larger : ℕ} (h : smaller ≤ larger) (skeleton : ℕ → State) :
    finitePathPrefix h (finiteSkeletonPrefix larger skeleton) =
      finiteSkeletonPrefix smaller skeleton := by
  rfl

omit [Nonempty State] [DecidableEq State] in
/-- Summing over every suffix of a fixed-length Markov word leaves exactly the
normalized shorter prefix law.  The proof transports both laws through the
single infinite Ionescu--Tulcea skeleton. -/
theorem fixedStepPathPMF_map_prefix
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    {smaller larger : ℕ} (h : smaller ≤ larger) :
    Measure.map (finitePathPrefix h)
        (fixedStepPathPMF initial kernel larger).toMeasure =
      (fixedStepPathPMF initial kernel smaller).toMeasure := by
  rw [← skeletonMeasure_map_finiteSkeletonPrefix initial kernel larger]
  rw [Measure.map_map (measurable_finitePathPrefix h)
    (measurable_finiteSkeletonPrefix larger)]
  convert skeletonMeasure_map_finiteSkeletonPrefix initial kernel smaller using 1

omit [Nonempty State] [DecidableEq State] in
/-- For any fixed survivor-label set, marginalizing the unused Markov suffix
gives exactly the shorter registered word law.  The label identities do not
select state transitions; only their cardinality selects the prefix. -/
theorem fixedStepPathPMF_map_restrictedWordForLabels
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ)
    (labels : Finset (Fin steps)) :
    Measure.map
        (fun path : FinitePath State steps ↦
          restrictedWordForLabels (⟨steps, path⟩ : ClockedFiniteWord State) labels)
        (fixedStepPathPMF initial kernel steps).toMeasure =
      Measure.map
        (fun path : FinitePath State labels.card ↦
          (⟨labels.card, path⟩ : ClockedFiniteWord State))
        (fixedStepPathPMF initial kernel labels.card).toMeasure := by
  let hlabels : labels.card ≤ steps := by
    simpa using Finset.card_le_card
      (show labels ⊆ (Finset.univ : Finset (Fin steps)) by simp)
  change Measure.map
      ((fun path : FinitePath State labels.card ↦
          (⟨labels.card, path⟩ : ClockedFiniteWord State)) ∘
        finitePathPrefix hlabels)
      (fixedStepPathPMF initial kernel steps).toMeasure = _
  rw [← Measure.map_map Measurable.of_discrete
    (measurable_finitePathPrefix hlabels)]
  rw [fixedStepPathPMF_map_prefix initial kernel hlabels]

/-! ## Fixed-count marked-time thinning -/

/-- One-label survival probability when a larger-horizon uniform label is
tested against the smaller horizon. -/
def survivorMass (larger smaller : ℝ≥0) : ℝ≥0∞ :=
  intervalTimeLaw larger (Set.Iic (smaller : ℝ))

/-- One-label late probability in the same split. -/
def lateMass (larger smaller : ℝ≥0) : ℝ≥0∞ :=
  intervalTimeLaw larger (Set.Ioi (smaller : ℝ))

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- For positive nested horizons, the one-label survivor probability is the
exact length ratio `S / T`. -/
theorem survivorMass_eq_ratio (larger smaller : ℝ≥0)
    (hsmaller : 0 < smaller) (hsmall : smaller ≤ larger) :
    survivorMass larger smaller =
      ((larger : ℝ≥0∞)⁻¹ * (smaller : ℝ≥0∞)) := by
  have hlarger : 0 < larger := hsmaller.trans_le hsmall
  rw [survivorMass, intervalTimeLaw, if_pos hlarger,
    cond_apply measurableSet_Ioc]
  rw [show Set.Ioc (0 : ℝ) (larger : ℝ) ∩ Set.Iic (smaller : ℝ) =
      Set.Ioc 0 (smaller : ℝ) by
    rw [Set.Ioc_inter_Iic]
    simp [hsmall]]
  simp [Real.volume_Ioc]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The complementary one-label late probability is the exact remaining
length ratio `(T - S) / T`. -/
theorem lateMass_eq_ratio (larger smaller : ℝ≥0)
    (hsmall : smaller ≤ larger) (hlarger : 0 < larger) :
    lateMass larger smaller =
      ((larger : ℝ≥0∞)⁻¹ * ((larger - smaller : ℝ≥0) : ℝ≥0∞)) := by
  rw [lateMass, intervalTimeLaw, if_pos hlarger,
    cond_apply measurableSet_Ioc]
  rw [Set.Ioc_inter_Ioi]
  simp only [sup_eq_right.mpr (show (0 : ℝ) ≤ (smaller : ℝ) by positivity)]
  simp only [Real.volume_Ioc, sub_zero]
  rw [← NNReal.coe_sub hsmall]
  simp only [ENNReal.ofReal_coe_nnreal]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The survivor and late marks form an exact Bernoulli split.  This is a law
of the auxiliary clock labels, not a state-increment independence claim. -/
theorem survivorMass_add_lateMass (larger smaller : ℝ≥0) :
    survivorMass larger smaller + lateMass larger smaller = 1 := by
  unfold survivorMass lateMass
  calc
    intervalTimeLaw larger (Set.Iic (smaller : ℝ)) +
        intervalTimeLaw larger (Set.Ioi (smaller : ℝ)) =
        intervalTimeLaw larger
          (Set.Iic (smaller : ℝ) ∪ Set.Ioi (smaller : ℝ)) :=
      (measure_union (Set.Iic_disjoint_Ioi le_rfl) measurableSet_Ioi).symm
    _ = intervalTimeLaw larger Set.univ := by rw [Set.Iic_union_Ioi]
    _ = 1 := measure_univ

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Conditional on survival, a larger-horizon uniform auxiliary label is
exactly uniform on the smaller interval. -/
theorem intervalTimeLaw_cond_Iic (larger smaller : ℝ≥0)
    (hsmaller : 0 < smaller) (hsmall : smaller ≤ larger) :
    (intervalTimeLaw larger)[|Set.Iic (smaller : ℝ)] =
      intervalTimeLaw smaller := by
  have hlarger : 0 < larger := hsmaller.trans_le hsmall
  rw [intervalTimeLaw, if_pos hlarger, intervalTimeLaw, if_pos hsmaller]
  rw [cond_cond_eq_cond_inter' measurableSet_Ioc measurableSet_Iic]
  · congr 1
    rw [Set.Ioc_inter_Iic]
    simp [hsmall]
  · simp [Real.volume_Ioc]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Every fixed survivor-label region has the product Bernoulli weight forced
by iid labeled times.  No label is treated as a transition identity. -/
theorem fixedCountTimeLaw_labelRegion
    (larger smaller : ℝ≥0) (steps : ℕ) (labels : Finset (Fin steps)) :
    fixedCountTimeLaw larger steps
        (labelRegion (smaller : ℝ) labels) =
      survivorMass larger smaller ^ labels.card *
        lateMass larger smaller ^ (steps - labels.card) := by
  classical
  have hregion : labelRegion (smaller : ℝ) labels =
      Set.univ.pi (fun i : Fin steps ↦
        if i ∈ labels then Set.Iic (smaller : ℝ) else Set.Ioi (smaller : ℝ)) := by
    ext times
    simp [labelRegion]
  rw [fixedCountTimeLaw, hregion, Measure.pi_pi]
  simp_rw [apply_ite]
  simp only [survivorMass, lateMass]
  rw [Finset.prod_ite]
  have hfilter :
      (Finset.univ.filter fun i : Fin steps ↦ i ∈ labels) = labels := by
    ext i
    simp
  rw [hfilter]
  have hcard := Finset.card_filter_add_card_filter_not
    (s := (Finset.univ : Finset (Fin steps))) (p := fun i ↦ i ∈ labels)
  rw [hfilter] at hcard
  simp only [Finset.card_univ, Fintype.card_fin] at hcard
  have hcomplement :
      (Finset.univ.filter fun i : Fin steps ↦ i ∉ labels).card =
        steps - labels.card := by
    omega
  simp only [Finset.prod_const]
  rw [hcomplement]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Raw-coordinate characterization of a survivor-label region. -/
theorem mem_labelRegion_iff_filter_eq {steps : ℕ} (horizon : ℝ)
    (labels : Finset (Fin steps)) (times : Fin steps → ℝ) :
    times ∈ labelRegion horizon labels ↔
      Finset.univ.filter (fun i ↦ times i ≤ horizon) = labels := by
  classical
  constructor
  · intro htimes
    apply Finset.ext
    intro i
    specialize htimes i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    by_cases hi : i ∈ labels
    · have hle : times i ≤ horizon := by
        rw [if_pos hi] at htimes
        exact htimes
      simp [hi, hle]
    · have hgt : horizon < times i := by
        rw [if_neg hi] at htimes
        exact htimes
      simp [hi, not_le.mpr hgt]
  · intro heq i
    have hmem : times i ≤ horizon ↔ i ∈ labels := by
      have := Finset.ext_iff.mp heq i
      simpa using this
    by_cases hi : i ∈ labels
    · rw [if_pos hi]
      exact hmem.mpr hi
    · rw [if_neg hi]
      exact lt_of_not_ge fun hle ↦ hi (hmem.mp hle)

/-- The event that exactly `survivors` of `steps` auxiliary labels occur by
the smaller horizon. -/
def fixedCountSurvivorEvent (smaller : ℝ≥0) (steps survivors : ℕ) :
    Set (Fin steps → ℝ) :=
  {times | (Finset.univ.filter fun i ↦ times i ≤ (smaller : ℝ)).card = survivors}

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem fixedCountSurvivorEvent_eq_biUnion_labelRegion
    (smaller : ℝ≥0) (steps survivors : ℕ) :
    fixedCountSurvivorEvent smaller steps survivors =
      ⋃ labels ∈ (Finset.univ : Finset (Fin steps)).powersetCard survivors,
        labelRegion (smaller : ℝ) labels := by
  classical
  ext times
  constructor
  · intro htimes
    let labels : Finset (Fin steps) :=
      Finset.univ.filter fun i ↦ times i ≤ (smaller : ℝ)
    have hcard : labels.card = survivors := htimes
    refine Set.mem_iUnion.2 ⟨labels, Set.mem_iUnion.2 ⟨?_, ?_⟩⟩
    · exact Finset.mem_powersetCard.2 ⟨by simp, hcard⟩
    · exact (mem_labelRegion_iff_filter_eq (smaller : ℝ) labels times).2 rfl
  · intro htimes
    obtain ⟨labels, htimes⟩ := Set.mem_iUnion.1 htimes
    obtain ⟨hlabels, hregion⟩ := Set.mem_iUnion.1 htimes
    obtain ⟨_hsubset, hcard⟩ := Finset.mem_powersetCard.1 hlabels
    show (Finset.univ.filter
      (fun i : Fin steps ↦ times i ≤ (smaller : ℝ))).card = survivors
    rw [(mem_labelRegion_iff_filter_eq
      (smaller : ℝ) labels times).1 hregion, hcard]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Conditional on a fixed total count, the number of surviving auxiliary
labels has the exact binomial mass.  This is the finite marked-Poisson
thinning coefficient used in the horizon-projectivity calculation. -/
theorem fixedCountTimeLaw_survivorEvent
    (larger smaller : ℝ≥0) (steps survivors : ℕ) :
    fixedCountTimeLaw larger steps
        (fixedCountSurvivorEvent smaller steps survivors) =
      (steps.choose survivors : ℝ≥0∞) *
        survivorMass larger smaller ^ survivors *
        lateMass larger smaller ^ (steps - survivors) := by
  classical
  rw [fixedCountSurvivorEvent_eq_biUnion_labelRegion]
  rw [measure_biUnion_finset]
  · calc
      (∑ labels ∈ (Finset.univ : Finset (Fin steps)).powersetCard survivors,
          fixedCountTimeLaw larger steps
            (labelRegion (smaller : ℝ) labels)) =
          ∑ _labels ∈ (Finset.univ : Finset (Fin steps)).powersetCard survivors,
            (survivorMass larger smaller ^ survivors *
              lateMass larger smaller ^ (steps - survivors)) := by
            apply Finset.sum_congr rfl
            intro labels hlabels
            have hcard := (Finset.mem_powersetCard.1 hlabels).2
            rw [fixedCountTimeLaw_labelRegion, hcard]
      _ = (steps.choose survivors : ℝ≥0∞) *
          survivorMass larger smaller ^ survivors *
          lateMass larger smaller ^ (steps - survivors) := by
            rw [Finset.sum_const]
            simp only [nsmul_eq_mul, Finset.card_powersetCard,
              Finset.card_univ, Fintype.card_fin]
            ring
  · intro first hfirst second hsecond hne
    change Disjoint (labelRegion (smaller : ℝ) first)
      (labelRegion (smaller : ℝ) second)
    rw [Set.disjoint_left]
    intro times hfirstTimes hsecondTimes
    have hfirstEq := (mem_labelRegion_iff_filter_eq
      (smaller : ℝ) first times).1 hfirstTimes
    have hsecondEq := (mem_labelRegion_iff_filter_eq
      (smaller : ℝ) second times).1 hsecondTimes
    exact hne (hfirstEq.symm.trans hsecondEq)
  · intro labels _hlabels
    exact measurableSet_labelRegion _ _

/-! ## Poisson/binomial coefficient cancellation -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The marked-Poisson thinning identity at one pair of survivor/late counts.
It exposes the exact coefficient cancellation: a Poisson total count followed
by iid Bernoulli marking has the same joint atom as two independent Poisson
counts. -/
theorem poisson_binomial_atom_factorization
    (survivorRate lateRate : ℝ≥0) (survivors late : ℕ)
    (hrate : 0 < survivorRate + lateRate) :
    (poissonMeasure (survivorRate + lateRate)).real {survivors + late} *
        ((survivors + late).choose survivors : ℝ) *
        ((survivorRate : ℝ) /
          (survivorRate + lateRate : ℝ)) ^ survivors *
        ((lateRate : ℝ) /
          (survivorRate + lateRate : ℝ)) ^ late =
      (poissonMeasure survivorRate).real {survivors} *
        (poissonMeasure lateRate).real {late} := by
  rw [poissonMeasure_real_singleton, poissonMeasure_real_singleton,
    poissonMeasure_real_singleton]
  have hrateReal : (survivorRate + lateRate : ℝ) ≠ 0 := by
    exact_mod_cast hrate.ne'
  have hexp :
      Real.exp (-((survivorRate + lateRate : ℝ≥0) : ℝ)) =
        Real.exp (-(survivorRate : ℝ)) * Real.exp (-(lateRate : ℝ)) := by
    calc
      Real.exp (-((survivorRate + lateRate : ℝ≥0) : ℝ)) =
          Real.exp (-(survivorRate : ℝ) + -(lateRate : ℝ)) := by
            congr 1
            push_cast
            ring
      _ = _ := Real.exp_add _ _
  rw [hexp, Nat.cast_add_choose ℝ]
  push_cast
  rw [div_pow, div_pow, pow_add]
  field_simp

/-- Honest scope boundary for this distributional bridge slice. -/
def timedFiniteWordLawProjectivityScope : String :=
  "exact fixed-step Markov prefix marginalization; exact iid label-region and survivor-count binomial masses; exact smaller-horizon conditional uniform label law; exact pointwise Poisson/binomial atom factorization; no completed dependent timed-word law equality yet, and no oscillator-state independent increments, restart, cadlag, tightness, or process convergence"

end

end TimedFiniteWordLawProjectivity

end Foundation.Rung0

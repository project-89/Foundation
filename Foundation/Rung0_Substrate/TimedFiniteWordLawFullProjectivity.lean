/-
Rung 0 — final distributional assembly for finite-horizon timed-word projectivity.

This module starts from the proved prefix and marked-Poisson ingredients and
handles the remaining dependent re-enumeration of survivor time coordinates.
Clock-label thinning remains distinct from oscillator-state increments.
-/
import Foundation.Rung0_Substrate.TimedFiniteWordLawProjectivity

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Nat ProbabilityTheory

namespace TimedFiniteWordLawFullProjectivity

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open InfiniteClockedFiniteShadow
open SparseOscillatorFluctuationTheorem
open TimedFiniteWordLaw
open TimedFiniteWordLawProjectivity
open TimedFiniteWordRestriction

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## Re-enumerated time-coordinate law on one survivor region -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measurable_selectLabelTimes {steps : ℕ} (labels : Finset (Fin steps)) :
    Measurable (selectLabelTimes labels) := by
  apply measurable_pi_lambda
  intro i
  exact measurable_pi_apply _

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- One surviving coordinate contributes its exact survivor mass times its
smaller-horizon uniform probability. -/
theorem intervalTimeLaw_apply_Iic_inter
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hsmall : smaller ≤ larger) (target : Set ℝ) :
    intervalTimeLaw larger (Set.Iic (smaller : ℝ) ∩ target) =
      survivorMass larger smaller * intervalTimeLaw smaller target := by
  calc
    intervalTimeLaw larger (Set.Iic (smaller : ℝ) ∩ target) =
        (intervalTimeLaw larger)[target | Set.Iic (smaller : ℝ)] *
          intervalTimeLaw larger (Set.Iic (smaller : ℝ)) :=
      (cond_mul_eq_inter measurableSet_Iic target
        (intervalTimeLaw larger)).symm
    _ = survivorMass larger smaller * intervalTimeLaw smaller target := by
      rw [intervalTimeLaw_cond_Iic larger smaller hsmaller hsmall]
      rw [mul_comm]
      rfl

/-- Coordinate side of the rectangle obtained by intersecting one fixed
survivor-label region with the preimage of a selected-coordinate rectangle. -/
def selectedRectangleSide {steps : ℕ} (smaller : ℝ≥0)
    (labels : Finset (Fin steps))
    (target : Fin labels.card → Set ℝ) (i : Fin steps) : Set ℝ :=
  if hi : i ∈ labels then
    Set.Iic (smaller : ℝ) ∩
      target ((labels.orderIsoOfFin rfl).symm ⟨i, hi⟩)
  else Set.Ioi (smaller : ℝ)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem labelRegion_inter_select_preimage_rectangle
    {steps : ℕ} (smaller : ℝ≥0) (labels : Finset (Fin steps))
    (target : Fin labels.card → Set ℝ) :
    labelRegion (smaller : ℝ) labels ∩
        selectLabelTimes labels ⁻¹' (Set.univ.pi target) =
      Set.univ.pi (selectedRectangleSide smaller labels target) := by
  classical
  ext times
  constructor
  · rintro ⟨hregion, htarget⟩ i _hi
    by_cases hi : i ∈ labels
    · rw [selectedRectangleSide, dif_pos hi]
      constructor
      · simpa [labelRegion, hi] using hregion i
      · let member : labels := ⟨i, hi⟩
        let rank : Fin labels.card := (labels.orderIsoOfFin rfl).symm member
        have hrank := htarget rank (Set.mem_univ rank)
        simpa [selectLabelTimes, member, rank] using hrank
    · rw [selectedRectangleSide, dif_neg hi]
      simpa [labelRegion, hi] using hregion i
  · intro hsides
    constructor
    · intro i
      have hiSide := hsides i (Set.mem_univ i)
      by_cases hi : i ∈ labels
      · rw [selectedRectangleSide, dif_pos hi] at hiSide
        simpa [labelRegion, hi] using hiSide.1
      · rw [selectedRectangleSide, dif_neg hi] at hiSide
        simpa [labelRegion, hi] using hiSide
    · intro rank _hrank
      let member : labels := labels.orderIsoOfFin rfl rank
      have hiSide := hsides member.1 (Set.mem_univ member.1)
      rw [selectedRectangleSide, dif_pos member.2] at hiSide
      have hinv : (labels.orderIsoOfFin rfl).symm member = rank := by
        simp [member]
      rw [hinv] at hiSide
      simpa [selectLabelTimes, member] using hiSide.2

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Exact numerator of the conditional selected-coordinate law.  This theorem
contains the re-enumeration algebra that is absent from scalar binomial
thinning alone. -/
theorem fixedCountTimeLaw_labelRegion_inter_select_preimage
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hsmall : smaller ≤ larger) (steps : ℕ)
    (labels : Finset (Fin steps)) (target : Fin labels.card → Set ℝ)
    (_htarget : ∀ i, MeasurableSet (target i)) :
    fixedCountTimeLaw larger steps
        (labelRegion (smaller : ℝ) labels ∩
          selectLabelTimes labels ⁻¹' (Set.univ.pi target)) =
      survivorMass larger smaller ^ labels.card *
        lateMass larger smaller ^ (steps - labels.card) *
        ∏ i, intervalTimeLaw smaller (target i) := by
  classical
  rw [labelRegion_inter_select_preimage_rectangle]
  rw [fixedCountTimeLaw, Measure.pi_pi]
  let p : Fin steps → Prop := fun i ↦ i ∈ labels
  let sideMass : Fin steps → ℝ≥0∞ := fun i ↦
    intervalTimeLaw larger (selectedRectangleSide smaller labels target i)
  have hsplit :
      (∏ i, sideMass i) =
        (∏ i ∈ (Finset.univ : Finset (Fin steps)) with p i, sideMass i) *
          ∏ i ∈ (Finset.univ : Finset (Fin steps)) with ¬p i, sideMass i := by
    exact (Finset.prod_filter_mul_prod_filter_not
      (Finset.univ : Finset (Fin steps)) p sideMass).symm
  change (∏ i, sideMass i) = _
  rw [hsplit]
  have hselectedFilter :
      (Finset.univ.filter p : Finset (Fin steps)) = labels := by
    ext i
    simp [p]
  rw [hselectedFilter]
  have hselected :
      (∏ i ∈ labels, sideMass i) =
        survivorMass larger smaller ^ labels.card *
          ∏ j, intervalTimeLaw smaller (target j) := by
    rw [← Finset.prod_coe_sort labels sideMass]
    calc
      (∏ i : labels, sideMass i) =
          ∏ i : labels, intervalTimeLaw larger
            (Set.Iic (smaller : ℝ) ∩
              target ((labels.orderIsoOfFin rfl).symm i)) := by
        apply Finset.prod_congr rfl
        intro i _hi
        simp [sideMass, selectedRectangleSide, i.property]
      _ = survivorMass larger smaller ^ labels.card *
          ∏ j, intervalTimeLaw smaller (target j) := by
        simp_rw [intervalTimeLaw_apply_Iic_inter
          larger smaller hsmaller hsmall]
        rw [Finset.prod_mul_distrib, Finset.prod_const]
        simp only [Finset.card_univ, Fintype.card_coe]
        congr 1
        exact (Fintype.prod_equiv (labels.orderIsoOfFin rfl)
          (fun j : Fin labels.card ↦ intervalTimeLaw smaller (target j))
          (fun i : labels ↦ intervalTimeLaw smaller
            (target ((labels.orderIsoOfFin rfl).symm i)))
          (fun j ↦ by simp)).symm
  rw [hselected]
  have hlateFilterCard :
      ((Finset.univ : Finset (Fin steps)).filter fun i ↦ ¬p i).card =
        steps - labels.card := by
    have hcard := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (Fin steps))) p
    rw [hselectedFilter] at hcard
    simp only [Finset.card_univ, Fintype.card_fin] at hcard
    omega
  have hlate :
      (∏ i ∈ (Finset.univ : Finset (Fin steps)) with ¬p i, sideMass i) =
        lateMass larger smaller ^ (steps - labels.card) := by
    calc
      (∏ i ∈ (Finset.univ : Finset (Fin steps)) with ¬p i, sideMass i) =
          ∏ _i ∈ (Finset.univ : Finset (Fin steps)) with ¬p _i,
            lateMass larger smaller := by
        apply Finset.prod_congr rfl
        intro i hi
        have hip : ¬p i := (Finset.mem_filter.1 hi).2
        have hiLabels : i ∉ labels := by simpa [p] using hip
        simp only [sideMass, selectedRectangleSide, dif_neg hiLabels]
        rfl
      _ = lateMass larger smaller ^ (steps - labels.card) := by
        simp only [Finset.prod_const, hlateFilterCard]
  rw [hlate]
  ring

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- On a positive strict interior split `0 < S < T`, conditioning on one
registered survivor-label set and then re-enumerating the survivors gives
exactly the iid smaller-horizon time law. -/
theorem fixedCountTimeLaw_cond_labelRegion_map_select
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hstrict : smaller < larger) (steps : ℕ)
    (labels : Finset (Fin steps)) :
    Measure.map (selectLabelTimes labels)
        ((fixedCountTimeLaw larger steps)[|
          labelRegion (smaller : ℝ) labels]) =
      fixedCountTimeLaw smaller labels.card := by
  have hsmall : smaller ≤ larger := hstrict.le
  have hsurvivorPos : 0 < survivorMass larger smaller := by
    rw [survivorMass_eq_ratio larger smaller hsmaller hsmall]
    exact ENNReal.mul_pos (ENNReal.inv_ne_zero.mpr (by simp))
      (ENNReal.coe_ne_zero.mpr hsmaller.ne')
  have hlatePos : 0 < lateMass larger smaller := by
    rw [lateMass_eq_ratio larger smaller hsmall (hsmaller.trans hstrict)]
    have hdiff : 0 < larger - smaller := tsub_pos_iff_lt.mpr hstrict
    exact ENNReal.mul_pos (ENNReal.inv_ne_zero.mpr (by simp))
      (ENNReal.coe_ne_zero.mpr hdiff.ne')
  let regionMass : ℝ≥0∞ :=
    survivorMass larger smaller ^ labels.card *
      lateMass larger smaller ^ (steps - labels.card)
  have hregionMassZero : regionMass ≠ 0 := by
    dsimp only [regionMass]
    positivity
  have hregionMassTop : regionMass ≠ ∞ := by
    dsimp only [regionMass]
    exact ENNReal.mul_ne_top
      (ENNReal.pow_ne_top (measure_ne_top (intervalTimeLaw larger) _))
      (ENNReal.pow_ne_top (measure_ne_top (intervalTimeLaw larger) _))
  change Measure.map (selectLabelTimes labels)
      ((fixedCountTimeLaw larger steps)[|labelRegion (smaller : ℝ) labels]) =
    Measure.pi (fun _ : Fin labels.card ↦ intervalTimeLaw smaller)
  symm
  apply Measure.pi_eq
  intro target htarget
  rw [Measure.map_apply (measurable_selectLabelTimes labels)
    (MeasurableSet.univ_pi htarget)]
  rw [cond_apply (measurableSet_labelRegion (smaller : ℝ) labels)]
  rw [fixedCountTimeLaw_labelRegion]
  rw [fixedCountTimeLaw_labelRegion_inter_select_preimage
    larger smaller hsmaller hsmall steps labels target htarget]
  change regionMass⁻¹ * (regionMass *
      ∏ i, intervalTimeLaw smaller (target i)) = _
  rw [← mul_assoc, ENNReal.inv_mul_cancel hregionMassZero hregionMassTop, one_mul]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Unconditioned fixed-region pushforward.  The scalar is the exact region
mass, so zero-mass regions are not silently normalized into probability laws. -/
theorem fixedCountTimeLaw_restrict_labelRegion_map_select
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hstrict : smaller < larger) (steps : ℕ)
    (labels : Finset (Fin steps)) :
    Measure.map (selectLabelTimes labels)
        ((fixedCountTimeLaw larger steps).restrict
          (labelRegion (smaller : ℝ) labels)) =
      (survivorMass larger smaller ^ labels.card *
        lateMass larger smaller ^ (steps - labels.card)) •
          fixedCountTimeLaw smaller labels.card := by
  let regionMass : ℝ≥0∞ :=
    survivorMass larger smaller ^ labels.card *
      lateMass larger smaller ^ (steps - labels.card)
  have hregionMassZero : regionMass ≠ 0 := by
    have hsmall : smaller ≤ larger := hstrict.le
    have hsurvivorPos : 0 < survivorMass larger smaller := by
      rw [survivorMass_eq_ratio larger smaller hsmaller hsmall]
      exact ENNReal.mul_pos (ENNReal.inv_ne_zero.mpr (by simp))
        (ENNReal.coe_ne_zero.mpr hsmaller.ne')
    have hlatePos : 0 < lateMass larger smaller := by
      rw [lateMass_eq_ratio larger smaller hsmall (hsmaller.trans hstrict)]
      have hdiff : 0 < larger - smaller := tsub_pos_iff_lt.mpr hstrict
      exact ENNReal.mul_pos (ENNReal.inv_ne_zero.mpr (by simp))
        (ENNReal.coe_ne_zero.mpr hdiff.ne')
    dsimp only [regionMass]
    positivity
  have hregionMassTop : regionMass ≠ ∞ := by
    dsimp only [regionMass]
    exact ENNReal.mul_ne_top
      (ENNReal.pow_ne_top (measure_ne_top (intervalTimeLaw larger) _))
      (ENNReal.pow_ne_top (measure_ne_top (intervalTimeLaw larger) _))
  have hmeasure :
      (fixedCountTimeLaw larger steps).restrict
          (labelRegion (smaller : ℝ) labels) =
        regionMass • ((fixedCountTimeLaw larger steps)[|
          labelRegion (smaller : ℝ) labels]) := by
    ext target htarget
    rw [Measure.restrict_apply htarget, Measure.smul_apply, smul_eq_mul]
    rw [cond_apply (measurableSet_labelRegion (smaller : ℝ) labels)]
    have hregion : fixedCountTimeLaw larger steps
        (labelRegion (smaller : ℝ) labels) = regionMass := by
      exact fixedCountTimeLaw_labelRegion larger smaller steps labels
    rw [hregion]
    calc
      fixedCountTimeLaw larger steps
          (target ∩ labelRegion (smaller : ℝ) labels) =
          fixedCountTimeLaw larger steps
            (labelRegion (smaller : ℝ) labels ∩ target) := by
            rw [Set.inter_comm]
      _ = 1 * fixedCountTimeLaw larger steps
            (labelRegion (smaller : ℝ) labels ∩ target) := by rw [one_mul]
      _ = (regionMass * regionMass⁻¹) * fixedCountTimeLaw larger steps
            (labelRegion (smaller : ℝ) labels ∩ target) := by
            rw [ENNReal.mul_inv_cancel hregionMassZero hregionMassTop]
      _ = regionMass * (regionMass⁻¹ * fixedCountTimeLaw larger steps
            (labelRegion (smaller : ℝ) labels ∩ target)) := by
            rw [mul_assoc]
  rw [hmeasure, Measure.map_smul]
  rw [fixedCountTimeLaw_cond_labelRegion_map_select
    larger smaller hsmaller hstrict steps labels]

/-! ## Fixed-word restriction through one survivor region -/

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- On one registered survivor-label region, genuine horizon restriction of
an attached timed word is the smaller-horizon attachment of the corresponding
chronological prefix, with the exact Bernoulli region mass.  The statement is
about auxiliary clock labels; it does not assert independent state
increments. -/
theorem attachTimes_labelRegion_map_restrictHorizon
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hstrict : smaller < larger) (word : ClockedFiniteWord State)
    (labels : Finset (Fin word.1)) :
    Measure.map (restrictHorizon (smaller : ℝ))
        (Measure.map (insertTimes word)
          ((fixedCountTimeLaw larger word.1).restrict
            (labelRegion (smaller : ℝ) labels))) =
      (survivorMass larger smaller ^ labels.card *
        lateMass larger smaller ^ (word.1 - labels.card)) •
          attachTimesKernel smaller (restrictedWordForLabels word labels) := by
  let shortWord : ClockedFiniteWord State :=
    ⟨labels.card, fun i ↦ word.2
      (Fin.castLE (Nat.succ_le_succ (by
        simpa using Finset.card_le_card
          (show labels ⊆ (Finset.univ : Finset (Fin word.1)) by simp))) i)⟩
  have hshort : restrictedWordForLabels word labels = shortWord := rfl
  rw [hshort]
  rw [Measure.map_map
    (measurable_restrictHorizon (State := State) (smaller : ℝ))
    (measurable_insertTimes word)]
  calc
    Measure.map (restrictHorizon (smaller : ℝ) ∘ insertTimes word)
        ((fixedCountTimeLaw larger word.1).restrict
          (labelRegion (smaller : ℝ) labels)) =
        Measure.map
          (fun times ↦ insertTimes shortWord (selectLabelTimes labels times))
          ((fixedCountTimeLaw larger word.1).restrict
            (labelRegion (smaller : ℝ) labels)) := by
          apply Measure.map_congr
          filter_upwards [ae_restrict_mem
            (μ := fixedCountTimeLaw larger word.1)
            (measurableSet_labelRegion (smaller : ℝ) labels)] with times htimes
          calc
            restrictHorizon (smaller : ℝ) (insertTimes word times) =
                restrictForLabels word labels times :=
              restrictHorizon_insertTimes_eq_restrictForLabels
                word (smaller : ℝ) labels times
                  ((mem_labelRegion_iff_survivorLabels_eq
                    word (smaller : ℝ) labels times).1 htimes)
            _ = insertTimes shortWord (selectLabelTimes labels times) := by
              rfl
    _ = Measure.map (insertTimes shortWord)
          (Measure.map (selectLabelTimes labels)
            ((fixedCountTimeLaw larger word.1).restrict
              (labelRegion (smaller : ℝ) labels))) := by
          rw [Measure.map_map
            (measurable_insertTimes shortWord)
            (measurable_selectLabelTimes labels)]
          rfl
    _ = Measure.map (insertTimes shortWord)
          ((survivorMass larger smaller ^ labels.card *
            lateMass larger smaller ^ (word.1 - labels.card)) •
              fixedCountTimeLaw smaller labels.card) := by
          rw [fixedCountTimeLaw_restrict_labelRegion_map_select
            larger smaller hsmaller hstrict word.1 labels]
    _ = (survivorMass larger smaller ^ labels.card *
          lateMass larger smaller ^ (word.1 - labels.card)) •
            Measure.map (insertTimes shortWord)
              (fixedCountTimeLaw smaller labels.card) := by
          rw [Measure.map_smul]
    _ = _ := by
      rw [attachTimesKernel_apply]

/-! ## Exact partition by all survivor-label sets -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem iUnion_labelRegion_eq_univ {steps : ℕ} (horizon : ℝ) :
    (⋃ labels : Finset (Fin steps), labelRegion horizon labels) = Set.univ := by
  classical
  apply Set.eq_univ_of_forall
  intro times
  apply Set.mem_iUnion.2
  refine ⟨Finset.univ.filter (fun i ↦ times i ≤ horizon), ?_⟩
  exact (mem_labelRegion_iff_filter_eq horizon _ times).2 rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem pairwise_disjoint_labelRegion {steps : ℕ} (horizon : ℝ) :
    Pairwise (fun first second : Finset (Fin steps) ↦
      Disjoint (labelRegion horizon first) (labelRegion horizon second)) := by
  classical
  intro first second hne
  rw [Set.disjoint_left]
  intro times hfirst hsecond
  have hfirstEq := (mem_labelRegion_iff_filter_eq
    horizon first times).1 hfirst
  have hsecondEq := (mem_labelRegion_iff_filter_eq
    horizon second times).1 hsecond
  exact hne (hfirstEq.symm.trans hsecondEq)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The iid fixed-count time law is the sum of its restrictions to all exact
survivor-label regions. -/
theorem fixedCountTimeLaw_eq_sum_restrict_labelRegion
    (larger smaller : ℝ≥0) (steps : ℕ) :
    fixedCountTimeLaw larger steps =
      Measure.sum (fun labels : Finset (Fin steps) ↦
        (fixedCountTimeLaw larger steps).restrict
          (labelRegion (smaller : ℝ) labels)) := by
  calc
    fixedCountTimeLaw larger steps =
        (fixedCountTimeLaw larger steps).restrict Set.univ := by simp
    _ = (fixedCountTimeLaw larger steps).restrict
        (⋃ labels : Finset (Fin steps),
          labelRegion (smaller : ℝ) labels) := by
          rw [iUnion_labelRegion_eq_univ]
    _ = _ := Measure.restrict_iUnion
      (pairwise_disjoint_labelRegion (smaller : ℝ))
      (fun labels ↦ measurableSet_labelRegion (smaller : ℝ) labels)

omit [Nonempty State] [DecidableEq State] in
/-- Fixed-word projectivity before averaging over the Poisson count and Markov
skeleton: restriction is the finite mixture over all surviving auxiliary-label
sets, each carrying its exact Bernoulli weight and the same chronological
prefix at a given survivor count. -/
theorem attachTimesKernel_map_restrictHorizon_eq_labelSum
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hstrict : smaller < larger) (word : ClockedFiniteWord State) :
    Measure.map (restrictHorizon (smaller : ℝ))
        (attachTimesKernel larger word) =
      Measure.sum (fun labels : Finset (Fin word.1) ↦
        (survivorMass larger smaller ^ labels.card *
          lateMass larger smaller ^ (word.1 - labels.card)) •
            attachTimesKernel smaller
              (restrictedWordForLabels word labels)) := by
  rw [attachTimesKernel_apply]
  rw [fixedCountTimeLaw_eq_sum_restrict_labelRegion larger smaller word.1]
  rw [Measure.map_sum (measurable_insertTimes word).aemeasurable]
  rw [Measure.map_sum
    (measurable_restrictHorizon (State := State) (smaller : ℝ)).aemeasurable]
  congr 1
  funext labels
  exact attachTimes_labelRegion_map_restrictHorizon
    larger smaller hsmaller hstrict word labels

/-! ## The remaining Poisson count convolution -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Pointwise marked-Poisson factorization specialized to a strict nested pair
of horizons.  This is still a clock-count law, not an independent-increment
claim for oscillator states. -/
theorem poisson_horizon_binomial_atom_factorization_real
    (frequency larger smaller : ℝ≥0) (hfrequency : 0 < frequency)
    (hsmaller : 0 < smaller) (hstrict : smaller < larger)
    (survivors late : ℕ) :
    (poissonClockCountLaw frequency larger).real {survivors + late} *
        ((survivors + late).choose survivors : ℝ) *
        (survivorMass larger smaller).toReal ^ survivors *
        (lateMass larger smaller).toReal ^ late =
      (poissonClockCountLaw frequency smaller).real {survivors} *
        (poissonClockCountLaw frequency (larger - smaller)).real {late} := by
  let survivorRate : ℝ≥0 := frequency * smaller
  let lateRate : ℝ≥0 := frequency * (larger - smaller)
  have hsum : survivorRate + lateRate = frequency * larger := by
    dsimp only [survivorRate, lateRate]
    rw [← mul_add, add_tsub_cancel_of_le hstrict.le]
  have hrate : 0 < survivorRate + lateRate := by
    rw [hsum]
    exact mul_pos hfrequency (hsmaller.trans hstrict)
  have hsumReal :
      (survivorRate : ℝ) + (lateRate : ℝ) =
        ((frequency * larger : ℝ≥0) : ℝ) := by
    exact_mod_cast hsum
  have hsurvivorRatio :
      (survivorRate : ℝ) / (survivorRate + lateRate : ℝ) =
        (survivorMass larger smaller).toReal := by
    rw [hsumReal, survivorMass_eq_ratio larger smaller hsmaller hstrict.le]
    simp only [ENNReal.toReal_mul, ENNReal.toReal_inv, ENNReal.coe_toReal]
    dsimp only [survivorRate]
    push_cast
    have hf : (frequency : ℝ) ≠ 0 := by exact_mod_cast hfrequency.ne'
    have hl : (larger : ℝ) ≠ 0 := by
      exact_mod_cast (hsmaller.trans hstrict).ne'
    field_simp [hf, hl]
  have hlateRatio :
      (lateRate : ℝ) / (survivorRate + lateRate : ℝ) =
        (lateMass larger smaller).toReal := by
    rw [hsumReal, lateMass_eq_ratio larger smaller hstrict.le
      (hsmaller.trans hstrict)]
    simp only [ENNReal.toReal_mul, ENNReal.toReal_inv, ENNReal.coe_toReal]
    dsimp only [lateRate]
    push_cast
    have hf : (frequency : ℝ) ≠ 0 := by exact_mod_cast hfrequency.ne'
    have hl : (larger : ℝ) ≠ 0 := by
      exact_mod_cast (hsmaller.trans hstrict).ne'
    field_simp [hf, hl]
  have hfactor := poisson_binomial_atom_factorization
    survivorRate lateRate survivors late hrate
  rw [hsurvivorRatio, hlateRatio, hsum] at hfactor
  simpa [poissonClockCountLaw, poissonClockParameter,
    survivorRate, lateRate] using hfactor

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- `ℝ≥0∞` form of the pointwise clock-count factorization used directly in
measure coefficients. -/
theorem poisson_horizon_binomial_atom_factorization
    (frequency larger smaller : ℝ≥0) (hfrequency : 0 < frequency)
    (hsmaller : 0 < smaller) (hstrict : smaller < larger)
    (survivors late : ℕ) :
    poissonClockCountLaw frequency larger {survivors + late} *
        ((survivors + late).choose survivors : ℝ≥0∞) *
        survivorMass larger smaller ^ survivors *
        lateMass larger smaller ^ late =
      poissonClockCountLaw frequency smaller {survivors} *
        poissonClockCountLaw frequency (larger - smaller) {late} := by
  have hleftTop :
      poissonClockCountLaw frequency larger {survivors + late} *
          ((survivors + late).choose survivors : ℝ≥0∞) *
          survivorMass larger smaller ^ survivors *
          lateMass larger smaller ^ late ≠ ∞ := by
    exact ENNReal.mul_ne_top
      (ENNReal.mul_ne_top
        (ENNReal.mul_ne_top
          (measure_ne_top (poissonClockCountLaw frequency larger) _)
          (by simp))
        (ENNReal.pow_ne_top
          (measure_ne_top (intervalTimeLaw larger) _)))
      (ENNReal.pow_ne_top
        (measure_ne_top (intervalTimeLaw larger) _))
  have hrightTop :
      poissonClockCountLaw frequency smaller {survivors} *
          poissonClockCountLaw frequency (larger - smaller) {late} ≠ ∞ := by
    exact ENNReal.mul_ne_top
      (measure_ne_top (poissonClockCountLaw frequency smaller) _)
      (measure_ne_top
        (poissonClockCountLaw frequency (larger - smaller)) _)
  apply (ENNReal.toReal_eq_toReal_iff' hleftTop hrightTop).mp
  simp only [ENNReal.toReal_mul, ENNReal.toReal_pow,
    ENNReal.toReal_natCast]
  exact poisson_horizon_binomial_atom_factorization_real
    frequency larger smaller hfrequency hsmaller hstrict survivors late

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Summing out every possible late count leaves exactly the smaller-horizon
Poisson singleton mass.  This closes the infinite scalar sum left by the
finite survivor-label partition. -/
theorem poisson_horizon_thinning_tsum
    (frequency larger smaller : ℝ≥0) (hfrequency : 0 < frequency)
    (hsmaller : 0 < smaller) (hstrict : smaller < larger)
    (survivors : ℕ) :
    (∑' late : ℕ,
      poissonClockCountLaw frequency larger {survivors + late} *
        ((survivors + late).choose survivors : ℝ≥0∞) *
        survivorMass larger smaller ^ survivors *
        lateMass larger smaller ^ late) =
      poissonClockCountLaw frequency smaller {survivors} := by
  have hlateTotal :
      (∑' late : ℕ,
        poissonClockCountLaw frequency (larger - smaller) {late}) = 1 := by
    simpa only [poissonClockCountPMF_apply] using
      PMF.tsum_coe (poissonClockCountPMF frequency (larger - smaller))
  calc
    (∑' late : ℕ,
      poissonClockCountLaw frequency larger {survivors + late} *
        ((survivors + late).choose survivors : ℝ≥0∞) *
        survivorMass larger smaller ^ survivors *
        lateMass larger smaller ^ late) =
        ∑' late : ℕ,
          poissonClockCountLaw frequency smaller {survivors} *
            poissonClockCountLaw frequency (larger - smaller) {late} := by
              apply tsum_congr
              intro late
              exact poisson_horizon_binomial_atom_factorization
                frequency larger smaller hfrequency hsmaller hstrict
                  survivors late
    _ = poissonClockCountLaw frequency smaller {survivors} *
          ∑' late : ℕ,
            poissonClockCountLaw frequency (larger - smaller) {late} := by
              rw [ENNReal.tsum_mul_left]
    _ = _ := by rw [hlateTotal, mul_one]

/-! ## Fixed-count timed mixtures -/

/-- The fixed-count timed law: first draw the normalized Markov skeleton of
the nominated length, then attach iid auxiliary time labels. -/
noncomputable def fixedCountTimedWordMeasure
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    Measure (TimedFiniteWord State) :=
  attachTimesKernel duration ∘ₘ
    Measure.map
      (fun path : FinitePath State steps ↦
        (⟨steps, path⟩ : ClockedFiniteWord State))
      (fixedStepPathPMF initial kernel steps).toMeasure

omit [Nonempty State] [DecidableEq State] in
/-- Marginalizing a longer normalized Markov skeleton through any fixed label
set and then attaching smaller-horizon times gives exactly the normalized
fixed-count timed law at the survivor count. -/
theorem attach_comp_map_restrictedWordForLabels
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ)
    (labels : Finset (Fin steps)) :
    attachTimesKernel duration ∘ₘ
        Measure.map
          (fun path : FinitePath State steps ↦
            restrictedWordForLabels
              (⟨steps, path⟩ : ClockedFiniteWord State) labels)
          (fixedStepPathPMF initial kernel steps).toMeasure =
      fixedCountTimedWordMeasure duration initial kernel labels.card := by
  unfold fixedCountTimedWordMeasure
  rw [fixedStepPathPMF_map_restrictedWordForLabels
    initial kernel steps labels]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem smul_measure_sum {α ι : Type*} [MeasurableSpace α] [Countable ι]
    (c : ℝ≥0∞) (μ : ι → Measure α) :
    c • Measure.sum μ = Measure.sum (fun i ↦ c • μ i) := by
  ext target htarget
  simp only [Measure.smul_apply, smul_eq_mul, Measure.sum_apply _ htarget]
  rw [ENNReal.tsum_mul_left]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measure_sum_smul {α ι : Type*} [MeasurableSpace α] [Countable ι]
    (c : ℝ≥0∞) (μ : ι → Measure α) :
    Measure.sum (fun i ↦ c • μ i) = c • Measure.sum μ :=
  (smul_measure_sum c μ).symm

omit [Nonempty State] [DecidableEq State] in
/-- Countable-source expansion for attaching times after a deterministic
clocked-word map. -/
theorem attach_comp_map_fixedStepPath_eq_sum
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ)
    (toWord : FinitePath State steps → ClockedFiniteWord State)
    (htoWord : Measurable toWord) :
    attachTimesKernel duration ∘ₘ
        Measure.map toWord (fixedStepPathPMF initial kernel steps).toMeasure =
      Measure.sum (fun path : FinitePath State steps ↦
        fixedStepPathPMF initial kernel steps path •
          attachTimesKernel duration (toWord path)) := by
  rw [← Measure.deterministic_comp_eq_map htoWord]
  rw [Measure.comp_assoc, Kernel.comp_deterministic_eq_comap]
  rw [Measure.comp_eq_sum_of_countable]
  congr 1
  funext path
  rw [(fixedStepPathPMF initial kernel steps).toMeasure_apply_singleton
    path (MeasurableSet.singleton path)]
  rfl

omit [Nonempty State] [DecidableEq State] in
/-- Exact projectivity at a fixed original clock count.  The random surviving
count remains visible as a finite sum over label sets. -/
theorem fixedCountTimedWordMeasure_map_restrictHorizon
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hstrict : smaller < larger)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    Measure.map (restrictHorizon (smaller : ℝ))
        (fixedCountTimedWordMeasure larger initial kernel steps) =
      Measure.sum (fun labels : Finset (Fin steps) ↦
        (survivorMass larger smaller ^ labels.card *
          lateMass larger smaller ^ (steps - labels.card)) •
            fixedCountTimedWordMeasure smaller initial kernel labels.card) := by
  let pack : FinitePath State steps → ClockedFiniteWord State :=
    fun path ↦ ⟨steps, path⟩
  have hpack : Measurable pack := Measurable.of_discrete
  have hrestricted (labels : Finset (Fin steps)) :
      Measure.sum (fun path : FinitePath State steps ↦
        fixedStepPathPMF initial kernel steps path •
          attachTimesKernel smaller
            (restrictedWordForLabels (pack path) labels)) =
        fixedCountTimedWordMeasure smaller initial kernel labels.card := by
    rw [← attach_comp_map_fixedStepPath_eq_sum
      smaller initial kernel steps
        (fun path ↦ restrictedWordForLabels (pack path) labels)
        Measurable.of_discrete]
    exact attach_comp_map_restrictedWordForLabels
      smaller initial kernel steps labels
  unfold fixedCountTimedWordMeasure
  change Measure.map (restrictHorizon (smaller : ℝ))
      (attachTimesKernel larger ∘ₘ
        Measure.map pack (fixedStepPathPMF initial kernel steps).toMeasure) = _
  rw [attach_comp_map_fixedStepPath_eq_sum
    larger initial kernel steps pack hpack]
  rw [Measure.map_sum
    (measurable_restrictHorizon (State := State) (smaller : ℝ)).aemeasurable]
  simp_rw [Measure.map_smul]
  simp_rw [attachTimesKernel_map_restrictHorizon_eq_labelSum
    larger smaller hsmaller hstrict]
  simp_rw [smul_measure_sum]
  simp only [pack]
  rw [Measure.sum_comm (fun path : FinitePath State steps ↦
    fun labels : Finset (Fin steps) ↦
      fixedStepPathPMF initial kernel steps path •
        ((survivorMass larger smaller ^ labels.card *
            lateMass larger smaller ^ (steps - labels.card)) •
          attachTimesKernel smaller
            (restrictedWordForLabels
              (⟨steps, path⟩ : ClockedFiniteWord State) labels)))]
  congr 1
  funext labels
  calc
    Measure.sum (fun path : FinitePath State steps ↦
        fixedStepPathPMF initial kernel steps path •
          ((survivorMass larger smaller ^ labels.card *
              lateMass larger smaller ^ (steps - labels.card)) •
            attachTimesKernel smaller
              (restrictedWordForLabels (pack path) labels))) =
        Measure.sum (fun path : FinitePath State steps ↦
          (survivorMass larger smaller ^ labels.card *
              lateMass larger smaller ^ (steps - labels.card)) •
            (fixedStepPathPMF initial kernel steps path •
              attachTimesKernel smaller
                (restrictedWordForLabels (pack path) labels))) := by
          congr 1
          funext path
          rw [smul_comm]
    _ = (survivorMass larger smaller ^ labels.card *
          lateMass larger smaller ^ (steps - labels.card)) •
        Measure.sum (fun path : FinitePath State steps ↦
          fixedStepPathPMF initial kernel steps path •
            attachTimesKernel smaller
              (restrictedWordForLabels (pack path) labels)) := by
          rw [measure_sum_smul]
    _ = _ := by
      exact congrArg
        (fun μ : Measure (TimedFiniteWord State) ↦
          (survivorMass larger smaller ^ labels.card *
            lateMass larger smaller ^ (steps - labels.card)) • μ)
        (hrestricted labels)

/-- Honest scope boundary for this final finite-count assembly slice. -/
def timedFiniteWordLawFullProjectivityScope : String :=
  "exact selected-coordinate pushforward on every strict-interior survivor-label region; exact fixed-word mixture over all registered label sets; exact strict-interior Poisson thinning atom factorization and late-count infinite sum; exact fixed-count timed-law projectivity after Markov suffix marginalization; the final interchange and reindexing of the all-count Poisson mixture is not yet assembled, and no oscillator-state independent increments, restart, cadlag realization, tightness, or process-convergence claim"

end

end TimedFiniteWordLawFullProjectivity

end Foundation.Rung0

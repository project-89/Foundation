/-
Rung 0 — the first nontrivial order-statistics chamber.

At two arrivals the argument can no longer hide in a unique coordinate:
the square of iid labels splits into two permutation chambers, their common
diagonal is null, and the exponential waiting-time chart is an additive
shear onto the strictly ordered chamber.  This file develops those facts
as measure equalities; no conditional-law receipt is stored.
-/
import Foundation.Rung0_Substrate.OrderedArrivalOrderStatistics

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped ENNReal NNReal ProbabilityTheory

namespace OrderedArrivalOrderStatistics

open ClockedOscillatorIncrementBound
open InfiniteClockedFiniteShadow
open InfiniteClockedMarkovProcess
open OrderedArrivalFiniteShadow
open TimedFiniteWordLaw

noncomputable section

/-! ## Two coordinates and their permutation chambers -/

/-- A pair written as a two-coordinate tuple. -/
def twoTime (first second : ℝ) : Fin 2 → ℝ :=
  Fin.cases first (Fin.cases second fun i ↦ i.elim0)

@[simp]
theorem twoTime_zero (first second : ℝ) : twoTime first second 0 = first := rfl

@[simp]
theorem twoTime_one (first second : ℝ) : twoTime first second 1 = second := rfl

theorem measurable_twoTime :
    Measurable (fun pair : ℝ × ℝ ↦ twoTime pair.1 pair.2) := by
  apply measurable_pi_lambda
  intro i
  refine Fin.cases ?_ (fun j ↦ Fin.cases ?_ (fun k ↦ k.elim0) j) i
  · exact measurable_fst
  · exact measurable_snd

theorem monotone_twoTime_iff (first second : ℝ) :
    Monotone (twoTime first second) ↔ first ≤ second := by
  rw [Fin.monotone_iff_le_succ]
  constructor
  · intro h
    simpa using h 0
  · intro h i
    have hi : i = 0 := Fin.eq_zero i
    simpa [hi] using h

/-- Sorting two coordinates is the identity on the upper chamber and the
swap on the lower chamber.  The weak comparison makes the formula agree
with the stable tie rule on the diagonal. -/
theorem sortedTimes_twoTime (first second : ℝ) :
    sortedTimes (twoTime first second) =
      if first ≤ second then twoTime first second else twoTime second first := by
  by_cases horder : first ≤ second
  · rw [if_pos horder]
    unfold sortedTimes
    rw [(Tuple.sort_eq_refl_iff_monotone).2
      ((monotone_twoTime_iff first second).2 horder)]
    rfl
  · rw [if_neg horder]
    have hreverse : second ≤ first := (not_le.mp horder).le
    have hmono : Monotone (twoTime second first) :=
      (monotone_twoTime_iff second first).2 hreverse
    have hswap :
        twoTime first second ∘ Equiv.swap (0 : Fin 2) 1 =
          twoTime second first := by
      funext i
      fin_cases i <;> rfl
    have hsorted := Tuple.unique_monotone
      (f := twoTime first second)
      (σ := Equiv.swap (0 : Fin 2) 1)
      (τ := Tuple.sort (twoTime first second))
      (hswap.symm ▸ hmono) (Tuple.monotone_sort _)
    exact hsorted.symm.trans hswap

/-- Stable sorting transported to the pair carrier. -/
def sortedPair (pair : ℝ × ℝ) : ℝ × ℝ :=
  if pair.1 ≤ pair.2 then pair else (pair.2, pair.1)

theorem measurable_sortedPair : Measurable sortedPair := by
  exact Measurable.ite (measurableSet_le measurable_fst measurable_snd)
    measurable_id (measurable_snd.prodMk measurable_fst)

theorem sortedPair_eq_finTwoArrow (pair : ℝ × ℝ) :
    sortedPair pair = MeasurableEquiv.finTwoArrow
      (sortedTimes (twoTime pair.1 pair.2)) := by
  rw [sortedTimes_twoTime]
  by_cases horder : pair.1 ≤ pair.2 <;> simp [sortedPair, horder]

def orderedPairSet : Set (ℝ × ℝ) := {pair | pair.1 ≤ pair.2}

def strictOrderedPairSet : Set (ℝ × ℝ) := {pair | pair.1 < pair.2}

def reversePairSet : Set (ℝ × ℝ) := {pair | pair.2 < pair.1}

def pairDiagonal : Set (ℝ × ℝ) := {pair | pair.1 = pair.2}

theorem measurableSet_orderedPairSet : MeasurableSet orderedPairSet :=
  measurableSet_le measurable_fst measurable_snd

theorem measurableSet_strictOrderedPairSet : MeasurableSet strictOrderedPairSet :=
  (measurable_fst.lt measurable_snd).setOf

theorem measurableSet_reversePairSet : MeasurableSet reversePairSet :=
  (measurable_snd.lt measurable_fst).setOf

theorem measurableSet_pairDiagonal : MeasurableSet pairDiagonal :=
  (measurable_fst.eq measurable_snd).setOf

/-- The diagonal of a product of an atomless real measure with itself is
null.  This is the only point where weak versus strict ordering matters. -/
theorem prod_pairDiagonal_null (μ : Measure ℝ) [SFinite μ]
    (hnoAtoms : ∀ point : ℝ, μ {point} = 0) :
    (μ.prod μ) pairDiagonal = 0 := by
  apply Measure.measure_prod_null_of_ae_null measurableSet_pairDiagonal
  filter_upwards [] with first
  have hfiber : Prod.mk first ⁻¹' pairDiagonal = {first} := by
    ext second
    simp [pairDiagonal, eq_comm]
  simp [hfiber, hnoAtoms]

/-- The stable-sort pushforward of an atomless iid pair is two identical
copies of the weakly ordered chamber.  The proof explicitly partitions the
two permutation chambers and removes only the null diagonal. -/
theorem map_sortedPair_prod (μ : Measure ℝ) [SFinite μ]
    (hnoAtoms : ∀ point : ℝ, μ {point} = 0) :
    Measure.map sortedPair (μ.prod μ) =
      (μ.prod μ).restrict orderedPairSet +
        (μ.prod μ).restrict orderedPairSet := by
  apply Measure.ext
  intro target htarget
  let upper : Set (ℝ × ℝ) := orderedPairSet ∩ target
  let lower : Set (ℝ × ℝ) :=
    reversePairSet ∩ Prod.swap ⁻¹' target
  let strictUpper : Set (ℝ × ℝ) := strictOrderedPairSet ∩ target
  let diagonalTarget : Set (ℝ × ℝ) := pairDiagonal ∩ target
  have hupper : MeasurableSet upper := measurableSet_orderedPairSet.inter htarget
  have hlower : MeasurableSet lower := measurableSet_reversePairSet.inter
    (htarget.preimage measurable_swap)
  have hstrictUpper : MeasurableSet strictUpper :=
    measurableSet_strictOrderedPairSet.inter htarget
  have hdiagonalTarget : MeasurableSet diagonalTarget :=
    measurableSet_pairDiagonal.inter htarget
  have hpreimage : sortedPair ⁻¹' target = upper ∪ lower := by
    ext pair
    by_cases horder : pair.1 ≤ pair.2
    · simp [sortedPair, upper, lower, orderedPairSet, reversePairSet,
        horder, not_lt_of_ge horder]
    · have hreverse : pair.2 < pair.1 := lt_of_not_ge horder
      simp [sortedPair, upper, lower, orderedPairSet, reversePairSet,
        horder, hreverse]
      rfl
  have hdisjoint : Disjoint upper lower := by
    rw [Set.disjoint_left]
    intro pair hpair_upper hpair_lower
    have hupper_order : pair.1 ≤ pair.2 := by
      simpa [orderedPairSet] using hpair_upper.1
    have hlower_order : pair.2 < pair.1 := by
      simpa [reversePairSet] using hpair_lower.1
    exact (not_lt_of_ge hupper_order) hlower_order
  have hlower_eq : (μ.prod μ) lower = (μ.prod μ) strictUpper := by
    calc
      (μ.prod μ) lower =
          Measure.map Prod.swap (μ.prod μ) strictUpper := by
        rw [Measure.map_apply measurable_swap hstrictUpper]
        congr 1
      _ = (μ.prod μ) strictUpper := by rw [Measure.prod_swap]
  have hupper_decomp : upper = strictUpper ∪ diagonalTarget := by
    ext pair
    change (pair.1 ≤ pair.2 ∧ pair ∈ target) ↔
      (pair.1 < pair.2 ∧ pair ∈ target) ∨
        (pair.1 = pair.2 ∧ pair ∈ target)
    constructor
    · intro h
      rcases lt_or_eq_of_le h.1 with hlt | heq
      · exact Or.inl ⟨hlt, h.2⟩
      · exact Or.inr ⟨heq, h.2⟩
    · rintro (hstrict | hdiag)
      · exact ⟨hstrict.1.le, hstrict.2⟩
      · exact ⟨hdiag.1.le, hdiag.2⟩
  have hstrict_diag_disjoint : Disjoint strictUpper diagonalTarget := by
    rw [Set.disjoint_left]
    intro pair hstrict hdiag
    exact hstrict.1.ne hdiag.1
  have hdiag_zero : (μ.prod μ) diagonalTarget = 0 :=
    measure_mono_null inter_subset_left (prod_pairDiagonal_null μ hnoAtoms)
  have hupper_eq : (μ.prod μ) upper = (μ.prod μ) strictUpper := by
    rw [hupper_decomp, measure_union hstrict_diag_disjoint hdiagonalTarget,
      hdiag_zero, add_zero]
  rw [Measure.map_apply measurable_sortedPair htarget, hpreimage,
    measure_union hdisjoint hlower, hlower_eq, ← hupper_eq,
    Measure.add_apply, Measure.restrict_apply htarget,
    show upper = target ∩ orderedPairSet from inter_comm _ _]

/-! ## Transport from labeled two-tuples -/

@[simp]
theorem finTwoArrow_twoTime (first second : ℝ) :
    MeasurableEquiv.finTwoArrow (twoTime first second) = (first, second) := rfl

theorem twoTime_finTwoArrow (times : Fin 2 → ℝ) :
    twoTime (MeasurableEquiv.finTwoArrow times).1
        (MeasurableEquiv.finTwoArrow times).2 = times := by
  funext i
  fin_cases i <;> rfl

theorem sortedPair_finTwoArrow (times : Fin 2 → ℝ) :
    sortedPair (MeasurableEquiv.finTwoArrow times) =
      MeasurableEquiv.finTwoArrow (sortedTimes times) := by
  rw [← twoTime_finTwoArrow times]
  exact sortedPair_eq_finTwoArrow _

theorem intervalTimeLaw_singleton_zero (duration : ℝ≥0)
    (hduration : 0 < duration) (point : ℝ) :
    intervalTimeLaw duration {point} = 0 := by
  rw [intervalTimeLaw, if_pos hduration,
    ProbabilityTheory.cond_apply' (MeasurableSet.singleton point)]
  have hinter : volume (Set.Ioc 0 (duration : ℝ) ∩ {point}) = 0 :=
    measure_mono_null inter_subset_right Real.volume_singleton
  simp [hinter]

theorem map_finTwoArrow_fixedCountTimeLaw_two (duration : ℝ≥0) :
    Measure.map MeasurableEquiv.finTwoArrow
        (fixedCountTimeLaw duration 2) =
      (intervalTimeLaw duration).prod (intervalTimeLaw duration) := by
  simpa [fixedCountTimeLaw] using
    (measurePreserving_finTwoArrow (intervalTimeLaw duration)).map_eq

/-- On a positive horizon, the sorted two-label fiber is exactly two copies
of the ordered chamber after transport to the pair carrier. -/
theorem map_finTwoArrow_sorted_fixedCountTimeLaw_two
    (duration : ℝ≥0) (hduration : 0 < duration) :
    Measure.map MeasurableEquiv.finTwoArrow
        (Measure.map sortedTimes (fixedCountTimeLaw duration 2)) =
      ((intervalTimeLaw duration).prod (intervalTimeLaw duration)).restrict
          orderedPairSet +
        ((intervalTimeLaw duration).prod (intervalTimeLaw duration)).restrict
          orderedPairSet := by
  calc
    Measure.map MeasurableEquiv.finTwoArrow
        (Measure.map sortedTimes (fixedCountTimeLaw duration 2)) =
        Measure.map
          (MeasurableEquiv.finTwoArrow ∘ sortedTimes)
          (fixedCountTimeLaw duration 2) :=
      Measure.map_map MeasurableEquiv.finTwoArrow.measurable
        measurable_sortedTimes
    _ = Measure.map
        (sortedPair ∘ MeasurableEquiv.finTwoArrow)
        (fixedCountTimeLaw duration 2) := by
      congr 1
      funext times
      exact (sortedPair_finTwoArrow times).symm
    _ = Measure.map sortedPair
        (Measure.map MeasurableEquiv.finTwoArrow
          (fixedCountTimeLaw duration 2)) :=
      (Measure.map_map measurable_sortedPair
        MeasurableEquiv.finTwoArrow.measurable).symm
    _ = Measure.map sortedPair
        ((intervalTimeLaw duration).prod (intervalTimeLaw duration)) := by
      rw [map_finTwoArrow_fixedCountTimeLaw_two]
    _ = _ := map_sortedPair_prod (intervalTimeLaw duration)
      (intervalTimeLaw_singleton_zero duration hduration)

/-! ## The common ordered-simplex carrier -/

def intervalSquare (duration : ℝ) : Set (ℝ × ℝ) :=
  Set.Ioc 0 duration ×ˢ Set.Ioc 0 duration

def orderedIntervalPairSet (duration : ℝ) : Set (ℝ × ℝ) :=
  orderedPairSet ∩ intervalSquare duration

theorem measurableSet_intervalSquare (duration : ℝ) :
    MeasurableSet (intervalSquare duration) :=
  measurableSet_Ioc.prod measurableSet_Ioc

theorem measurableSet_orderedIntervalPairSet (duration : ℝ) :
    MeasurableSet (orderedIntervalPairSet duration) :=
  measurableSet_orderedPairSet.inter (measurableSet_intervalSquare duration)

/-- Constant-density Lebesgue measure on the ordered two-point simplex.
The coefficient is the exact exponential-arrival density after the survival
factor cancels. -/
noncomputable def twoArrivalLebesgueMeasure (frequency time : ℝ) :
    Measure (ℝ × ℝ) :=
  ENNReal.ofReal
      (frequency ^ 2 * Real.exp (-(frequency * time))) •
    (volume.prod volume).restrict (orderedIntervalPairSet time)

/-- Two conditioned interval coordinates, restricted to their ordered
chamber, are the raw Lebesgue simplex scaled by `T⁻²`. -/
theorem intervalTimeLaw_prod_restrict_ordered
    (duration : ℝ≥0) (hduration : 0 < duration) :
    ((intervalTimeLaw duration).prod (intervalTimeLaw duration)).restrict
        orderedPairSet =
      ((ENNReal.ofReal (duration : ℝ))⁻¹ *
          (ENNReal.ofReal (duration : ℝ))⁻¹) •
        (volume.prod volume).restrict
          (orderedIntervalPairSet (duration : ℝ)) := by
  rw [intervalTimeLaw, if_pos hduration]
  unfold ProbabilityTheory.cond
  rw [Measure.prod_smul_left, Measure.prod_smul_right, smul_smul,
    Measure.prod_restrict, Measure.restrict_smul,
    Measure.restrict_restrict measurableSet_orderedPairSet,
    Real.volume_Ioc]
  simp only [sub_zero]
  rfl

/-- After forgetting tuple syntax through `finTwoArrow`, the Poisson-weighted
sorted iid two-label fiber is exactly the constant-density ordered simplex. -/
theorem map_finTwoArrow_poissonWeightedSortedTimeMeasure_two
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (hduration : 0 < duration) :
    Measure.map MeasurableEquiv.finTwoArrow
        (poissonWeightedSortedTimeMeasure frequency duration 2) =
      twoArrivalLebesgueMeasure (frequency : ℝ) (duration : ℝ) := by
  rw [poissonWeightedSortedTimeMeasure, Measure.map_smul,
    map_finTwoArrow_sorted_fixedCountTimeLaw_two duration hduration,
    smul_add, intervalTimeLaw_prod_restrict_ordered duration hduration]
  apply Measure.ext
  intro target htarget
  rw [twoArrivalLebesgueMeasure]
  simp only [Measure.add_apply, Measure.smul_apply, smul_eq_mul]
  rw [poissonClockCountLaw, poissonClockParameter, poissonMeasure_singleton]
  simp only [Nat.factorial_two, Nat.cast_ofNat, NNReal.coe_mul]
  have hduration_real : 0 < (duration : ℝ) := NNReal.coe_pos.mpr hduration
  have hduration_ofReal_ne : ENNReal.ofReal (duration : ℝ) ≠ 0 :=
    (ENNReal.ofReal_pos.mpr hduration_real).ne'
  have hduration_ofReal_ne_top : ENNReal.ofReal (duration : ℝ) ≠ ∞ :=
    ENNReal.ofReal_ne_top
  rw [← add_mul]
  have htwo_cancel :
      ENNReal.ofReal
          (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
            ((frequency : ℝ) * (duration : ℝ)) ^ 2 / 2) +
        ENNReal.ofReal
          (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
            ((frequency : ℝ) * (duration : ℝ)) ^ 2 / 2) =
      ENNReal.ofReal
          (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
            ((frequency : ℝ) * (duration : ℝ)) ^ 2) := by
    have hhalf_nonneg :
        0 ≤ Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
          ((frequency : ℝ) * (duration : ℝ)) ^ 2 / 2 := by positivity
    rw [← ENNReal.ofReal_add hhalf_nonneg hhalf_nonneg]
    congr 1
    ring
  rw [htwo_cancel]
  have hweight_nonneg :
      0 ≤ Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
        ((frequency : ℝ) * (duration : ℝ)) ^ 2 := by positivity
  have hcoefficient :
      ENNReal.ofReal
          (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
            ((frequency : ℝ) * (duration : ℝ)) ^ 2) *
          (ENNReal.ofReal (duration : ℝ))⁻¹ *
          (ENNReal.ofReal (duration : ℝ))⁻¹ =
        ENNReal.ofReal
          ((frequency : ℝ) ^ 2 *
            Real.exp (-((frequency : ℝ) * (duration : ℝ)))) := by
    rw [← ENNReal.ofReal_inv_of_pos hduration_real,
      ← ENNReal.ofReal_mul hweight_nonneg]
    have hweight_duration_nonneg :
        0 ≤ (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
          ((frequency : ℝ) * (duration : ℝ)) ^ 2) *
            (duration : ℝ)⁻¹ := by positivity
    rw [← ENNReal.ofReal_mul hweight_duration_nonneg]
    congr 1
    field_simp
  calc
    ENNReal.ofReal
          (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
            ((frequency : ℝ) * (duration : ℝ)) ^ 2) *
        (((ENNReal.ofReal (duration : ℝ))⁻¹ *
          (ENNReal.ofReal (duration : ℝ))⁻¹) *
          ((volume.prod volume).restrict
            (orderedIntervalPairSet (duration : ℝ))) target) =
        (ENNReal.ofReal
            (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
              ((frequency : ℝ) * (duration : ℝ)) ^ 2) *
            (ENNReal.ofReal (duration : ℝ))⁻¹ *
            (ENNReal.ofReal (duration : ℝ))⁻¹) *
          ((volume.prod volume).restrict
            (orderedIntervalPairSet (duration : ℝ))) target := by
      ac_rfl
    _ = _ := by rw [hcoefficient]

/-! ## The exponential waiting-time shear -/

def strictOrderedIntervalPairSet (time : ℝ) : Set (ℝ × ℝ) :=
  strictOrderedPairSet ∩ intervalSquare time

theorem measurableSet_strictOrderedIntervalPairSet (time : ℝ) :
    MeasurableSet (strictOrderedIntervalPairSet time) :=
  measurableSet_strictOrderedPairSet.inter (measurableSet_intervalSquare time)

/-- The additive shear from positive waiting times `(w₁,w₂)` to arrival
times `(w₁,w₁+w₂)`. -/
def arrivalShear : ℝ × ℝ → ℝ × ℝ :=
  MeasurableEquiv.shearAddRight ℝ

theorem measurable_arrivalShear : Measurable arrivalShear := by
  exact (MeasurableEquiv.shearAddRight ℝ).measurable

@[simp]
theorem arrivalShear_apply (pair : ℝ × ℝ) :
    arrivalShear pair = (pair.1, pair.1 + pair.2) := rfl

/-- Waiting-time triangle whose shear is the strict ordered arrival simplex. -/
def waitTriangle (time : ℝ) : Set (ℝ × ℝ) :=
  arrivalShear ⁻¹' strictOrderedIntervalPairSet time

theorem measurableSet_waitTriangle (time : ℝ) :
    MeasurableSet (waitTriangle time) :=
  (measurableSet_strictOrderedIntervalPairSet time).preimage
    measurable_arrivalShear

theorem mem_waitTriangle_iff (time : ℝ) (pair : ℝ × ℝ) :
    pair ∈ waitTriangle time ↔
      pair.1 ∈ Set.Ioc 0 time ∧ pair.2 ∈ Set.Ioc 0 (time - pair.1) := by
  simp only [waitTriangle, strictOrderedIntervalPairSet,
    strictOrderedPairSet, intervalSquare, Set.mem_preimage,
    Set.mem_inter_iff, Set.mem_setOf_eq, Set.mem_prod,
    Set.mem_Ioc, arrivalShear_apply]
  constructor
  · rintro ⟨horder, ⟨hfirst_pos, hfirst_le⟩,
      ⟨_hsum_pos, hsum_le⟩⟩
    exact ⟨⟨hfirst_pos, hfirst_le⟩,
      ⟨by linarith, by linarith⟩⟩
  · rintro ⟨⟨hfirst_pos, hfirst_le⟩,
      ⟨hsecond_pos, hsecond_le⟩⟩
    exact ⟨by linarith, ⟨hfirst_pos, hfirst_le⟩,
      ⟨by linarith, by linarith⟩⟩

/-- Weak and strict ordered interval chambers differ only on the null
diagonal under planar Lebesgue measure. -/
theorem restrict_strictOrderedInterval_eq_orderedInterval (time : ℝ) :
    (volume.prod volume).restrict (strictOrderedIntervalPairSet time) =
      (volume.prod volume).restrict (orderedIntervalPairSet time) := by
  apply Measure.restrict_congr_set
  have hdiag_zero : (volume.prod volume) pairDiagonal = 0 :=
    prod_pairDiagonal_null volume (fun _ ↦ Real.volume_singleton)
  have hnotdiag : ∀ᵐ pair ∂(volume.prod volume), pair ∉ pairDiagonal := by
    rw [ae_iff]
    rw [show {pair : ℝ × ℝ | ¬ pair ∉ pairDiagonal} = pairDiagonal by
      ext pair
      simp]
    exact hdiag_zero
  filter_upwards [hnotdiag] with pair hpair
  apply propext
  change (pair.1 < pair.2 ∧ pair ∈ intervalSquare time) ↔
    (pair.1 ≤ pair.2 ∧ pair ∈ intervalSquare time)
  constructor
  · exact fun h ↦ ⟨h.1.le, h.2⟩
  · intro h
    exact ⟨lt_of_le_of_ne h.1 (by
      simpa [pairDiagonal] using hpair), h.2⟩

/-- The waiting-time shear preserves planar Lebesgue measure and carries the
waiting triangle exactly onto the weak ordered arrival chamber, after the
null diagonal is removed. -/
theorem map_arrivalShear_restrict_waitTriangle (time : ℝ) :
    Measure.map arrivalShear
        ((volume.prod volume).restrict (waitTriangle time)) =
      (volume.prod volume).restrict (orderedIntervalPairSet time) := by
  let e : (ℝ × ℝ) ≃ᵐ (ℝ × ℝ) := MeasurableEquiv.shearAddRight ℝ
  have hpreserving :
      MeasurePreserving arrivalShear (volume.prod volume)
        (volume.prod volume) := by
    change MeasurePreserving (fun pair : ℝ × ℝ ↦
      (pair.1, pair.1 + pair.2)) (volume.prod volume)
        (volume.prod volume)
    exact measurePreserving_prod_add
      (μ := (volume : Measure ℝ)) (ν := (volume : Measure ℝ))
  calc
    Measure.map arrivalShear
        ((volume.prod volume).restrict (waitTriangle time)) =
        Measure.map e
          ((volume.prod volume).restrict
            (e ⁻¹' strictOrderedIntervalPairSet time)) := by rfl
    _ = (Measure.map e (volume.prod volume)).restrict
        (strictOrderedIntervalPairSet time) :=
      (e.restrict_map (volume.prod volume)
        (strictOrderedIntervalPairSet time)).symm
    _ = (volume.prod volume).restrict
        (strictOrderedIntervalPairSet time) := by
      rw [show Measure.map e (volume.prod volume) = volume.prod volume by
        simpa [e, arrivalShear] using hpreserving.map_eq]
    _ = _ := restrict_strictOrderedInterval_eq_orderedInterval time

/-! ## Renewal recurrence on the same simplex -/

def renewalJointEvent (time : ℝ) (target : Set (ℝ × ℝ)) :
    Set (ℝ × ℝ) :=
  waitTriangle time ∩ arrivalShear ⁻¹' target

theorem measurableSet_renewalJointEvent (time : ℝ)
    {target : Set (ℝ × ℝ)} (htarget : MeasurableSet target) :
    MeasurableSet (renewalJointEvent time target) :=
  (measurableSet_waitTriangle time).inter
    (htarget.preimage measurable_arrivalShear)

theorem renewalJointEvent_fiber (time first : ℝ)
    (target : Set (ℝ × ℝ)) :
    Prod.mk first ⁻¹' renewalJointEvent time target =
      if first ∈ Set.Ioc 0 time then
        Set.Ioc 0 (time - first) ∩
          (fun second : ℝ ↦ arrivalShear (first, second)) ⁻¹' target
      else ∅ := by
  ext second
  by_cases hfirst : first ∈ Set.Ioc 0 time
  · simp [renewalJointEvent, mem_waitTriangle_iff, hfirst]
  · simp [renewalJointEvent, mem_waitTriangle_iff, hfirst]

theorem measurable_tailArrivalShear (first : ℝ) :
    Measurable (fun second : ℝ ↦ arrivalShear (first, second)) :=
  measurable_arrivalShear.comp (measurable_const.prodMk measurable_id)

/-- Evaluate the already-proved one-arrival renewal fiber after inserting an
exposed first arrival.  The remaining Lebesgue variable is exactly the
second waiting time in the additive shear chart. -/
theorem renewalOrderedTimeMeasure_one_prepend_apply
    (frequency time first : ℝ) (hfrequency : 0 < frequency)
    (hremaining : 0 ≤ time - first)
    {target : Set (ℝ × ℝ)} (htarget : MeasurableSet target) :
    renewalOrderedTimeMeasure frequency hfrequency (time - first) 1
        (prependShift first ⁻¹'
          (MeasurableEquiv.finTwoArrow ⁻¹' target)) =
      ENNReal.ofReal
          (frequency * Real.exp (-(frequency * (time - first)))) *
        volume
          (Set.Ioc 0 (time - first) ∩
            (fun second : ℝ ↦ arrivalShear (first, second)) ⁻¹' target) := by
  have htuple : MeasurableSet
      (prependShift first ⁻¹'
        (MeasurableEquiv.finTwoArrow ⁻¹' target)) :=
    (htarget.preimage MeasurableEquiv.finTwoArrow.measurable).preimage
      (measurable_prependShift first)
  rw [renewalOrderedTimeMeasure_one frequency (time - first)
      hfrequency hremaining,
    oneArrivalLebesgueMeasure, Measure.smul_apply, smul_eq_mul,
    Measure.map_apply measurable_oneTime htuple,
    Measure.restrict_apply
      (htuple.preimage measurable_oneTime)]
  congr 2
  ext second
  change (arrivalShear (first, second) ∈ target ∧
      second ∈ Set.Ioc 0 (time - first)) ↔
    (second ∈ Set.Ioc 0 (time - first) ∧
      arrivalShear (first, second) ∈ target)
  tauto

theorem exponentialPDF_mul_oneArrivalDensity
    (frequency time first : ℝ) (hfrequency : 0 < frequency)
    (hfirst : 0 ≤ first) :
    exponentialPDF frequency first *
        ENNReal.ofReal
          (frequency * Real.exp (-(frequency * (time - first)))) =
      ENNReal.ofReal
        (frequency ^ 2 * Real.exp (-(frequency * time))) := by
  rw [ENNReal.ofReal_mul hfrequency.le]
  calc
    exponentialPDF frequency first *
        (ENNReal.ofReal frequency *
          ENNReal.ofReal (Real.exp (-(frequency * (time - first))))) =
        ENNReal.ofReal frequency *
          (exponentialPDF frequency first *
            ENNReal.ofReal (Real.exp (-(frequency * (time - first))))) := by
      ac_rfl
    _ = ENNReal.ofReal frequency *
        ENNReal.ofReal (frequency * Real.exp (-(frequency * time))) := by
      rw [exponentialPDF_mul_survival frequency time first hfrequency hfirst]
    _ = ENNReal.ofReal
        (frequency ^ 2 * Real.exp (-(frequency * time))) := by
      rw [← ENNReal.ofReal_mul hfrequency.le]
      congr 1
      ring

/-- The genuine two-renewal ordered-time fiber, transported to pairs, is the
same constant-density Lebesgue measure on the ordered simplex.  This is the
full Fubini/shear half of the two-arrival order-statistics calculation. -/
theorem map_finTwoArrow_renewalOrderedTimeMeasure_two
    (frequency time : ℝ) (hfrequency : 0 < frequency) :
    Measure.map MeasurableEquiv.finTwoArrow
        (renewalOrderedTimeMeasure frequency hfrequency time 2) =
      twoArrivalLebesgueMeasure frequency time := by
  apply Measure.ext
  intro target htarget
  let joint : Set (ℝ × ℝ) := renewalJointEvent time target
  have hjoint : MeasurableSet joint :=
    measurableSet_renewalJointEvent time htarget
  let fiberVolume : ℝ → ℝ≥0∞ :=
    fun first ↦ volume (Prod.mk first ⁻¹' joint)
  have hfiberVolume : Measurable fiberVolume := by
    exact measurable_measure_prodMk_left hjoint
  let remainingDensity : ℝ → ℝ≥0∞ := fun first ↦
    ENNReal.ofReal
      (frequency * Real.exp (-(frequency * (time - first))))
  have hremainingDensity : Measurable remainingDensity := by
    dsimp [remainingDensity]
    fun_prop
  have hintegrand : Measurable (fun first ↦
      remainingDensity first * fiberVolume first) :=
    hremainingDensity.mul hfiberVolume
  have hrecurrence_integrand : ∀ first : ℝ,
      (if first ∈ Set.Ioc 0 time then
          renewalOrderedTimeMeasure frequency hfrequency (time - first) 1
            (prependShift first ⁻¹'
              (MeasurableEquiv.finTwoArrow ⁻¹' target))
        else 0) =
      remainingDensity first * fiberVolume first := by
    intro first
    by_cases hfirst : first ∈ Set.Ioc 0 time
    · rw [if_pos hfirst,
        renewalOrderedTimeMeasure_one_prepend_apply frequency time first
          hfrequency (sub_nonneg.mpr hfirst.2) htarget]
      dsimp only [remainingDensity, fiberVolume, joint]
      rw [renewalJointEvent_fiber time first target, if_pos hfirst]
    · rw [if_neg hfirst]
      dsimp only [remainingDensity, fiberVolume, joint]
      rw [renewalJointEvent_fiber time first target, if_neg hfirst]
      simp
  have hjoint_measure :
      (volume.prod volume) joint =
        ((volume.prod volume).restrict
          (orderedIntervalPairSet time)) target := by
    calc
      (volume.prod volume) joint =
          (volume.prod volume)
            (waitTriangle time ∩ arrivalShear ⁻¹' target) := by rfl
      _ = ((volume.prod volume).restrict (waitTriangle time))
          (arrivalShear ⁻¹' target) := by
        rw [Measure.restrict_apply
          (htarget.preimage measurable_arrivalShear)]
        congr 1
        exact inter_comm _ _
      _ = Measure.map arrivalShear
          ((volume.prod volume).restrict (waitTriangle time)) target := by
        rw [Measure.map_apply measurable_arrivalShear htarget]
      _ = ((volume.prod volume).restrict
          (orderedIntervalPairSet time)) target := by
        rw [map_arrivalShear_restrict_waitTriangle time]
  rw [Measure.map_apply MeasurableEquiv.finTwoArrow.measurable htarget]
  change renewalOrderedTimeMeasure frequency hfrequency time (1 + 1)
      (MeasurableEquiv.finTwoArrow ⁻¹' target) = _
  rw [renewalOrderedTimeMeasure_succ_apply frequency hfrequency time 1
    (htarget.preimage MeasurableEquiv.finTwoArrow.measurable)]
  calc
    (∫⁻ first, if first ∈ Set.Ioc 0 time then
          renewalOrderedTimeMeasure frequency hfrequency (time - first) 1
            (prependShift first ⁻¹'
              (MeasurableEquiv.finTwoArrow ⁻¹' target))
        else 0 ∂(expMeasure frequency)) =
        ∫⁻ first, remainingDensity first * fiberVolume first
          ∂(expMeasure frequency) := by
      apply lintegral_congr
      exact hrecurrence_integrand
    _ = ∫⁻ first, exponentialPDF frequency first *
          (remainingDensity first * fiberVolume first) ∂volume := by
      change (∫⁻ first, remainingDensity first * fiberVolume first
          ∂volume.withDensity (exponentialPDF frequency)) = _
      exact lintegral_withDensity_eq_lintegral_mul volume
        (measurable_exponentialPDFReal frequency).ennreal_ofReal hintegrand
    _ = ∫⁻ first,
        ENNReal.ofReal
            (frequency ^ 2 * Real.exp (-(frequency * time))) *
          fiberVolume first ∂volume := by
      apply lintegral_congr
      intro first
      by_cases hfirst : first ∈ Set.Ioc 0 time
      · dsimp only [remainingDensity]
        rw [← mul_assoc,
          exponentialPDF_mul_oneArrivalDensity frequency time first
            hfrequency hfirst.1.le]
      · have hfiber_zero : fiberVolume first = 0 := by
          dsimp only [fiberVolume, joint]
          rw [renewalJointEvent_fiber time first target, if_neg hfirst]
          simp
        simp [hfiber_zero]
    _ = ENNReal.ofReal
          (frequency ^ 2 * Real.exp (-(frequency * time))) *
        (∫⁻ first, fiberVolume first ∂volume) :=
      lintegral_const_mul _ hfiberVolume
    _ = ENNReal.ofReal
          (frequency ^ 2 * Real.exp (-(frequency * time))) *
        (volume.prod volume) joint := by
      rw [Measure.prod_apply hjoint]
    _ = twoArrivalLebesgueMeasure frequency time target := by
      rw [twoArrivalLebesgueMeasure, Measure.smul_apply, smul_eq_mul,
        hjoint_measure]

/-- The first genuinely multivariate conditional order-statistics identity:
two exponential arrivals before `T`, including survival past `T`, equal the
Poisson-weighted stable sort of two iid interval labels. -/
theorem conditionalOrderStatisticsIdentity_two
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency) :
    renewalOrderedTimeMeasure (frequency : ℝ)
        (NNReal.coe_pos.mpr hfrequency) (duration : ℝ) 2 =
      poissonWeightedSortedTimeMeasure frequency duration 2 := by
  apply MeasurableEquiv.finTwoArrow.map_measurableEquiv_injective
  rw [map_finTwoArrow_renewalOrderedTimeMeasure_two
      (frequency : ℝ) (duration : ℝ) (NNReal.coe_pos.mpr hfrequency)]
  by_cases hduration : 0 < duration
  · rw [map_finTwoArrow_poissonWeightedSortedTimeMeasure_two
      frequency duration hfrequency hduration]
  · have hduration_zero : duration = 0 :=
      nonpos_iff_eq_zero.mp (not_lt.mp hduration)
    subst duration
    simp [poissonWeightedSortedTimeMeasure, poissonClockCountLaw,
      poissonClockParameter, poissonMeasure_singleton,
      twoArrivalLebesgueMeasure, orderedIntervalPairSet, intervalSquare]

/-- Equivalently, the sorted-uniform renewal equation required by the
all-count induction is discharged at its first nonempty-tail case. -/
theorem higherOrderSortedUniformRenewalEquation_one
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (target : Set (Fin 2 → ℝ)) (htarget : MeasurableSet target) :
    poissonWeightedSortedTimeMeasure frequency duration 2 target =
      ∫⁻ first, if first ∈ Set.Ioc 0 (duration : ℝ) then
          poissonWeightedSortedTimeMeasure frequency
            (remainingDuration duration first) 1
            (prependShift first ⁻¹' target)
        else 0 ∂(expMeasure (frequency : ℝ)) := by
  rw [← conditionalOrderStatisticsIdentity_two frequency duration hfrequency]
  change renewalOrderedTimeMeasure (frequency : ℝ)
      (NNReal.coe_pos.mpr hfrequency) (duration : ℝ) (1 + 1) target = _
  rw [renewalOrderedTimeMeasure_succ_apply
    (frequency : ℝ) (NNReal.coe_pos.mpr hfrequency)
    (duration : ℝ) 1 htarget]
  apply lintegral_congr
  intro first
  by_cases hfirst : first ∈ Set.Ioc 0 (duration : ℝ)
  · simp only [if_pos hfirst]
    rw [← coe_remainingDuration_of_le duration first hfirst.2,
      conditionalOrderStatisticsIdentity_one frequency
        (remainingDuration duration first) hfrequency]
  · simp [hfirst]

/-- The exact all-count remainder after the two-arrival calculation: only
renewal equations whose exposed tail already has at least two points. -/
def HigherOrderSortedUniformRenewalEquationFromTwo
    (frequency : ℝ≥0) (_hfrequency : 0 < frequency) : Prop :=
  ∀ (duration : ℝ≥0) (steps : ℕ), 2 ≤ steps →
    ∀ (target : Set (Fin (steps + 1) → ℝ)), MeasurableSet target →
      poissonWeightedSortedTimeMeasure frequency duration (steps + 1) target =
        ∫⁻ first, if first ∈ Set.Ioc 0 (duration : ℝ) then
            poissonWeightedSortedTimeMeasure frequency
              (remainingDuration duration first) steps
              (prependShift first ⁻¹' target)
          else 0 ∂(expMeasure (frequency : ℝ))

theorem higherOrderSortedUniformRenewalEquation_of_fromTwo
    (frequency : ℝ≥0) (hfrequency : 0 < frequency)
    (hfromTwo :
      HigherOrderSortedUniformRenewalEquationFromTwo frequency hfrequency) :
    HigherOrderSortedUniformRenewalEquation frequency hfrequency := by
  intro duration steps hsteps target htarget
  rcases steps with _ | steps
  · omega
  rcases steps with _ | steps
  · simpa using higherOrderSortedUniformRenewalEquation_one
      frequency duration hfrequency target htarget
  · simpa [Nat.succ_eq_add_one, Nat.add_assoc] using
      hfromTwo duration (steps + 2) (by omega) target htarget

/-- Consequently the complete conditional order-statistics identity now
reduces only to the permutation-chamber/simplex recurrence at tail size two
and above. -/
theorem conditionalOrderStatisticsIdentity_of_higherOrderFromTwo
    (frequency : ℝ≥0) (hfrequency : 0 < frequency)
    (hfromTwo :
      HigherOrderSortedUniformRenewalEquationFromTwo frequency hfrequency) :
    ∀ duration : ℝ≥0,
      ConditionalOrderStatisticsIdentity frequency duration hfrequency :=
  conditionalOrderStatisticsIdentity_of_higherOrderRenewal
    frequency hfrequency
      (higherOrderSortedUniformRenewalEquation_of_fromTwo
        frequency hfrequency hfromTwo)

def orderedArrivalOrderStatisticsTwoScope : String :=
  "exact two-arrival conditional order-statistics identity, including the null diagonal, Poisson 1/2 normalization, exponential-density/survival cancellation, Fubini product measure, additive waiting-to-arrival shear, and T=0 boundary; the all-count induction recurrence is now closed for tail sizes 0 and 1, while tail size at least 2 remains the higher-dimensional permutation-chamber/simplex calculation; no process-level conclusion"

end

end OrderedArrivalOrderStatistics

end Foundation.Rung0

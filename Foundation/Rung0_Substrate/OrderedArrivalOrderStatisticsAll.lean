/-
Rung 0 — arbitrary finite order-statistics chambers.

This file closes the final clock-only analytic seam left after the explicit
one- and two-arrival calculations.  The core argument is finite and exact:
outside the null coordinate-tie locus, the iid product space is the disjoint
union of strict permutation chambers; every chamber has the same product
measure; and stable sorting maps each chamber onto the ordered one.
-/
import Foundation.Rung0_Substrate.OrderedArrivalOrderStatisticsTwo

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set Function
open scoped ENNReal NNReal ProbabilityTheory BigOperators

namespace OrderedArrivalOrderStatistics

open ClockedOscillatorIncrementBound
open InfiniteClockedFiniteShadow
open InfiniteClockedMarkovProcess
open OrderedArrivalFiniteShadow
open TimedFiniteWordLaw

noncomputable section

/-! ## Strict permutation chambers -/

def StrictSorts {steps : ℕ} (permutation : Equiv.Perm (Fin steps))
    (times : Fin steps → ℝ) : Prop :=
  StrictMono (times ∘ permutation)

theorem measurable_strictSorts {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps)) :
    Measurable (fun times : Fin steps → ℝ ↦ StrictSorts permutation times) := by
  change Measurable (fun times : Fin steps → ℝ ↦
    ∀ i j, i < j → times (permutation i) < times (permutation j))
  apply Measurable.forall
  intro i
  apply Measurable.forall
  intro j
  exact measurable_const.imp
    ((measurable_pi_apply (permutation i)).lt
      (measurable_pi_apply (permutation j)))

theorem measurableSet_strictSorts {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps)) :
    MeasurableSet {times : Fin steps → ℝ | StrictSorts permutation times} :=
  (measurable_strictSorts permutation).setOf

def InjectiveTupleSet (steps : ℕ) : Set (Fin steps → ℝ) :=
  {times | Function.Injective times}

theorem measurable_injectiveTuple (steps : ℕ) :
    Measurable (fun times : Fin steps → ℝ ↦ Function.Injective times) := by
  change Measurable (fun times : Fin steps → ℝ ↦
    ∀ i j, times i = times j → i = j)
  apply Measurable.forall
  intro i
  apply Measurable.forall
  intro j
  exact ((measurable_pi_apply i).eq (measurable_pi_apply j)).imp
    measurable_const

theorem measurableSet_injectiveTupleSet (steps : ℕ) :
    MeasurableSet (InjectiveTupleSet steps) :=
  (measurable_injectiveTuple steps).setOf

def monotoneTupleSet (steps : ℕ) : Set (Fin steps → ℝ) :=
  {times | Monotone times}

def strictMonoTupleSet (steps : ℕ) : Set (Fin steps → ℝ) :=
  {times | StrictMono times}

theorem measurableSet_monotoneTupleSet (steps : ℕ) :
    MeasurableSet (monotoneTupleSet steps) := by
  change MeasurableSet {times : Fin steps → ℝ | Monotone times}
  apply Measurable.setOf
  change Measurable (fun times : Fin steps → ℝ ↦
    ∀ i j, i ≤ j → times i ≤ times j)
  apply Measurable.forall
  intro i
  apply Measurable.forall
  intro j
  exact measurable_const.imp
    ((measurable_pi_apply i).le' (measurable_pi_apply j))

theorem measurableSet_strictMonoTupleSet (steps : ℕ) :
    MeasurableSet (strictMonoTupleSet steps) := by
  simpa [strictMonoTupleSet, StrictSorts] using
    measurableSet_strictSorts (Equiv.refl (Fin steps))

/-- A tuple which is strictly sorted by a permutation is injective. -/
theorem injective_of_strictSorts {steps : ℕ}
    {permutation : Equiv.Perm (Fin steps)} {times : Fin steps → ℝ}
    (hstrict : StrictSorts permutation times) :
    Function.Injective times := by
  intro i j hij
  have hstrict' : StrictMono (times ∘ permutation) := hstrict
  have hindices : permutation.symm i = permutation.symm j :=
    hstrict'.injective (by simpa [Function.comp_def] using hij)
  have := congrArg permutation hindices
  simpa using this

theorem strictSorts_sort_of_injective {steps : ℕ}
    (times : Fin steps → ℝ) (hinjective : Function.Injective times) :
    StrictSorts (Tuple.sort times) times := by
  exact (Tuple.monotone_sort times).strictMono_of_injective
    (hinjective.comp (Tuple.sort times).injective)

theorem strictSorts_unique {steps : ℕ} {times : Fin steps → ℝ}
    {left right : Equiv.Perm (Fin steps)}
    (hleft : StrictSorts left times) (hright : StrictSorts right times) :
    left = right := by
  have htimes := injective_of_strictSorts hleft
  have hfunctions : times ∘ left = times ∘ right :=
    Tuple.unique_monotone hleft.monotone hright.monotone
  apply Equiv.ext
  intro i
  exact htimes (congrFun hfunctions i)

theorem sortedTimes_eq_comp_of_strictSorts {steps : ℕ}
    {permutation : Equiv.Perm (Fin steps)} {times : Fin steps → ℝ}
    (hstrict : StrictSorts permutation times) :
    sortedTimes times = times ∘ permutation := by
  exact (Tuple.unique_monotone hstrict.monotone
    (Tuple.monotone_sort times)).symm

/-! ## Nullity of the coordinate-tie locus -/

def coordinateTie {steps : ℕ} (i j : Fin steps) : Set (Fin steps → ℝ) :=
  {times | times i = times j}

theorem measurableSet_coordinateTie {steps : ℕ} (i j : Fin steps) :
    MeasurableSet (coordinateTie i j) :=
  ((measurable_pi_apply i).eq (measurable_pi_apply j)).setOf

theorem pi_coordinateTie_null {steps : ℕ} (μ : Measure ℝ) [SigmaFinite μ]
    (hnoAtoms : ∀ point : ℝ, μ {point} = 0)
    (i j : Fin steps) (hij : i ≠ j) :
    Measure.pi (fun _ : Fin steps ↦ μ) (coordinateTie i j) = 0 := by
  letI : NoAtoms μ := ⟨hnoAtoms⟩
  have hsteps : 0 < steps := Fin.pos_iff_nonempty.mpr ⟨i⟩
  obtain ⟨tailSteps, hsteps_eq⟩ := Nat.exists_eq_succ_of_ne_zero hsteps.ne'
  subst steps
  obtain ⟨k, hk⟩ := Fin.exists_succAbove_eq (x := j) (y := i) hij.symm
  let e := MeasurableEquiv.piFinSuccAbove
    (fun _ : Fin (tailSteps + 1) ↦ ℝ) i
  let tailLaw : Measure (Fin tailSteps → ℝ) :=
    Measure.pi (fun _ : Fin tailSteps ↦ μ)
  let diagonalFiber : Set (ℝ × (Fin tailSteps → ℝ)) :=
    {pair | pair.1 = pair.2 k}
  have hdiagonalFiber : MeasurableSet diagonalFiber := by
    change MeasurableSet {pair : ℝ × (Fin tailSteps → ℝ) |
      pair.1 = pair.2 k}
    have hfirst : Measurable
        (fun pair : ℝ × (Fin tailSteps → ℝ) ↦ pair.1) :=
      measurable_fst
    have htail : Measurable
        (fun pair : ℝ × (Fin tailSteps → ℝ) ↦ pair.2 k) :=
      (measurable_pi_apply k).comp measurable_snd
    exact (hfirst.eq htail).setOf
  have hdiagonalFiber_zero : (μ.prod tailLaw) diagonalFiber = 0 := by
    apply Measure.measure_prod_null_of_ae_null hdiagonalFiber
    filter_upwards [] with point
    have hfiber : Prod.mk point ⁻¹' diagonalFiber =
        {tail | tail k = point} := by
      ext tail
      simp [diagonalFiber, eq_comm]
    rw [hfiber]
    exact Measure.pi_hyperplane (fun _ : Fin tailSteps ↦ μ) k point
  have hmap : Measure.map e (Measure.pi (fun _ : Fin (tailSteps + 1) ↦ μ)) =
      μ.prod tailLaw := by
    simpa [e, tailLaw] using
      (measurePreserving_piFinSuccAbove
        (fun _ : Fin (tailSteps + 1) ↦ μ) i).map_eq
  calc
    Measure.pi (fun _ : Fin (tailSteps + 1) ↦ μ) (coordinateTie i j) =
        Measure.map e (Measure.pi (fun _ : Fin (tailSteps + 1) ↦ μ))
          diagonalFiber := by
      rw [Measure.map_apply e.measurable hdiagonalFiber]
      congr 1
      ext times
      simp [coordinateTie, diagonalFiber, e,
        MeasurableEquiv.piFinSuccAbove, Fin.insertNthEquiv,
        Fin.removeNth_apply, hk]
    _ = (μ.prod tailLaw) diagonalFiber := by rw [hmap]
    _ = 0 := hdiagonalFiber_zero

theorem pi_noninjective_null (steps : ℕ) (μ : Measure ℝ) [SigmaFinite μ]
    (hnoAtoms : ∀ point : ℝ, μ {point} = 0) :
    Measure.pi (fun _ : Fin steps ↦ μ) (InjectiveTupleSet steps)ᶜ = 0 := by
  classical
  let pairs : Finset (Fin steps × Fin steps) :=
    Finset.univ.filter fun pair ↦ pair.1 ≠ pair.2
  let tieUnion : Set (Fin steps → ℝ) :=
    ⋃ pair ∈ pairs, coordinateTie pair.1 pair.2
  have hsubset : (InjectiveTupleSet steps)ᶜ ⊆ tieUnion := by
    intro times htimes
    have hnotinjective : ¬Function.Injective times := by
      simpa [InjectiveTupleSet] using htimes
    obtain ⟨i, j, heq, hij⟩ := Function.not_injective_iff.mp hnotinjective
    simp only [tieUnion, Set.mem_iUnion]
    refine ⟨(i, j), ?_⟩
    refine ⟨by simp [pairs, hij], ?_⟩
    exact heq
  have htieUnion_zero :
      Measure.pi (fun _ : Fin steps ↦ μ) tieUnion = 0 := by
    apply nonpos_iff_eq_zero.mp
    calc
      Measure.pi (fun _ : Fin steps ↦ μ) tieUnion ≤
          ∑ pair ∈ pairs,
            Measure.pi (fun _ : Fin steps ↦ μ)
              (coordinateTie pair.1 pair.2) :=
        measure_biUnion_finset_le pairs
          (fun pair ↦ coordinateTie pair.1 pair.2)
      _ = 0 := by
        apply Finset.sum_eq_zero
        intro pair hpair
        have hne : pair.1 ≠ pair.2 := by
          simpa [pairs] using hpair
        exact pi_coordinateTie_null μ hnoAtoms pair.1 pair.2 hne
  exact measure_mono_null hsubset htieUnion_zero

/-! ## Permutation invariance and factorial chamber aggregation -/

def permuteTimes {steps : ℕ} (permutation : Equiv.Perm (Fin steps)) :
    (Fin steps → ℝ) ≃ᵐ (Fin steps → ℝ) :=
  MeasurableEquiv.piCongrLeft (fun _ : Fin steps ↦ ℝ) permutation.symm

@[simp]
theorem permuteTimes_apply {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps)) (times : Fin steps → ℝ)
    (i : Fin steps) :
    permuteTimes permutation times i = times (permutation i) := by
  simpa [permuteTimes] using
    (MeasurableEquiv.piCongrLeft_apply_apply
      (e := permutation.symm) (β := fun _ : Fin steps ↦ ℝ)
      times (permutation i))

theorem measurePreserving_permuteTimes {steps : ℕ}
    (μ : Measure ℝ) [SigmaFinite μ]
    (permutation : Equiv.Perm (Fin steps)) :
    MeasurePreserving (permuteTimes permutation)
      (Measure.pi (fun _ : Fin steps ↦ μ))
      (Measure.pi (fun _ : Fin steps ↦ μ)) := by
  simpa [permuteTimes] using
    (measurePreserving_piCongrLeft
      (fun _ : Fin steps ↦ μ) permutation.symm)

def strictChamberTarget {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps))
    (target : Set (Fin steps → ℝ)) : Set (Fin steps → ℝ) :=
  {times | StrictSorts permutation times ∧ sortedTimes times ∈ target}

theorem measurableSet_strictChamberTarget {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps))
    {target : Set (Fin steps → ℝ)} (htarget : MeasurableSet target) :
    MeasurableSet (strictChamberTarget permutation target) :=
  (measurableSet_strictSorts permutation).inter
    (htarget.preimage measurable_sortedTimes)

theorem strictChamberTarget_eq_preimage {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps))
    (target : Set (Fin steps → ℝ)) :
    strictChamberTarget permutation target =
      permuteTimes permutation ⁻¹'
        (strictMonoTupleSet steps ∩ target) := by
  ext times
  have hpermute :
      permuteTimes permutation times = times ∘ permutation := by
    funext i
    exact permuteTimes_apply permutation times i
  change (StrictSorts permutation times ∧ sortedTimes times ∈ target) ↔
    (StrictMono (permuteTimes permutation times) ∧
      permuteTimes permutation times ∈ target)
  rw [hpermute]
  constructor
  · intro h
    exact ⟨h.1, by
      simpa [sortedTimes_eq_comp_of_strictSorts h.1] using h.2⟩
  · intro h
    have hstrict : StrictSorts permutation times := h.1
    exact ⟨hstrict, by
      simpa [sortedTimes_eq_comp_of_strictSorts hstrict] using h.2⟩

theorem strictChamberTarget_measure_eq {steps : ℕ}
    (μ : Measure ℝ) [SigmaFinite μ]
    (permutation : Equiv.Perm (Fin steps))
    {target : Set (Fin steps → ℝ)} (htarget : MeasurableSet target) :
    Measure.pi (fun _ : Fin steps ↦ μ)
        (strictChamberTarget permutation target) =
      Measure.pi (fun _ : Fin steps ↦ μ)
        (strictMonoTupleSet steps ∩ target) := by
  rw [strictChamberTarget_eq_preimage]
  rw [← Measure.map_apply (permuteTimes permutation).measurable
    ((measurableSet_strictMonoTupleSet steps).inter htarget)]
  rw [(measurePreserving_permuteTimes μ permutation).map_eq]

theorem pairwiseDisjoint_strictChamberTarget {steps : ℕ}
    (target : Set (Fin steps → ℝ)) :
    Set.PairwiseDisjoint
      (Set.univ : Set (Equiv.Perm (Fin steps)))
      (fun permutation ↦ strictChamberTarget permutation target) := by
  intro left _hleft right _hright hne
  change Disjoint (strictChamberTarget left target)
    (strictChamberTarget right target)
  rw [Set.disjoint_left]
  intro times hleft hright
  exact hne (strictSorts_unique hleft.1 hright.1)

theorem iUnion_strictChamberTarget {steps : ℕ}
    (target : Set (Fin steps → ℝ)) :
    (⋃ permutation : Equiv.Perm (Fin steps),
        strictChamberTarget permutation target) =
      InjectiveTupleSet steps ∩ sortedTimes ⁻¹' target := by
  ext times
  constructor
  · intro h
    simp only [Set.mem_iUnion] at h
    obtain ⟨permutation, hpermutation⟩ := h
    exact ⟨injective_of_strictSorts hpermutation.1, hpermutation.2⟩
  · intro h
    simp only [Set.mem_iUnion]
    refine ⟨Tuple.sort times, ?_⟩
    exact ⟨strictSorts_sort_of_injective times h.1, h.2⟩

/-- Exact finite chamber formula for stable sorting of an atomless iid
product.  The stable tie convention is harmless because the complete tie
locus was proved null above. -/
theorem map_sortedTimes_pi_eq_factorial_restrict_monotone
    (steps : ℕ) (μ : Measure ℝ) [SigmaFinite μ]
    (hnoAtoms : ∀ point : ℝ, μ {point} = 0) :
    Measure.map sortedTimes (Measure.pi (fun _ : Fin steps ↦ μ)) =
      ((steps.factorial : ℕ) : ℝ≥0∞) •
        (Measure.pi (fun _ : Fin steps ↦ μ)).restrict
          (monotoneTupleSet steps) := by
  classical
  apply Measure.ext
  intro target htarget
  have hnoninjective := pi_noninjective_null steps μ hnoAtoms
  have hinjective_ae :
      ∀ᵐ times ∂Measure.pi (fun _ : Fin steps ↦ μ),
        times ∈ InjectiveTupleSet steps := by
    rw [ae_iff]
    change Measure.pi (fun _ : Fin steps ↦ μ)
      (InjectiveTupleSet steps)ᶜ = 0
    exact hnoninjective
  have hstrict_weak :
      (Measure.pi (fun _ : Fin steps ↦ μ)).restrict
          (strictMonoTupleSet steps) =
        (Measure.pi (fun _ : Fin steps ↦ μ)).restrict
          (monotoneTupleSet steps) := by
    apply Measure.restrict_congr_set
    filter_upwards [hinjective_ae] with times hinjective
    apply propext
    constructor
    · exact fun h ↦ h.monotone
    · exact fun h ↦ h.strictMono_of_injective hinjective
  have hrestrict_injective :
      Measure.pi (fun _ : Fin steps ↦ μ)
          (InjectiveTupleSet steps ∩ sortedTimes ⁻¹' target) =
        Measure.pi (fun _ : Fin steps ↦ μ)
          (sortedTimes ⁻¹' target) := by
    apply measure_congr
    filter_upwards [hinjective_ae] with times hinjective
    apply propext
    exact and_iff_right hinjective
  have hunion :
      (⋃ permutation : Equiv.Perm (Fin steps),
          strictChamberTarget permutation target) =
        ⋃ permutation ∈ (Finset.univ : Finset (Equiv.Perm (Fin steps))),
          strictChamberTarget permutation target := by
    simp
  rw [Measure.map_apply measurable_sortedTimes htarget,
    ← hrestrict_injective, ← iUnion_strictChamberTarget target, hunion]
  rw [measure_biUnion_finset
    (s := Finset.univ)
    (by simpa using pairwiseDisjoint_strictChamberTarget target)
    (fun permutation _ ↦
      measurableSet_strictChamberTarget permutation htarget)]
  simp_rw [strictChamberTarget_measure_eq μ _ htarget]
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_perm,
    Measure.smul_apply]
  have hstrict_apply :
      Measure.pi (fun _ : Fin steps ↦ μ)
          (strictMonoTupleSet steps ∩ target) =
        Measure.pi (fun _ : Fin steps ↦ μ)
          (target ∩ monotoneTupleSet steps) := by
    calc
      Measure.pi (fun _ : Fin steps ↦ μ)
          (strictMonoTupleSet steps ∩ target) =
          (Measure.pi (fun _ : Fin steps ↦ μ)).restrict
            (strictMonoTupleSet steps) target := by
        rw [Measure.restrict_apply htarget]
        congr 1
        exact inter_comm _ _
      _ = (Measure.pi (fun _ : Fin steps ↦ μ)).restrict
            (monotoneTupleSet steps) target := by rw [hstrict_weak]
      _ = Measure.pi (fun _ : Fin steps ↦ μ)
          (target ∩ monotoneTupleSet steps) := by
        rw [Measure.restrict_apply htarget]
  rw [hstrict_apply]
  rw [Measure.restrict_apply htarget]
  simp [Fintype.card_fin, nsmul_eq_mul]

/-! ## The arbitrary ordered interval simplex -/

def intervalTupleSet (steps : ℕ) (time : ℝ) : Set (Fin steps → ℝ) :=
  Set.univ.pi fun _ ↦ Set.Ioc 0 time

def orderedIntervalTupleSet (steps : ℕ) (time : ℝ) :
    Set (Fin steps → ℝ) :=
  monotoneTupleSet steps ∩ intervalTupleSet steps time

theorem measurableSet_intervalTupleSet (steps : ℕ) (time : ℝ) :
    MeasurableSet (intervalTupleSet steps time) := by
  exact MeasurableSet.univ_pi fun _ ↦ measurableSet_Ioc

theorem measurableSet_orderedIntervalTupleSet (steps : ℕ) (time : ℝ) :
    MeasurableSet (orderedIntervalTupleSet steps time) :=
  (measurableSet_monotoneTupleSet steps).inter
    (measurableSet_intervalTupleSet steps time)

/-- A positive-horizon iid interval law is constant-density Lebesgue
measure on the finite interval box.  This is proved on generating
rectangles, so no product-normalization fact is stored as data. -/
theorem fixedCountTimeLaw_eq_smul_restrict_intervalTupleSet
    (duration : ℝ≥0) (steps : ℕ) (hduration : 0 < duration) :
    fixedCountTimeLaw duration steps =
      (((duration⁻¹ : ℝ≥0) : ℝ≥0∞) ^ steps) •
        (Measure.pi (fun _ : Fin steps ↦ (volume : Measure ℝ))).restrict
          (intervalTupleSet steps (duration : ℝ)) := by
  unfold fixedCountTimeLaw
  apply Measure.pi_eq
  intro rectangles hrectangles
  have hrectangle : MeasurableSet (Set.univ.pi rectangles) :=
    MeasurableSet.univ_pi hrectangles
  rw [Measure.smul_apply, Measure.restrict_apply hrectangle]
  have hintersection :
      Set.univ.pi rectangles ∩
          intervalTupleSet steps (duration : ℝ) =
        Set.univ.pi (fun i ↦ rectangles i ∩ Set.Ioc 0 (duration : ℝ)) := by
    ext times
    simp only [intervalTupleSet, Set.mem_inter_iff, Set.mem_pi,
      Set.mem_univ, true_implies]
    constructor
    · rintro ⟨hrect, hinterval⟩ i
      exact ⟨hrect i, hinterval i⟩
    · intro h
      exact ⟨fun i ↦ (h i).1, fun i ↦ (h i).2⟩
  rw [hintersection, Measure.pi_pi]
  have hinterval (i : Fin steps) :
      intervalTimeLaw duration (rectangles i) =
        ((duration⁻¹ : ℝ≥0) : ℝ≥0∞) *
          volume (rectangles i ∩ Set.Ioc 0 (duration : ℝ)) := by
    rw [intervalTimeLaw, if_pos hduration,
      ProbabilityTheory.cond_apply' (hrectangles i), Real.volume_Ioc]
    simp only [sub_zero, ENNReal.ofReal_coe_nnreal]
    rw [← ENNReal.coe_inv (ne_of_gt hduration)]
    congr 1
    exact congrArg volume (inter_comm _ _)
  simp_rw [hinterval]
  simp only [smul_eq_mul]
  rw [Finset.prod_mul_distrib, Finset.prod_const,
    Finset.card_univ, Fintype.card_fin]

theorem map_sortedTimes_fixedCountTimeLaw_eq_orderedSimplex
    (duration : ℝ≥0) (steps : ℕ) (hduration : 0 < duration) :
    Measure.map sortedTimes (fixedCountTimeLaw duration steps) =
      (((steps.factorial : ℕ) : ℝ≥0∞) *
          (((duration⁻¹ : ℝ≥0) : ℝ≥0∞) ^ steps)) •
        (Measure.pi (fun _ : Fin steps ↦ (volume : Measure ℝ))).restrict
          (orderedIntervalTupleSet steps (duration : ℝ)) := by
  have hnoAtoms : ∀ point : ℝ,
      intervalTimeLaw duration {point} = 0 :=
    intervalTimeLaw_singleton_zero duration hduration
  rw [fixedCountTimeLaw,
    map_sortedTimes_pi_eq_factorial_restrict_monotone
      steps (intervalTimeLaw duration) hnoAtoms]
  rw [show Measure.pi
      (fun _ : Fin steps ↦ intervalTimeLaw duration) =
        fixedCountTimeLaw duration steps by rfl,
    fixedCountTimeLaw_eq_smul_restrict_intervalTupleSet
      duration steps hduration]
  rw [Measure.restrict_smul,
    Measure.restrict_restrict (measurableSet_monotoneTupleSet steps),
    smul_smul]
  rfl

/-- Constant-density Lebesgue measure on the arbitrary ordered arrival
simplex. -/
noncomputable def orderedArrivalLebesgueMeasure
    (frequency time : ℝ) (steps : ℕ) : Measure (Fin steps → ℝ) :=
  ENNReal.ofReal
      (frequency ^ steps * Real.exp (-(frequency * time))) •
    (Measure.pi (fun _ : Fin steps ↦ (volume : Measure ℝ))).restrict
      (orderedIntervalTupleSet steps time)

theorem poisson_normalized_factorial_coefficient
    (frequency duration : ℝ≥0) (steps : ℕ)
    (hduration : 0 < duration) :
    poissonClockCountLaw frequency duration {steps} *
          ((steps.factorial : ℕ) : ℝ≥0∞) *
          (((duration⁻¹ : ℝ≥0) : ℝ≥0∞) ^ steps) =
      ENNReal.ofReal
        ((frequency : ℝ) ^ steps *
          Real.exp (-((frequency : ℝ) * (duration : ℝ)))) := by
  rw [poissonClockCountLaw, poissonClockParameter,
    poissonMeasure_singleton]
  simp only [NNReal.coe_mul]
  have hfactorial_pos : (0 : ℝ) < steps.factorial := by positivity
  rw [ENNReal.ofReal_div_of_pos hfactorial_pos,
    ENNReal.ofReal_natCast,
    ENNReal.div_mul_cancel (by positivity) (by simp)]
  have hweight_nonneg :
      0 ≤ Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
        ((frequency : ℝ) * (duration : ℝ)) ^ steps := by positivity
  have hinv_nonneg : 0 ≤ ((duration : ℝ)⁻¹) := by positivity
  rw [← ENNReal.ofReal_coe_nnreal, NNReal.coe_inv,
    ← ENNReal.ofReal_pow hinv_nonneg,
    ← ENNReal.ofReal_mul hweight_nonneg]
  congr 1
  calc
    Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
          ((frequency : ℝ) * (duration : ℝ)) ^ steps *
          (duration : ℝ)⁻¹ ^ steps =
        ((frequency : ℝ) ^ steps *
          Real.exp (-((frequency : ℝ) * (duration : ℝ)))) *
          ((duration : ℝ) * (duration : ℝ)⁻¹) ^ steps := by
      rw [mul_pow]
      ring
    _ = (frequency : ℝ) ^ steps *
        Real.exp (-((frequency : ℝ) * (duration : ℝ))) := by
      rw [mul_inv_cancel₀ (NNReal.coe_pos.mpr hduration).ne',
        one_pow, mul_one]

/-- For every positive horizon, the Poisson-weighted sorted iid label fiber
is the explicit constant-density ordered simplex. -/
theorem poissonWeightedSortedTimeMeasure_eq_orderedArrivalLebesgue
    (frequency duration : ℝ≥0) (steps : ℕ)
    (hduration : 0 < duration) :
    poissonWeightedSortedTimeMeasure frequency duration steps =
      orderedArrivalLebesgueMeasure
        (frequency : ℝ) (duration : ℝ) steps := by
  rw [poissonWeightedSortedTimeMeasure,
    map_sortedTimes_fixedCountTimeLaw_eq_orderedSimplex
      duration steps hduration]
  rw [smul_smul]
  unfold orderedArrivalLebesgueMeasure
  rw [← mul_assoc, poisson_normalized_factorial_coefficient
    frequency duration steps hduration]

theorem intervalTupleSet_zero_eq_empty (steps : ℕ) (hsteps : 0 < steps) :
    intervalTupleSet steps 0 = ∅ := by
  ext times
  constructor
  · intro htimes
    exfalso
    obtain ⟨tailSteps, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hsteps.ne'
    have hzero := htimes (0 : Fin (tailSteps + 1)) (Set.mem_univ _)
    exact (not_lt_of_ge hzero.2) hzero.1
  · intro htimes
    exact htimes.elim

theorem orderedIntervalTupleSet_zero_eq_empty
    (steps : ℕ) (hsteps : 0 < steps) :
    orderedIntervalTupleSet steps 0 = ∅ := by
  rw [orderedIntervalTupleSet, intervalTupleSet_zero_eq_empty steps hsteps,
    Set.inter_empty]

theorem poissonWeightedSortedTimeMeasure_zero_of_pos
    (frequency : ℝ≥0) (steps : ℕ) (hsteps : 0 < steps) :
    poissonWeightedSortedTimeMeasure frequency 0 steps = 0 := by
  unfold poissonWeightedSortedTimeMeasure poissonClockCountLaw
    poissonClockParameter
  rw [poissonMeasure_singleton]
  simp [hsteps.ne']

theorem orderedArrivalLebesgueMeasure_zero_of_pos
    (frequency : ℝ) (steps : ℕ) (hsteps : 0 < steps) :
    orderedArrivalLebesgueMeasure frequency 0 steps = 0 := by
  rw [orderedArrivalLebesgueMeasure,
    orderedIntervalTupleSet_zero_eq_empty steps hsteps,
    Measure.restrict_empty, smul_zero]

theorem poissonWeightedSortedTimeMeasure_eq_orderedArrivalLebesgue_all
    (frequency duration : ℝ≥0) (steps : ℕ) (hsteps : 0 < steps) :
    poissonWeightedSortedTimeMeasure frequency duration steps =
      orderedArrivalLebesgueMeasure
        (frequency : ℝ) (duration : ℝ) steps := by
  by_cases hduration : 0 < duration
  · exact poissonWeightedSortedTimeMeasure_eq_orderedArrivalLebesgue
      frequency duration steps hduration
  · have hduration_zero : duration = 0 :=
      nonpos_iff_eq_zero.mp (not_lt.mp hduration)
    subst duration
    rw [poissonWeightedSortedTimeMeasure_zero_of_pos frequency steps hsteps]
    simpa using
      (orderedArrivalLebesgueMeasure_zero_of_pos
        (frequency : ℝ) steps hsteps).symm

/-! ## The arbitrary-dimensional arrival shear -/

/-- Add the exposed first waiting time to every relative tail arrival. -/
def tailArrivalShearEquiv (steps : ℕ) :
    (ℝ × (Fin steps → ℝ)) ≃ᵐ (ℝ × (Fin steps → ℝ)) where
  toFun pair := (pair.1, fun i ↦ pair.1 + pair.2 i)
  invFun pair := (pair.1, fun i ↦ pair.2 i - pair.1)
  left_inv pair := by
    rcases pair with ⟨first, tail⟩
    ext <;> simp
  right_inv pair := by
    rcases pair with ⟨first, tail⟩
    ext <;> simp
  measurable_toFun := by
    apply measurable_fst.prodMk
    apply measurable_pi_lambda
    intro i
    exact measurable_fst.add
      ((measurable_pi_apply i).comp measurable_snd)
  measurable_invFun := by
    apply measurable_fst.prodMk
    apply measurable_pi_lambda
    intro i
    exact ((measurable_pi_apply i).comp measurable_snd).sub measurable_fst

/-- The measurable equivalence from a first wait and relative ordered tail
to the complete absolute arrival tuple. -/
def arrivalTupleEquiv (steps : ℕ) :
    (ℝ × (Fin steps → ℝ)) ≃ᵐ (Fin (steps + 1) → ℝ) :=
  (tailArrivalShearEquiv steps).trans
    (MeasurableEquiv.piFinSuccAbove
      (fun _ : Fin (steps + 1) ↦ ℝ) 0).symm

@[simp]
theorem arrivalTupleEquiv_apply (steps : ℕ)
    (pair : ℝ × (Fin steps → ℝ)) :
    arrivalTupleEquiv steps pair = prependShift pair.1 pair.2 := by
  funext i
  refine Fin.cases ?_ (fun j ↦ ?_) i <;>
    simp [arrivalTupleEquiv, tailArrivalShearEquiv,
      MeasurableEquiv.piFinSuccAbove, Fin.insertNthEquiv, prependShift]

theorem measurePreserving_tailArrivalShearEquiv (steps : ℕ) :
    MeasurePreserving (tailArrivalShearEquiv steps)
      ((volume : Measure ℝ).prod (volume : Measure (Fin steps → ℝ)))
      ((volume : Measure ℝ).prod (volume : Measure (Fin steps → ℝ))) := by
  have htranslate (first : ℝ) :
      Measure.map (fun tail : Fin steps → ℝ ↦
          fun i ↦ first + tail i) volume = volume := by
    convert
      (map_add_left_eq_self
        (G := Fin steps → ℝ)
        (volume : Measure (Fin steps → ℝ)) (fun _ ↦ first)) using 1
  change MeasurePreserving
    (fun pair : ℝ × (Fin steps → ℝ) ↦
      (pair.1, fun i ↦ pair.1 + pair.2 i)) _ _
  exact (MeasurePreserving.id (volume : Measure ℝ)).skew_product
    (g := fun (first : ℝ) (tail : Fin steps → ℝ) ↦
      fun i ↦ first + tail i)
    (by
      apply measurable_pi_lambda
      intro i
      exact measurable_fst.add
        ((measurable_pi_apply i).comp measurable_snd))
    (ae_of_all _ htranslate)

theorem measurePreserving_arrivalTupleEquiv (steps : ℕ) :
    MeasurePreserving (arrivalTupleEquiv steps)
      ((volume : Measure ℝ).prod (volume : Measure (Fin steps → ℝ)))
      (volume : Measure (Fin (steps + 1) → ℝ)) := by
  have hsplit :=
    (measurePreserving_piFinSuccAbove
      (fun _ : Fin (steps + 1) ↦ (volume : Measure ℝ)) 0).symm
  exact hsplit.comp (measurePreserving_tailArrivalShearEquiv steps)

def waitOrderedSimplex (time : ℝ) (steps : ℕ) :
    Set (ℝ × (Fin steps → ℝ)) :=
  {pair | pair.1 ∈ Set.Ioc 0 time ∧ Monotone pair.2 ∧
    ∀ i, pair.2 i ∈ Set.Ioc 0 (time - pair.1)}

def frontStrictOrderedIntervalTupleSet (time : ℝ) (steps : ℕ) :
    Set (Fin (steps + 1) → ℝ) :=
  orderedIntervalTupleSet (steps + 1) time ∩
    {times | ∀ i : Fin steps, times 0 < times i.succ}

theorem measurableSet_waitOrderedSimplex (time : ℝ) (steps : ℕ) :
    MeasurableSet (waitOrderedSimplex time steps) := by
  apply Measurable.setOf
  apply Measurable.and
  · exact (measurable_const.lt measurable_fst).and
      (measurable_fst.le' measurable_const)
  · apply Measurable.and
    · change Measurable (fun pair : ℝ × (Fin steps → ℝ) ↦
        ∀ i j, i ≤ j → pair.2 i ≤ pair.2 j)
      apply Measurable.forall
      intro i
      apply Measurable.forall
      intro j
      exact measurable_const.imp
        (((measurable_pi_apply i).comp measurable_snd).le'
          ((measurable_pi_apply j).comp measurable_snd))
    · apply Measurable.forall
      intro i
      exact (measurable_const.lt
        ((measurable_pi_apply i).comp measurable_snd)).and
          (((measurable_pi_apply i).comp measurable_snd).le'
            (measurable_const.sub measurable_fst))

theorem measurableSet_frontStrictOrderedIntervalTupleSet
    (time : ℝ) (steps : ℕ) :
    MeasurableSet (frontStrictOrderedIntervalTupleSet time steps) := by
  apply (measurableSet_orderedIntervalTupleSet (steps + 1) time).inter
  apply Measurable.setOf
  apply Measurable.forall
  intro i
  exact (measurable_pi_apply (0 : Fin (steps + 1))).lt
    (measurable_pi_apply i.succ)

theorem monotone_prependShift_iff {steps : ℕ} (first : ℝ)
    (tail : Fin steps → ℝ) :
    Monotone (prependShift first tail) ↔
      Monotone tail ∧ ∀ i, 0 ≤ tail i := by
  cases steps with
  | zero =>
      constructor
      · intro _hmono
        exact ⟨fun i ↦ i.elim0, fun i ↦ i.elim0⟩
      · intro _htail
        exact monotone_fin_one _
  | succ steps =>
      constructor
      · intro hmono
        constructor
        · intro i j hij
          have h := hmono (Fin.succ_le_succ_iff.mpr hij)
          simpa [prependShift] using h
        · intro i
          have h := hmono (Fin.zero_le i.succ)
          simpa [prependShift] using h
      · rintro ⟨htail, hnonneg⟩
        apply Fin.monotone_iff_le_succ.mpr
        intro i
        refine Fin.cases ?_ (fun j ↦ ?_) i
        · change first ≤ first + tail (0 : Fin (steps + 1))
          linarith [hnonneg (0 : Fin (steps + 1))]
        · have h := Fin.monotone_iff_le_succ.mp htail j
          simpa [prependShift] using add_le_add_left h first

theorem waitOrderedSimplex_eq_preimage_frontStrict
    (time : ℝ) (steps : ℕ) :
    waitOrderedSimplex time steps =
      arrivalTupleEquiv steps ⁻¹'
        frontStrictOrderedIntervalTupleSet time steps := by
  ext pair
  rw [Set.mem_preimage, arrivalTupleEquiv_apply]
  constructor
  · rintro ⟨hfirst, htail_mono, htail_box⟩
    have htail_pos : ∀ i, 0 < pair.2 i := fun i ↦ (htail_box i).1
    have hall_mono : Monotone (prependShift pair.1 pair.2) :=
      (monotone_prependShift_iff pair.1 pair.2).2
        ⟨htail_mono, fun i ↦ (htail_pos i).le⟩
    have hall_box : prependShift pair.1 pair.2 ∈
        intervalTupleSet (steps + 1) time := by
      intro i _hi
      refine Fin.cases hfirst (fun j ↦ ?_) i
      have htail := htail_box j
      change pair.1 + pair.2 j ∈ Set.Ioc 0 time
      constructor <;> linarith [hfirst.1, htail.1, htail.2]
    refine ⟨⟨hall_mono, hall_box⟩, ?_⟩
    intro i
    simpa [prependShift] using htail_pos i
  · rintro ⟨⟨hall_mono, hall_box⟩, hfront⟩
    have htail_data := (monotone_prependShift_iff pair.1 pair.2).1 hall_mono
    have hfirst : pair.1 ∈ Set.Ioc 0 time := by
      simpa [intervalTupleSet, prependShift] using
        (hall_box (0 : Fin (steps + 1)) (Set.mem_univ _))
    refine ⟨hfirst, htail_data.1, ?_⟩
    intro i
    have hpositive : 0 < pair.2 i := by
      simpa [prependShift] using hfront i
    have habsolute := hall_box i.succ (Set.mem_univ _)
    change pair.1 + pair.2 i ∈ Set.Ioc 0 time at habsolute
    exact ⟨hpositive, by linarith [habsolute.2]⟩

theorem restrict_frontStrict_eq_orderedInterval
    (time : ℝ) (steps : ℕ) :
    (volume : Measure (Fin (steps + 1) → ℝ)).restrict
        (frontStrictOrderedIntervalTupleSet time steps) =
      (volume : Measure (Fin (steps + 1) → ℝ)).restrict
        (orderedIntervalTupleSet (steps + 1) time) := by
  apply Measure.restrict_congr_set
  have hnull := pi_noninjective_null (steps + 1) volume
    (fun _ ↦ Real.volume_singleton)
  have hinjective_ae : ∀ᵐ times : Fin (steps + 1) → ℝ ∂volume,
      Function.Injective times := by
    rw [ae_iff]
    change (volume : Measure (Fin (steps + 1) → ℝ))
      (InjectiveTupleSet (steps + 1))ᶜ = 0
    exact hnull
  filter_upwards [hinjective_ae] with times hinjective
  apply propext
  constructor
  · exact fun h ↦ h.1
  · intro h
    refine ⟨h, ?_⟩
    have hstrict := h.1.strictMono_of_injective hinjective
    intro i
    exact hstrict (by simp)

theorem map_arrivalTupleEquiv_restrict_waitOrderedSimplex
    (time : ℝ) (steps : ℕ) :
    Measure.map (arrivalTupleEquiv steps)
        (((volume : Measure ℝ).prod
          (volume : Measure (Fin steps → ℝ))).restrict
            (waitOrderedSimplex time steps)) =
      (volume : Measure (Fin (steps + 1) → ℝ)).restrict
        (orderedIntervalTupleSet (steps + 1) time) := by
  let e := arrivalTupleEquiv steps
  calc
    Measure.map e
        (((volume : Measure ℝ).prod
          (volume : Measure (Fin steps → ℝ))).restrict
            (waitOrderedSimplex time steps)) =
        Measure.map e
          (((volume : Measure ℝ).prod
            (volume : Measure (Fin steps → ℝ))).restrict
              (e ⁻¹' frontStrictOrderedIntervalTupleSet time steps)) := by
      rw [waitOrderedSimplex_eq_preimage_frontStrict]
    _ = (Measure.map e
          ((volume : Measure ℝ).prod
            (volume : Measure (Fin steps → ℝ)))).restrict
          (frontStrictOrderedIntervalTupleSet time steps) :=
      (e.restrict_map _ _).symm
    _ = (volume : Measure (Fin (steps + 1) → ℝ)).restrict
          (frontStrictOrderedIntervalTupleSet time steps) := by
      rw [(measurePreserving_arrivalTupleEquiv steps).map_eq]
    _ = _ := restrict_frontStrict_eq_orderedInterval time steps

/-! ## Fubini fibers of the general shear -/

def renewalSimplexJointEvent (time : ℝ) (steps : ℕ)
    (target : Set (Fin (steps + 1) → ℝ)) :
    Set (ℝ × (Fin steps → ℝ)) :=
  waitOrderedSimplex time steps ∩
    (fun pair ↦ prependShift pair.1 pair.2) ⁻¹' target

theorem measurableSet_renewalSimplexJointEvent
    (time : ℝ) (steps : ℕ)
    {target : Set (Fin (steps + 1) → ℝ)}
    (htarget : MeasurableSet target) :
    MeasurableSet (renewalSimplexJointEvent time steps target) :=
  (measurableSet_waitOrderedSimplex time steps).inter
    (htarget.preimage (measurable_prependShiftPair steps))

theorem renewalSimplexJointEvent_fiber
    (time first : ℝ) (steps : ℕ)
    (target : Set (Fin (steps + 1) → ℝ)) :
    Prod.mk first ⁻¹' renewalSimplexJointEvent time steps target =
      if first ∈ Set.Ioc 0 time then
        orderedIntervalTupleSet steps (time - first) ∩
          prependShift first ⁻¹' target
      else ∅ := by
  ext tail
  by_cases hfirst : first ∈ Set.Ioc 0 time
  · simp only [renewalSimplexJointEvent, waitOrderedSimplex,
      orderedIntervalTupleSet, intervalTupleSet, Set.mem_preimage,
      Set.mem_inter_iff, Set.mem_setOf_eq, if_pos hfirst,
      Set.mem_pi, Set.mem_univ, true_implies]
    tauto
  · rw [if_neg hfirst]
    simp only [renewalSimplexJointEvent, waitOrderedSimplex,
      Set.mem_preimage, Set.mem_inter_iff, Set.mem_setOf_eq,
      Set.mem_empty_iff_false]
    constructor
    · intro h
      exact (hfirst h.1.1).elim
    · intro h
      exact h.elim

theorem renewalSimplexJointEvent_volume
    (time : ℝ) (steps : ℕ)
    {target : Set (Fin (steps + 1) → ℝ)}
    (htarget : MeasurableSet target) :
    ((volume : Measure ℝ).prod (volume : Measure (Fin steps → ℝ)))
        (renewalSimplexJointEvent time steps target) =
      ((volume : Measure (Fin (steps + 1) → ℝ)).restrict
        (orderedIntervalTupleSet (steps + 1) time)) target := by
  let e := arrivalTupleEquiv steps
  have hpreimage :
      (fun pair : ℝ × (Fin steps → ℝ) ↦
          prependShift pair.1 pair.2) ⁻¹' target = e ⁻¹' target := by
    ext pair
    rw [Set.mem_preimage, Set.mem_preimage, arrivalTupleEquiv_apply]
  calc
    ((volume : Measure ℝ).prod (volume : Measure (Fin steps → ℝ)))
        (renewalSimplexJointEvent time steps target) =
        (((volume : Measure ℝ).prod
          (volume : Measure (Fin steps → ℝ))).restrict
            (waitOrderedSimplex time steps)) (e ⁻¹' target) := by
      rw [Measure.restrict_apply (htarget.preimage e.measurable)]
      congr 1
      rw [renewalSimplexJointEvent, hpreimage]
      exact inter_comm _ _
    _ = Measure.map e
        (((volume : Measure ℝ).prod
          (volume : Measure (Fin steps → ℝ))).restrict
            (waitOrderedSimplex time steps)) target := by
      rw [Measure.map_apply e.measurable htarget]
    _ = _ := by
      rw [map_arrivalTupleEquiv_restrict_waitOrderedSimplex time steps]

theorem orderedArrivalLebesgueMeasure_apply
    (frequency time : ℝ) (steps : ℕ)
    {target : Set (Fin steps → ℝ)} (htarget : MeasurableSet target) :
    orderedArrivalLebesgueMeasure frequency time steps target =
      ENNReal.ofReal
          (frequency ^ steps * Real.exp (-(frequency * time))) *
        (volume : Measure (Fin steps → ℝ))
          (orderedIntervalTupleSet steps time ∩ target) := by
  rw [orderedArrivalLebesgueMeasure, Measure.smul_apply, smul_eq_mul,
    Measure.restrict_apply htarget]
  congr 1
  exact congrArg volume (inter_comm _ _)

theorem exponentialPDF_mul_orderedArrivalDensity
    (frequency time first : ℝ) (steps : ℕ)
    (hfrequency : 0 < frequency) (hfirst : 0 ≤ first) :
    exponentialPDF frequency first *
        ENNReal.ofReal
          (frequency ^ steps *
            Real.exp (-(frequency * (time - first)))) =
      ENNReal.ofReal
        (frequency ^ (steps + 1) * Real.exp (-(frequency * time))) := by
  have hpow_nonneg : 0 ≤ frequency ^ steps := by positivity
  rw [ENNReal.ofReal_mul hpow_nonneg]
  calc
    exponentialPDF frequency first *
        (ENNReal.ofReal (frequency ^ steps) *
          ENNReal.ofReal (Real.exp (-(frequency * (time - first))))) =
        ENNReal.ofReal (frequency ^ steps) *
          (exponentialPDF frequency first *
            ENNReal.ofReal
              (Real.exp (-(frequency * (time - first))))) := by
      ac_rfl
    _ = ENNReal.ofReal (frequency ^ steps) *
        ENNReal.ofReal
          (frequency * Real.exp (-(frequency * time))) := by
      rw [exponentialPDF_mul_survival frequency time first
        hfrequency hfirst]
    _ = ENNReal.ofReal
        (frequency ^ (steps + 1) * Real.exp (-(frequency * time))) := by
      rw [← ENNReal.ofReal_mul hpow_nonneg]
      congr 1
      rw [pow_succ]
      ring

/-! ## Closure of the all-count renewal equation -/

/-- The arbitrary-tail permutation-chamber/Fubini/shear calculation.  This
is the last analytic premise isolated by
`HigherOrderSortedUniformRenewalEquationFromTwo`; it is now derived for
every tail size (in fact every positive tail size), not stored. -/
theorem higherOrderSortedUniformRenewalEquationFromTwo
    (frequency : ℝ≥0) (hfrequency : 0 < frequency) :
    HigherOrderSortedUniformRenewalEquationFromTwo frequency hfrequency := by
  intro duration steps hsteps target htarget
  let joint : Set (ℝ × (Fin steps → ℝ)) :=
    renewalSimplexJointEvent (duration : ℝ) steps target
  have hjoint : MeasurableSet joint :=
    measurableSet_renewalSimplexJointEvent
      (duration : ℝ) steps htarget
  let fiberVolume : ℝ → ℝ≥0∞ := fun first ↦
    (volume : Measure (Fin steps → ℝ)) (Prod.mk first ⁻¹' joint)
  have hfiberVolume : Measurable fiberVolume := by
    exact measurable_measure_prodMk_left hjoint
  let remainingDensity : ℝ → ℝ≥0∞ := fun first ↦
    ENNReal.ofReal
      ((frequency : ℝ) ^ steps *
        Real.exp (-((frequency : ℝ) *
          ((duration : ℝ) - first))))
  have hremainingDensity : Measurable remainingDensity := by
    dsimp [remainingDensity]
    fun_prop
  have hintegrand : Measurable (fun first ↦
      remainingDensity first * fiberVolume first) :=
    hremainingDensity.mul hfiberVolume
  have hrecurrence_integrand : ∀ first : ℝ,
      (if first ∈ Set.Ioc 0 (duration : ℝ) then
          poissonWeightedSortedTimeMeasure frequency
            (remainingDuration duration first) steps
            (prependShift first ⁻¹' target)
        else 0) =
      remainingDensity first * fiberVolume first := by
    intro first
    by_cases hfirst : first ∈ Set.Ioc 0 (duration : ℝ)
    · rw [if_pos hfirst,
        poissonWeightedSortedTimeMeasure_eq_orderedArrivalLebesgue_all
          frequency (remainingDuration duration first) steps (by omega),
        orderedArrivalLebesgueMeasure_apply
          (frequency : ℝ) (remainingDuration duration first : ℝ)
          steps (htarget.preimage (measurable_prependShift first)),
        coe_remainingDuration_of_le duration first hfirst.2]
      dsimp only [remainingDensity, fiberVolume, joint]
      rw [renewalSimplexJointEvent_fiber
        (duration : ℝ) first steps target, if_pos hfirst]
    · rw [if_neg hfirst]
      have hfiber_zero : fiberVolume first = 0 := by
        dsimp only [fiberVolume, joint]
        rw [renewalSimplexJointEvent_fiber
          (duration : ℝ) first steps target, if_neg hfirst]
        simp
      simp [hfiber_zero]
  have hjoint_measure :
      ((volume : Measure ℝ).prod
        (volume : Measure (Fin steps → ℝ))) joint =
        (volume : Measure (Fin (steps + 1) → ℝ))
          (orderedIntervalTupleSet (steps + 1) (duration : ℝ) ∩
            target) := by
    calc
      ((volume : Measure ℝ).prod
        (volume : Measure (Fin steps → ℝ))) joint =
          ((volume : Measure (Fin (steps + 1) → ℝ)).restrict
            (orderedIntervalTupleSet (steps + 1) (duration : ℝ)))
              target := by
        exact renewalSimplexJointEvent_volume
          (duration : ℝ) steps htarget
      _ = (volume : Measure (Fin (steps + 1) → ℝ))
          (orderedIntervalTupleSet (steps + 1) (duration : ℝ) ∩
            target) := by
        rw [Measure.restrict_apply htarget]
        congr 1
        exact inter_comm _ _
  symm
  calc
    (∫⁻ first, if first ∈ Set.Ioc 0 (duration : ℝ) then
          poissonWeightedSortedTimeMeasure frequency
            (remainingDuration duration first) steps
            (prependShift first ⁻¹' target)
        else 0 ∂(expMeasure (frequency : ℝ))) =
        ∫⁻ first, remainingDensity first * fiberVolume first
          ∂(expMeasure (frequency : ℝ)) := by
      apply lintegral_congr
      exact hrecurrence_integrand
    _ = ∫⁻ first, exponentialPDF (frequency : ℝ) first *
          (remainingDensity first * fiberVolume first) ∂volume := by
      change (∫⁻ first, remainingDensity first * fiberVolume first
          ∂volume.withDensity (exponentialPDF (frequency : ℝ))) = _
      exact lintegral_withDensity_eq_lintegral_mul volume
        (measurable_exponentialPDFReal (frequency : ℝ)).ennreal_ofReal
        hintegrand
    _ = ∫⁻ first,
        ENNReal.ofReal
            ((frequency : ℝ) ^ (steps + 1) *
              Real.exp (-((frequency : ℝ) * (duration : ℝ)))) *
          fiberVolume first ∂volume := by
      apply lintegral_congr
      intro first
      by_cases hfirst : first ∈ Set.Ioc 0 (duration : ℝ)
      · dsimp only [remainingDensity]
        rw [← mul_assoc,
          exponentialPDF_mul_orderedArrivalDensity
            (frequency : ℝ) (duration : ℝ) first steps
            (NNReal.coe_pos.mpr hfrequency) hfirst.1.le]
      · have hfiber_zero : fiberVolume first = 0 := by
          dsimp only [fiberVolume, joint]
          rw [renewalSimplexJointEvent_fiber
            (duration : ℝ) first steps target, if_neg hfirst]
          simp
        simp [hfiber_zero]
    _ = ENNReal.ofReal
          ((frequency : ℝ) ^ (steps + 1) *
            Real.exp (-((frequency : ℝ) * (duration : ℝ)))) *
        (∫⁻ first, fiberVolume first ∂volume) :=
      lintegral_const_mul _ hfiberVolume
    _ = ENNReal.ofReal
          ((frequency : ℝ) ^ (steps + 1) *
            Real.exp (-((frequency : ℝ) * (duration : ℝ)))) *
        ((volume : Measure ℝ).prod
          (volume : Measure (Fin steps → ℝ))) joint := by
      rw [Measure.prod_apply hjoint]
    _ = orderedArrivalLebesgueMeasure
          (frequency : ℝ) (duration : ℝ) (steps + 1) target := by
      rw [orderedArrivalLebesgueMeasure_apply
        (frequency : ℝ) (duration : ℝ) (steps + 1) htarget,
        hjoint_measure]
    _ = poissonWeightedSortedTimeMeasure frequency duration
          (steps + 1) target := by
      rw [poissonWeightedSortedTimeMeasure_eq_orderedArrivalLebesgue_all
        frequency duration (steps + 1) (by omega)]

/-- The exact all-count conditional order-statistics identity: exponential
renewal arrivals before every horizon are the stable sorted iid interval
labels under the genuine Poisson count weights. -/
theorem conditionalOrderStatisticsIdentity_all
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency) :
    ConditionalOrderStatisticsIdentity frequency duration hfrequency :=
  conditionalOrderStatisticsIdentity_of_higherOrderFromTwo
    frequency hfrequency
      (higherOrderSortedUniformRenewalEquationFromTwo frequency hfrequency)
    duration

def orderedArrivalOrderStatisticsAllScope : String :=
  "exact arbitrary-count conditional order-statistics identity, derived from atomless iid permutation chambers, factorial aggregation, normalized finite interval products, Poisson-factorial cancellation, a volume-preserving additive arrival shear, null tie walls, and a full Fubini renewal calculation including the T=0 boundary; no event-time process, restart, cadlag, tightness, or process-convergence conclusion"

end

end OrderedArrivalOrderStatistics

end Foundation.Rung0

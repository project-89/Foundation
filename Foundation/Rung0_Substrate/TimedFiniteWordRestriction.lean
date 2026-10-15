/-
Rung 0 — honest finite-horizon restriction for timed Markov words.

The time coordinates in `TimedFiniteWordLaw` are exchangeable auxiliary
labels, not transition identifiers.  Restricting a word to a smaller horizon
therefore filters the labels whose times are at most the new horizon,
re-enumerates those survivors in their original label order, and truncates the
already chronological Markov skeleton by the *number* of survivors.

In particular, it is wrong to retain the first `elapsedCount` labels: elapsed
labels need not form an initial segment of the auxiliary label order.
-/
import Foundation.Rung0_Substrate.TimedFiniteWordLaw
import Mathlib.Data.Finset.Sort

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory
open scoped BigOperators ENNReal NNReal Nat ProbabilityTheory

namespace TimedFiniteWordRestriction

open ClockedFiniteWordLaw
open FiniteOscillatorFluctuationTheorem
open TimedFiniteWordLaw

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]

/-- Auxiliary labels whose physical times survive restriction to `horizon`. -/
def survivorLabels (horizon : ℝ) (timed : TimedFiniteWord State) :
    Finset (Fin (count timed)) :=
  Finset.univ.filter fun i ↦ eventTimes timed i ≤ horizon

/-- Number of auxiliary labels surviving restriction to `horizon`. -/
def survivorCount (horizon : ℝ) (timed : TimedFiniteWord State) : ℕ :=
  (survivorLabels horizon timed).card

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem survivorCount_le (horizon : ℝ) (timed : TimedFiniteWord State) :
    survivorCount horizon timed ≤ count timed := by
  unfold survivorCount survivorLabels
  calc
    (Finset.univ.filter fun i : Fin (TimedFiniteWordLaw.count timed) ↦
        eventTimes timed i ≤ horizon).card ≤
        (Finset.univ : Finset (Fin (TimedFiniteWordLaw.count timed))).card :=
      Finset.card_le_card (Finset.filter_subset _ _)
    _ = count timed := by simp

/-- Increasing enumeration of the surviving *auxiliary labels*.  This order
is only a deterministic relabeling device; it is not chronological order. -/
def survivorLabel (horizon : ℝ) (timed : TimedFiniteWord State) :
    Fin (survivorCount horizon timed) → Fin (count timed) :=
  fun i ↦ ↑((survivorLabels horizon timed).orderIsoOfFin rfl i)

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem survivorLabel_mem (horizon : ℝ) (timed : TimedFiniteWord State)
    (i : Fin (survivorCount horizon timed)) :
    survivorLabel horizon timed i ∈ survivorLabels horizon timed :=
  ((survivorLabels horizon timed).orderIsoOfFin rfl i).property

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem survivorLabel_time_le (horizon : ℝ) (timed : TimedFiniteWord State)
    (i : Fin (survivorCount horizon timed)) :
    eventTimes timed (survivorLabel horizon timed i) ≤ horizon := by
  simpa [survivorLabels] using survivorLabel_mem horizon timed i

/-- The chronological skeleton prefix selected by the number of survivors. -/
def restrictedPath (horizon : ℝ) (timed : TimedFiniteWord State) :
    FinitePath State (survivorCount horizon timed) :=
  fun i ↦ path timed
    (Fin.castLE (Nat.succ_le_succ (survivorCount_le horizon timed)) i)

/-- Correct restriction of one timed word to a smaller physical horizon.

Surviving labels are filtered and re-enumerated.  The Markov skeleton is
truncated by their cardinality, because skeleton transitions are already in
chronological order and auxiliary labels are not transition identities. -/
def restrictHorizon (horizon : ℝ) (timed : TimedFiniteWord State) :
    TimedFiniteWord State :=
  ⟨⟨survivorCount horizon timed, restrictedPath horizon timed⟩,
    fun i ↦ eventTimes timed (survivorLabel horizon timed i)⟩

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp]
theorem count_restrictHorizon (horizon : ℝ) (timed : TimedFiniteWord State) :
    count (restrictHorizon horizon timed) = survivorCount horizon timed :=
  rfl

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp]
theorem eventTimes_restrictHorizon (horizon : ℝ) (timed : TimedFiniteWord State)
    (i : Fin (survivorCount horizon timed)) :
    eventTimes (restrictHorizon horizon timed) i =
      eventTimes timed (survivorLabel horizon timed i) :=
  rfl

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp]
theorem path_restrictHorizon (horizon : ℝ) (timed : TimedFiniteWord State)
    (i : Fin (survivorCount horizon timed + 1)) :
    path (restrictHorizon horizon timed) i = restrictedPath horizon timed i :=
  rfl

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem survivorCount_eq_elapsedCount (horizon : ℝ)
    (timed : TimedFiniteWord State) :
    survivorCount horizon timed = elapsedCount timed horizon := by
  classical
  unfold survivorCount survivorLabels elapsedCount
  rw [Finset.card_filter]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem sum_survivorLabel (horizon : ℝ) (timed : TimedFiniteWord State)
    (f : Fin (count timed) → ℕ) :
    (∑ i : Fin (survivorCount horizon timed),
        f (survivorLabel horizon timed i)) =
      ∑ i ∈ survivorLabels horizon timed, f i := by
  classical
  let e := (survivorLabels horizon timed).orderIsoOfFin rfl
  calc
    (∑ i : Fin (survivorCount horizon timed),
        f (survivorLabel horizon timed i)) =
        ∑ i : {i // i ∈ survivorLabels horizon timed}, f i := by
      apply Fintype.sum_equiv e.toEquiv
      intro i
      rfl
    _ = ∑ i ∈ survivorLabels horizon timed, f i := by
      exact Finset.sum_attach (survivorLabels horizon timed) f

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem elapsedCount_restrictHorizon (horizon time : ℝ)
    (timed : TimedFiniteWord State) (htime : time ≤ horizon) :
    elapsedCount (restrictHorizon horizon timed) time =
      elapsedCount timed time := by
  classical
  unfold elapsedCount
  simp only [count_restrictHorizon, eventTimes_restrictHorizon]
  change (∑ i : Fin (survivorCount horizon timed),
      if eventTimes timed (survivorLabel horizon timed i) ≤ time then 1 else 0) =
    ∑ i : Fin (count timed), if eventTimes timed i ≤ time then 1 else 0
  calc
    _ = ∑ i ∈ survivorLabels horizon timed,
          if eventTimes timed i ≤ time then 1 else 0 :=
      sum_survivorLabel horizon timed
        (fun i ↦ if eventTimes timed i ≤ time then 1 else 0)
    _ = ∑ i ∈ (Finset.univ.filter fun i : Fin (TimedFiniteWordLaw.count timed) ↦
          eventTimes timed i ≤ time), 1 := by
      rw [← Finset.sum_filter]
      apply Finset.sum_congr
      · ext i
        constructor
        · intro hi
          exact Finset.mem_filter.2 ⟨Finset.mem_univ i,
            (Finset.mem_filter.1 hi).2⟩
        · intro hi
          have hitime := (Finset.mem_filter.1 hi).2
          exact Finset.mem_filter.2
            ⟨by
              simp only [survivorLabels, Finset.mem_filter, Finset.mem_univ,
                true_and]
              exact hitime.trans htime,
            hitime⟩
      · intro i _hi
        rfl
    _ = _ := by
      rw [Finset.sum_filter]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem restricted_times_le (horizon : ℝ) (timed : TimedFiniteWord State) :
    ∀ i, eventTimes (restrictHorizon horizon timed) i ≤ horizon := by
  intro i
  exact survivorLabel_time_le horizon timed i

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem stateAt_restrictHorizon (horizon time : ℝ)
    (timed : TimedFiniteWord State) (htime : time ≤ horizon) :
    stateAt (restrictHorizon horizon timed) time = stateAt timed time := by
  unfold stateAt restrictHorizon restrictedPath path
  apply congrArg timed.1.2
  apply Fin.ext
  exact elapsedCount_restrictHorizon horizon time timed htime

/-! ## Measurability of the dependent restriction map -/

/-- Region on which exactly the fixed auxiliary-label set `labels` survives. -/
def labelRegion {steps : ℕ} (horizon : ℝ) (labels : Finset (Fin steps)) :
    Set (Fin steps → ℝ) :=
  {times | ∀ i, times i ∈ if i ∈ labels then Set.Iic horizon else Set.Ioi horizon}

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurableSet_labelRegion {steps : ℕ} (horizon : ℝ)
    (labels : Finset (Fin steps)) :
    MeasurableSet (labelRegion horizon labels) := by
  unfold labelRegion
  apply MeasurableSet.univ_pi'
  intro i
  split_ifs
  · exact measurableSet_Iic
  · exact measurableSet_Ioi

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem mem_labelRegion_iff_survivorLabels_eq
    (word : ClockedFiniteWord State) (horizon : ℝ)
    (labels : Finset (Fin word.1)) (times : Fin word.1 → ℝ) :
    times ∈ labelRegion horizon labels ↔
      survivorLabels horizon (insertTimes word times) = labels := by
  classical
  constructor
  · intro htimes
    unfold survivorLabels
    change (Finset.univ.filter fun i : Fin word.1 ↦ times i ≤ horizon) = labels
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
    unfold survivorLabels at heq
    change (Finset.univ.filter fun i : Fin word.1 ↦ times i ≤ horizon) = labels at heq
    have hmem : times i ≤ horizon ↔ i ∈ labels := by
      have := Finset.ext_iff.mp heq i
      simpa using this
    by_cases hi : i ∈ labels
    · have hle : times i ≤ horizon := hmem.mpr hi
      rw [if_pos hi]
      exact hle
    · have hnot : ¬times i ≤ horizon := by
        intro hle
        exact hi (hmem.mp hle)
      rw [if_neg hi]
      exact lt_of_not_ge hnot

/-- Fixed-output-word version of restriction on one survivor-label region. -/
def restrictedWordForLabels (word : ClockedFiniteWord State)
    (labels : Finset (Fin word.1)) : ClockedFiniteWord State :=
  ⟨labels.card, fun i ↦ word.2
    (Fin.castLE (Nat.succ_le_succ (by
      simpa using Finset.card_le_card (show labels ⊆ Finset.univ by simp))) i)⟩

/-- Select the fixed label set and enumerate it in increasing original-label order. -/
def selectLabelTimes {steps : ℕ} (labels : Finset (Fin steps))
    (times : Fin steps → ℝ) : Fin labels.card → ℝ :=
  fun i ↦ times ↑(labels.orderIsoOfFin rfl i)

/-- Restriction formula with a fixed survivor set, used on one measurable region. -/
def restrictForLabels (word : ClockedFiniteWord State)
    (labels : Finset (Fin word.1)) (times : Fin word.1 → ℝ) :
    TimedFiniteWord State :=
  insertTimes (restrictedWordForLabels word labels) (selectLabelTimes labels times)

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurable_restrictForLabels (word : ClockedFiniteWord State)
    (labels : Finset (Fin word.1)) :
    Measurable (restrictForLabels word labels) := by
  apply (measurable_insertTimes (restrictedWordForLabels word labels)).comp
  exact measurable_pi_lambda _ fun i ↦ measurable_pi_apply _

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem restrictHorizon_insertTimes_eq_restrictForLabels
    (word : ClockedFiniteWord State) (horizon : ℝ)
    (labels : Finset (Fin word.1)) (times : Fin word.1 → ℝ)
    (heq : survivorLabels horizon (insertTimes word times) = labels) :
    restrictHorizon horizon (insertTimes word times) =
      restrictForLabels word labels times := by
  subst labels
  rfl

omit [Fintype State] [Nonempty State] [DecidableEq State] in
/-- The correct survivor-filtering restriction is measurable despite changing
the dependent count fiber.  The proof partitions each fixed input word fiber
by its finite survivor-label set. -/
theorem measurable_restrictHorizon (horizon : ℝ) :
    Measurable (restrictHorizon horizon :
      TimedFiniteWord State → TimedFiniteWord State) := by
  intro s hs
  rw [MeasurableSpace.measurableSet_iInf]
  intro word
  change MeasurableSet
    ((fun times : Fin word.1 → ℝ ↦
      restrictHorizon horizon (insertTimes word times)) ⁻¹' s)
  have hset :
      (fun times : Fin word.1 → ℝ ↦
        restrictHorizon horizon (insertTimes word times)) ⁻¹' s =
        ⋃ labels : Finset (Fin word.1),
          labelRegion horizon labels ∩ (restrictForLabels word labels) ⁻¹' s := by
    ext times
    constructor
    · intro hmem
      refine Set.mem_iUnion.2
        ⟨survivorLabels horizon (insertTimes word times), ?_⟩
      constructor
      · exact (mem_labelRegion_iff_survivorLabels_eq word horizon _ times).2 rfl
      · change restrictForLabels word
            (survivorLabels horizon (insertTimes word times)) times ∈ s
        rwa [← restrictHorizon_insertTimes_eq_restrictForLabels word horizon _ times rfl]
    · intro hmem
      obtain ⟨labels, hregion, hs⟩ := Set.mem_iUnion.1 hmem
      have heq := (mem_labelRegion_iff_survivorLabels_eq
        word horizon labels times).1 hregion
      change restrictHorizon horizon (insertTimes word times) ∈ s
      rwa [restrictHorizon_insertTimes_eq_restrictForLabels
        word horizon labels times heq]
  rw [hset]
  apply MeasurableSet.iUnion
  intro labels
  exact (measurableSet_labelRegion horizon labels).inter
    ((measurable_restrictForLabels word labels) hs)

/-! ## Exact restriction composition -/

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem survivorCount_restrictHorizon (larger smaller : ℝ)
    (timed : TimedFiniteWord State) (hsmall : smaller ≤ larger) :
    survivorCount smaller (restrictHorizon larger timed) =
      survivorCount smaller timed := by
  rw [survivorCount_eq_elapsedCount, survivorCount_eq_elapsedCount,
    elapsedCount_restrictHorizon larger smaller timed hsmall]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem survivorLabel_restrictHorizon (larger smaller : ℝ)
    (timed : TimedFiniteWord State) (hsmall : smaller ≤ larger)
    (i : Fin (survivorCount smaller (restrictHorizon larger timed))) :
    survivorLabel larger timed
        (survivorLabel smaller (restrictHorizon larger timed) i) =
      survivorLabel smaller timed
        (Fin.cast (survivorCount_restrictHorizon larger smaller timed hsmall) i) := by
  classical
  let nested := restrictHorizon larger timed
  let A := survivorLabels larger timed
  let B := survivorLabels smaller nested
  let C := survivorLabels smaller timed
  have hc : B.card = C.card :=
    survivorCount_restrictHorizon larger smaller timed hsmall
  let f : Fin B.card ↪o Fin (count timed) :=
    (B.orderEmbOfFin rfl).trans (A.orderEmbOfFin rfl)
  let g : Fin B.card ↪o Fin (count timed) :=
    (Fin.castOrderIso hc).toOrderEmbedding.trans (C.orderEmbOfFin rfl)
  have hrange : Set.range f = Set.range g := by
    ext x
    constructor
    · rintro ⟨j, rfl⟩
      have hjB : (B.orderEmbOfFin rfl j) ∈ B := B.orderEmbOfFin_mem rfl j
      have hjSmall : eventTimes nested (B.orderEmbOfFin rfl j) ≤ smaller := by
        simpa [B, survivorLabels] using hjB
      have hxSmall :
          eventTimes timed (A.orderEmbOfFin rfl (B.orderEmbOfFin rfl j)) ≤ smaller := by
        simpa [nested, A, eventTimes_restrictHorizon, survivorLabel] using hjSmall
      have hxC : A.orderEmbOfFin rfl (B.orderEmbOfFin rfl j) ∈ C := by
        simp [C, survivorLabels, hxSmall]
      let c : C := ⟨A.orderEmbOfFin rfl (B.orderEmbOfFin rfl j), hxC⟩
      let k : Fin C.card := (C.orderIsoOfFin rfl).symm c
      refine ⟨Fin.cast hc.symm k, ?_⟩
      change C.orderEmbOfFin rfl (Fin.cast hc (Fin.cast hc.symm k)) =
        A.orderEmbOfFin rfl (B.orderEmbOfFin rfl j)
      simp only [Fin.cast_cast, Fin.cast_refl]
      change ((C.orderIsoOfFin rfl) k).val = c.val
      exact congrArg Subtype.val ((C.orderIsoOfFin rfl).apply_symm_apply c)
    · rintro ⟨j, rfl⟩
      have hxC : C.orderEmbOfFin rfl (Fin.cast hc j) ∈ C :=
        C.orderEmbOfFin_mem rfl _
      have hxSmall : eventTimes timed
          (C.orderEmbOfFin rfl (Fin.cast hc j)) ≤ smaller := by
        simpa [C, survivorLabels] using hxC
      have hxLarge : eventTimes timed
          (C.orderEmbOfFin rfl (Fin.cast hc j)) ≤ larger := hxSmall.trans hsmall
      have hxA : C.orderEmbOfFin rfl (Fin.cast hc j) ∈ A := by
        simp [A, survivorLabels, hxLarge]
      let a : A := ⟨C.orderEmbOfFin rfl (Fin.cast hc j), hxA⟩
      let k : Fin A.card := (A.orderIsoOfFin rfl).symm a
      have hkval : A.orderEmbOfFin rfl k = C.orderEmbOfFin rfl (Fin.cast hc j) := by
        change ((A.orderIsoOfFin rfl) k).val = a.val
        exact congrArg Subtype.val ((A.orderIsoOfFin rfl).apply_symm_apply a)
      have hAnested : A.card = count nested := by rfl
      let kn : Fin (count nested) := Fin.cast hAnested k
      have hknLabel : survivorLabel larger timed kn = A.orderEmbOfFin rfl k := by
        apply Fin.ext
        rfl
      have hkSmall : eventTimes nested kn ≤ smaller := by
        rw [eventTimes_restrictHorizon, hknLabel, hkval]
        exact hxSmall
      have hkB : kn ∈ B := by
        dsimp [B]
        unfold survivorLabels
        simp only [Finset.mem_filter, Finset.mem_univ, true_and]
        exact hkSmall
      let b : B := ⟨kn, hkB⟩
      let ell : Fin B.card := (B.orderIsoOfFin rfl).symm b
      refine ⟨ell, ?_⟩
      change A.orderEmbOfFin rfl (B.orderEmbOfFin rfl ell) =
        C.orderEmbOfFin rfl (Fin.cast hc j)
      rw [← hkval]
      congr 1
      have hbeq : (B.orderIsoOfFin rfl) ell = b := by
        dsimp [ell]
        exact (B.orderIsoOfFin rfl).apply_symm_apply b
      have hb := congrArg Subtype.val hbeq
      apply Fin.ext
      calc
        (B.orderEmbOfFin rfl ell).val = kn.val := congrArg Fin.val hb
        _ = k.val := rfl
  have hfg : f = g := (OrderEmbedding.range_inj).mp hrange
  have := DFunLike.congr_fun hfg i
  exact this

omit [Fintype State] [Nonempty State] [DecidableEq State] in
/-- Horizon restriction is exactly projective on raw timed words.  Filtering
to `larger` and then `smaller` gives the same dependent word as filtering
directly to `smaller`; this includes the re-enumerated auxiliary labels and
the truncated chronological skeleton. -/
theorem restrictHorizon_restrictHorizon (larger smaller : ℝ)
    (timed : TimedFiniteWord State) (hsmall : smaller ≤ larger) :
    restrictHorizon smaller (restrictHorizon larger timed) =
      restrictHorizon smaller timed := by
  let nested := restrictHorizon larger timed
  have hc : survivorCount smaller nested = survivorCount smaller timed :=
    survivorCount_restrictHorizon larger smaller timed hsmall
  have hpath : HEq (restrictedPath smaller nested) (restrictedPath smaller timed) := by
    apply (Fin.heq_fun_iff (congrArg (fun n : ℕ ↦ n + 1) hc)).2
    intro j
    unfold restrictedPath
    change path timed _ = path timed _
    apply congrArg (path timed)
    apply Fin.ext
    rfl
  have hword :
      (restrictHorizon smaller nested).1 = (restrictHorizon smaller timed).1 :=
    Sigma.ext hc hpath
  apply Sigma.ext hword
  apply (Fin.heq_fun_iff hc).2
  intro j
  change eventTimes timed
      (survivorLabel larger timed (survivorLabel smaller nested j)) =
    eventTimes timed (survivorLabel smaller timed
      ⟨j, hc ▸ j.isLt⟩)
  apply congrArg (eventTimes timed)
  calc
    survivorLabel larger timed (survivorLabel smaller nested j) =
        survivorLabel smaller timed (Fin.cast hc j) :=
      survivorLabel_restrictHorizon larger smaller timed hsmall j
    _ = survivorLabel smaller timed ⟨j, hc ▸ j.isLt⟩ := by
      congr 1

omit [Fintype State] [Nonempty State] [DecidableEq State] in
/-- Functorial pushforward consequence of raw restriction projectivity.  This
holds for every input measure, but it does **not** say that the separately
constructed `timedFiniteWordMeasure` at the smaller horizon is the restriction
of its larger-horizon counterpart. -/
theorem map_restrictHorizon_restrictHorizon (larger smaller : ℝ)
    (μ : Measure (TimedFiniteWord State)) (hsmall : smaller ≤ larger) :
    Measure.map (restrictHorizon smaller)
        (Measure.map (restrictHorizon larger) μ) =
      Measure.map (restrictHorizon smaller) μ := by
  rw [Measure.map_map (measurable_restrictHorizon smaller)
    (measurable_restrictHorizon larger)]
  apply Measure.map_congr
  filter_upwards [] with timed
  exact restrictHorizon_restrictHorizon larger smaller timed hsmall

/-! ## The tempting prefix shortcut is false -/

/-- A two-label word whose later auxiliary label occurs earlier in physical
time.  Its skeleton is deliberately constant: the example concerns the label
bookkeeping, not oscillator dynamics. -/
def nonPrefixLabelExample : TimedFiniteWord Bool :=
  ⟨⟨2, fun _ ↦ false⟩,
    fun i ↦ if (i : ℕ) = 0 then (3 / 4 : ℝ) else (1 / 4 : ℝ)⟩

/-- At horizon `1/2`, exactly one label has elapsed, but label zero has not.
Thus the survivors cannot in general be obtained by taking the first
`elapsedCount` auxiliary labels. -/
theorem naive_first_elapsed_label_need_not_survive :
    elapsedCount nonPrefixLabelExample (1 / 2 : ℝ) = 1 ∧
      ¬ eventTimes nonPrefixLabelExample (0 : Fin 2) ≤ (1 / 2 : ℝ) ∧
      eventTimes nonPrefixLabelExample (1 : Fin 2) ≤ (1 / 2 : ℝ) := by
  change
    (∑ i : Fin 2,
      if (if (i : ℕ) = 0 then (3 / 4 : ℝ) else 1 / 4) ≤ 1 / 2 then 1 else 0) = 1 ∧
      ¬(3 / 4 : ℝ) ≤ 1 / 2 ∧ (1 / 4 : ℝ) ≤ 1 / 2
  constructor
  · rw [Fin.sum_univ_two]
    norm_num
  · norm_num

/-- Registration node for the exact pathwise restriction theorem.  A
law-level pushforward still requires a marked-Poisson thinning theorem and
fixed-step Markov-prefix marginalization; neither is asserted here. -/
def node_timedFiniteWord_exactRestrictionProjectivity : NodeMeta :=
  { decl := ``restrictHorizon_restrictHorizon
    rung := 0
    kind := .proven
    root := .mathematics
    title := "TIMED FINITE-WORD RESTRICTION: measurable survivor filtering, correct auxiliary-label re-enumeration, chronological-prefix truncation, and exact pathwise projectivity"
    paper := "Raw-carrier projectivity only; no timed-law pushforward, independent increments, restart, cadlag process, tightness, or process-limit claim" }

def timedFiniteWordRestrictionScope : String :=
  "measurable raw finite-horizon restriction; filter auxiliary labels by time, re-enumerate survivors in label order, truncate the already chronological skeleton by survivor count; exact elapsed-state preservation below the smaller horizon and exact restrict-twice/restrict-once equality; formal counterexample to taking the first elapsedCount labels; no measure-level projective family, independent increments, Markov restart, cadlag carrier, filtration, stopping-time control, tightness, or process convergence"

end

end TimedFiniteWordRestriction

end Foundation.Rung0

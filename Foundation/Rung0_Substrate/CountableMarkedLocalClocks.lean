/-
Phase51: explicit countable independent count/time/label/thinning coordinates.
No Poisson-process or graphical-existence property is supplied as a premise.
-/
import Foundation.Rung0_Substrate.TimedFiniteWordLawProjectivity
import Foundation.Rung0_Substrate.TimedFiniteWordLawFinalProjectivity
import Foundation.Rung0_Substrate.OrderedArrivalOrderStatisticsAll
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock
import Mathlib.Probability.Independence.InfinitePi
import Mathlib.Probability.BorelCantelli
import Mathlib.Probability.Distributions.Poisson.Basic

namespace Foundation.Rung0
namespace CountableMarkedLocalClocks

open MeasureTheory ProbabilityTheory Set Filter
open scoped BigOperators ENNReal NNReal Topology

noncomputable section

abbrev Cell := ℕ × ℕ
abbrev Label := Fin 4
abbrev Mark := ℝ × (Label × ℝ)
abbrev CellSample := ℕ × (ℕ → Mark)
abbrev Sample := Cell → CellSample

def labelMeasure : Measure Label := (PMF.uniformOfFintype Label).toMeasure

instance labelMeasure_probability : IsProbabilityMeasure labelMeasure := by
  unfold labelMeasure
  infer_instance

def markMeasure (duration : ℝ≥0) : Measure Mark :=
  (TimedFiniteWordLaw.intervalTimeLaw duration).prod
    (labelMeasure.prod (TimedFiniteWordLaw.intervalTimeLaw 1))

instance markMeasure_probability (duration : ℝ≥0) : IsProbabilityMeasure (markMeasure duration) := by
  unfold markMeasure
  infer_instance

def markSequenceMeasure (duration : ℝ≥0) : Measure (ℕ → Mark) :=
  Measure.infinitePi (fun _ : ℕ => markMeasure duration)

instance markSequenceMeasure_probability (duration : ℝ≥0) :
    IsProbabilityMeasure (markSequenceMeasure duration) := by
  unfold markSequenceMeasure
  infer_instance

def cellMeasure (rate duration : ℝ≥0) : Measure CellSample :=
  (poissonMeasure (rate * duration)).prod (markSequenceMeasure duration)

instance cellMeasure_probability (rate duration : ℝ≥0) :
    IsProbabilityMeasure (cellMeasure rate duration) := by
  unfold cellMeasure
  infer_instance

/-- Count, times, four labels and thinning marks are explicit independent products. -/
def clockMeasure (rate duration : ℝ≥0) : Measure Sample :=
  Measure.infinitePi (fun _ : Cell => cellMeasure rate duration)

instance clockMeasure_isProbabilityMeasure (rate duration : ℝ≥0) :
    IsProbabilityMeasure (clockMeasure rate duration) := by
  unfold clockMeasure
  infer_instance

theorem clockMeasure_probability (rate duration : ℝ≥0) :
    IsProbabilityMeasure (clockMeasure rate duration) := inferInstance

def count (sample : Sample) (cell : Cell) : ℕ := (sample cell).1

def mark (sample : Sample) (cell : Cell) (rank : ℕ) : Mark := (sample cell).2 rank

def eventTime (duration : ℝ≥0) (sample : Sample) (cell : Cell) (rank : ℕ) : ℝ :=
  (cell.2 : ℝ) * duration + (mark sample cell rank).1

def word (sample : Sample) (cell : Cell) : List Mark :=
  List.ofFn (fun rank : Fin (count sample cell) => mark sample cell rank.val)

theorem word_length (sample : Sample) (cell : Cell) :
    (word sample cell).length = count sample cell := by simp [word]

theorem measurable_count (cell : Cell) : Measurable (fun sample => count sample cell) := by
  unfold count
  fun_prop

@[fun_prop] theorem measurable_mark (cell : Cell) (rank : ℕ) :
    Measurable (fun sample => mark sample cell rank) := by
  unfold mark
  fun_prop

theorem measurable_eventTime (duration : ℝ≥0) (cell : Cell) (rank : ℕ) :
    Measurable (fun sample => eventTime duration sample cell rank) := by
  unfold eventTime mark
  fun_prop

theorem clockMeasure_map_cell (rate duration : ℝ≥0) (cell : Cell) :
    (clockMeasure rate duration).map (fun sample => sample cell) = cellMeasure rate duration := by
  exact Measure.infinitePi_map_eval _ _

theorem cellMeasure_map_count (rate duration : ℝ≥0) :
    (cellMeasure rate duration).map Prod.fst = poissonMeasure (rate * duration) := by
  simp [cellMeasure]

theorem cellMeasure_map_marks (rate duration : ℝ≥0) :
    (cellMeasure rate duration).map Prod.snd = markSequenceMeasure duration := by
  simp [cellMeasure]

theorem clockMeasure_map_count (rate duration : ℝ≥0) (cell : Cell) :
    (clockMeasure rate duration).map (fun sample => count sample cell) =
      poissonMeasure (rate * duration) := by
  rw [show (fun sample => count sample cell) = Prod.fst ∘ (fun sample => sample cell) by rfl,
    ← Measure.map_map (by fun_prop) (by fun_prop), clockMeasure_map_cell,
    cellMeasure_map_count]

theorem clockMeasure_map_mark (rate duration : ℝ≥0) (cell : Cell) (rank : ℕ) :
    (clockMeasure rate duration).map (fun sample => mark sample cell rank) = markMeasure duration := by
  rw [show (fun sample => mark sample cell rank) =
      (fun marks : ℕ → Mark => marks rank) ∘ Prod.snd ∘ (fun sample => sample cell) by rfl,
    ← Measure.map_map (by fun_prop) (by fun_prop),
    ← Measure.map_map (by fun_prop) (by fun_prop), clockMeasure_map_cell, cellMeasure_map_marks]
  exact Measure.infinitePi_map_eval _ _

theorem clock_cells_independent (rate duration : ℝ≥0) :
    iIndepFun (fun cell (sample : Sample) => sample cell) (clockMeasure rate duration) :=
  iIndepFun_infinitePi (X := fun _ => id) (fun _ => measurable_id)

theorem clock_counts_independent (rate duration : ℝ≥0) :
    iIndepFun (fun cell (sample : Sample) => count sample cell) (clockMeasure rate duration) :=
  iIndepFun_infinitePi (X := fun _ => Prod.fst) (fun _ => by fun_prop)

theorem cell_count_marks_independent (rate duration : ℝ≥0) :
    IndepFun Prod.fst Prod.snd (cellMeasure rate duration) := by
  exact indepFun_prod measurable_id measurable_id

theorem cell_count_atom (rate duration : ℝ≥0) (cell : Cell) (n : ℕ) :
    clockMeasure rate duration {sample | count sample cell = n} =
      ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0)) *
        ((rate * duration : ℝ≥0) : ℝ) ^ n / (n.factorial : ℝ)) := by
  rw [← poissonMeasure_singleton]
  rw [← clockMeasure_map_count rate duration cell, Measure.map_apply (measurable_count cell)
    (measurableSet_singleton n)]
  rfl

theorem inactive_cell_probability (rate duration : ℝ≥0) (cell : Cell) :
    clockMeasure rate duration {sample | count sample cell = 0} =
      ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0))) := by
  rw [cell_count_atom]
  simp

theorem clockMeasure_map_reservoir (rate duration : ℝ≥0) (cell : Cell) :
    (clockMeasure rate duration).map (fun sample => (sample cell).2) =
      markSequenceMeasure duration := by
  rw [show (fun sample : Sample => (sample cell).2) = Prod.snd ∘ (fun sample => sample cell)
    by rfl, ← Measure.map_map (by fun_prop) (by fun_prop), clockMeasure_map_cell,
    cellMeasure_map_marks]

theorem clock_marks_independent (rate duration : ℝ≥0) :
    iIndepFun (fun index : Cell × ℕ => fun sample => mark sample index.1 index.2)
      (clockMeasure rate duration) := by
  apply iIndepFun_uncurry' (fun cell rank => measurable_mark cell rank)
  · exact iIndepFun_infinitePi (X := fun _ => Prod.snd) (fun _ => by fun_prop)
  · intro cell
    rw [iIndepFun_iff_map_fun_eq_infinitePi_map (fun rank => measurable_mark cell rank)]
    change (clockMeasure rate duration).map (fun sample => (sample cell).2) = _
    rw [clockMeasure_map_reservoir]
    simp_rw [clockMeasure_map_mark]
    rfl

theorem clockMeasure_map_time (rate duration : ℝ≥0) (cell : Cell) (rank : ℕ) :
    (clockMeasure rate duration).map (fun sample => (mark sample cell rank).1) =
      TimedFiniteWordLaw.intervalTimeLaw duration := by
  rw [show (fun sample => (mark sample cell rank).1) =
    Prod.fst ∘ (fun sample => mark sample cell rank) by rfl,
    ← Measure.map_map (by fun_prop) (measurable_mark cell rank), clockMeasure_map_mark]
  simp [markMeasure]

theorem reservoir_time_support (rate duration : ℝ≥0) (hduration : 0 < duration) :
    ∀ᵐ sample ∂clockMeasure rate duration, ∀ cell rank,
      (mark sample cell rank).1 ∈ Ioc (0 : ℝ) duration := by
  rw [ae_all_iff]
  intro cell
  rw [ae_all_iff]
  intro rank
  have hs : ∀ᵐ time ∂TimedFiniteWordLaw.intervalTimeLaw duration,
      time ∈ Ioc (0 : ℝ) duration := by
    rw [ae_iff]
    change TimedFiniteWordLaw.intervalTimeLaw duration (Ioc (0 : ℝ) duration)ᶜ = 0
    rw [measure_compl measurableSet_Ioc (measure_ne_top _ _)]
    simp [TimedFiniteWordLaw.intervalTimeLaw_apply_Ioc duration hduration]
  rw [← clockMeasure_map_time rate duration cell rank] at hs
  exact ae_of_ae_map (by fun_prop) hs

theorem two_shifted_times_ne (rate duration : ℝ≥0) (hduration : 0 < duration)
    (first second : Cell × ℕ) (hne : first ≠ second) (s t : ℝ) :
    ∀ᵐ sample ∂clockMeasure rate duration,
      s + (mark sample first.1 first.2).1 ≠ t + (mark sample second.1 second.2).1 := by
  let μ := TimedFiniteWordLaw.intervalTimeLaw duration
  let D : Set (ℝ × ℝ) := {pair | s + pair.1 = t + pair.2}
  have hD : MeasurableSet D := measurableSet_eq_fun (by fun_prop) (by fun_prop)
  have hnull : (μ.prod μ) D = 0 := by
    apply Measure.measure_prod_null_of_ae_null hD
    filter_upwards [] with x
    have hset : Prod.mk x ⁻¹' D = {s + x - t} := by
      ext y
      simp only [Set.mem_preimage, Set.mem_setOf_eq, Set.mem_singleton_iff, D]
      constructor <;> intro h <;> linarith
    rw [hset]
    exact OrderedArrivalOrderStatistics.intervalTimeLaw_singleton_zero duration hduration _
  have hind := ((clock_marks_independent rate duration).indepFun hne).comp
    (show Measurable (Prod.fst : Mark → ℝ) by fun_prop)
    (show Measurable (Prod.fst : Mark → ℝ) by fun_prop)
  have hmap := hind.map_prod_eq_prod_map_map
    (by fun_prop) (by fun_prop)
  change (clockMeasure rate duration).map
    (fun sample => ((mark sample first.1 first.2).1, (mark sample second.1 second.2).1)) =
    ((clockMeasure rate duration).map (fun sample => (mark sample first.1 first.2).1)).prod
      ((clockMeasure rate duration).map (fun sample => (mark sample second.1 second.2).1)) at hmap
  rw [clockMeasure_map_time, clockMeasure_map_time] at hmap
  rw [ae_iff]
  simp only [not_not]
  change clockMeasure rate duration
    ((fun sample => ((mark sample first.1 first.2).1,
      (mark sample second.1 second.2).1)) ⁻¹' D) = 0
  rw [← Measure.map_apply (by fun_prop) hD, hmap]
  exact hnull

/-- All reservoir times are distinct after their slab translations, almost surely. -/
theorem markedClock_noTies (rate duration : ℝ≥0) (hduration : 0 < duration) :
    ∀ᵐ sample ∂clockMeasure rate duration, ∀ first second : Cell × ℕ,
      first ≠ second → eventTime duration sample first.1 first.2 ≠
        eventTime duration sample second.1 second.2 := by
  rw [ae_all_iff]
  intro first
  rw [ae_all_iff]
  intro second
  by_cases h : first = second
  · exact Filter.Eventually.of_forall (by simp [h])
  · exact (two_shifted_times_ne rate duration hduration first second h
      ((first.1.2 : ℝ) * duration) ((second.1.2 : ℝ) * duration)).mono
      (fun _ hne _ => hne)

def finiteWindowIndices (sample : Sample) (columns slabs : ℕ) : Finset (Cell × ℕ) :=
  ((Finset.range columns) ×ˢ (Finset.range slabs)).biUnion
    (fun cell => (Finset.range (count sample cell)).image (fun rank => (cell, rank)))

theorem finiteWindowIndices_mem (sample : Sample) (columns slabs : ℕ) (index : Cell × ℕ) :
    index ∈ finiteWindowIndices sample columns slabs ↔
      index.1.1 < columns ∧ index.1.2 < slabs ∧ index.2 < count sample index.1 := by
  rcases index with ⟨⟨column, slab⟩, rank⟩
  simp [finiteWindowIndices]

/-- Every bounded region and bounded time window contains finitely many actual proposals. -/
theorem markedClock_localFinite (rate duration : ℝ≥0) (hduration : 0 < duration) :
    ∀ᵐ sample ∂clockMeasure rate duration, ∀ columns slabs : ℕ,
      Set.Finite {index : Cell × ℕ | index.1.1 < columns ∧ index.2 < count sample index.1 ∧
        eventTime duration sample index.1 index.2 ≤ (slabs : ℝ) * duration} := by
  filter_upwards [reservoir_time_support rate duration hduration] with sample hs
  intro columns slabs
  apply (finiteWindowIndices sample columns slabs).finite_toSet.subset
  intro index hi
  rw [Finset.mem_coe, finiteWindowIndices_mem]
  refine ⟨hi.1, ?_, hi.2.1⟩
  have ht := (hs index.1 index.2).1
  have hd : (0 : ℝ) < duration := hduration
  have he := hi.2.2
  unfold eventTime at he
  by_contra hn
  have hge : (slabs : ℝ) ≤ index.1.2 := by exact_mod_cast (show slabs ≤ index.1.2 by omega)
  nlinarith

theorem poissonMeasure_pgf (r a : ℝ≥0) (_ha : a ≤ 1) :
    (∑' n : ℕ, poissonMeasure r {n} * (a : ℝ≥0∞) ^ n) =
      ENNReal.ofReal (Real.exp (-((r : ℝ) * (1 - (a : ℝ))))) := by
  let c : ℝ := Real.exp (-((r : ℝ) * (1 - (a : ℝ))))
  let f : ℕ → ℝ := fun n =>
    (Real.exp (-(r : ℝ)) * (r : ℝ) ^ n / (n.factorial : ℝ)) * (a : ℝ) ^ n
  have hexp : c * Real.exp (-((r : ℝ) * (a : ℝ))) = Real.exp (-(r : ℝ)) := by
    dsimp only [c]
    rw [← Real.exp_add]
    congr 1
    ring
  have hfun : f = fun n : ℕ => c * (Real.exp (-((r * a : ℝ≥0) : ℝ)) *
      ((r * a : ℝ≥0) : ℝ) ^ n / (n.factorial : ℝ)) := by
    funext n
    dsimp only [f]
    calc
      _ = (c * Real.exp (-((r : ℝ) * (a : ℝ)))) *
          ((r : ℝ) ^ n * (a : ℝ) ^ n) / (n.factorial : ℝ) := by rw [hexp]; ring
      _ = _ := by simp only [NNReal.coe_mul, mul_pow]; ring
  have hf : HasSum f c := by
    rw [hfun]
    simpa only [mul_one] using (ProbabilityTheory.hasSum_one_poissonMeasure (r * a)).mul_left c
  have hnonneg : ∀ n, 0 ≤ f n := by intro n; dsimp only [f]; positivity
  have hatom (n : ℕ) : poissonMeasure r {n} * (a : ℝ≥0∞) ^ n = ENNReal.ofReal (f n) := by
    rw [poissonMeasure_singleton]
    dsimp only [f]
    rw [ENNReal.ofReal_mul (by positivity :
      0 ≤ Real.exp (-(r : ℝ)) * (r : ℝ) ^ n / (n.factorial : ℝ))]
    congr 1
    exact (congrArg (fun value : ℝ≥0∞ => value ^ n) (ENNReal.coe_nnreal_eq a)).trans
      (ENNReal.ofReal_pow a.2 n).symm
  calc
    (∑' n : ℕ, poissonMeasure r {n} * (a : ℝ≥0∞) ^ n) =
        ∑' n : ℕ, ENNReal.ofReal (f n) := tsum_congr hatom
    _ = ENNReal.ofReal (∑' n : ℕ, f n) :=
      (ENNReal.ofReal_tsum_of_nonneg hnonneg hf.summable).symm
    _ = ENNReal.ofReal (Real.exp (-((r : ℝ) * (1 - (a : ℝ))))) := by
      simpa only [c] using congrArg ENNReal.ofReal hf.tsum_eq

theorem finitePi_smul_const {Index Value : Type*} [Fintype Index] [MeasurableSpace Value]
    (coefficient : ℝ≥0) (laws : Index → Measure Value) [∀ i, IsFiniteMeasure (laws i)] :
    Measure.pi (fun i => (coefficient : ℝ≥0∞) • laws i) =
      (coefficient : ℝ≥0∞) ^ Fintype.card Index • Measure.pi laws := by
  letI : ∀ i, IsFiniteMeasure ((coefficient : ℝ≥0∞) • laws i) :=
    fun i => Measure.smul_finite (laws i) ENNReal.coe_ne_top
  apply Measure.pi_eq
  intro sets hsets
  simp [Measure.smul_apply, smul_eq_mul, Measure.pi_pi, Finset.prod_mul_distrib]

/-- Fixed-pattern splitting retains BOTH full marked arrays. The only
assumptions are the two one-coordinate restricted measures. -/
theorem finitePi_split_pattern {Index Value : Type*} [Fintype Index] [MeasurableSpace Value]
    (law leftLaw rightLaw : Measure Value) [IsProbabilityMeasure law]
    [IsProbabilityMeasure leftLaw] [IsProbabilityMeasure rightLaw]
    (selected : Index → Prop) [DecidablePred selected] (region : Set Value)
    (leftWeight rightWeight : ℝ≥0)
    (hleft : law.restrict region = (leftWeight : ℝ≥0∞) • leftLaw)
    (hright : law.restrict regionᶜ = (rightWeight : ℝ≥0∞) • rightLaw) :
    ((Measure.pi (fun _ : Index => law)).restrict
      (Set.univ.pi (fun i => if selected i then region else regionᶜ))).map
        (MeasurableEquiv.piEquivPiSubtypeProd (fun _ : Index => Value) selected) =
      ((leftWeight : ℝ≥0∞) ^ Fintype.card {i // selected i} *
        (rightWeight : ℝ≥0∞) ^ Fintype.card {i // ¬ selected i}) •
      ((Measure.pi (fun _ : {i // selected i} => leftLaw)).prod
        (Measure.pi (fun _ : {i // ¬ selected i} => rightLaw))) := by
  rw [Measure.restrict_pi_pi]
  rw [(measurePreserving_piEquivPiSubtypeProd
    (fun i : Index => law.restrict (if selected i then region else regionᶜ)) selected).map_eq]
  have hl : (fun i : {i // selected i} => law.restrict (if selected i.val then region else regionᶜ)) =
      (fun _ : {i // selected i} => (leftWeight : ℝ≥0∞) • leftLaw) := by
    funext i
    simp [i.property, hleft]
  have hr : (fun i : {i // ¬ selected i} => law.restrict (if selected i.val then region else regionᶜ)) =
      (fun _ : {i // ¬ selected i} => (rightWeight : ℝ≥0∞) • rightLaw) := by
    funext i
    simp [i.property, hright]
  rw [hl, hr, finitePi_smul_const, finitePi_smul_const,
    Measure.prod_smul_left, Measure.prod_smul_right, smul_smul]

section IID

variable {A B : Type*} [MeasurableSpace A] [MeasurableSpace B]

abbrev iidLaw (law : Measure A) : Measure (ℕ → A) := Measure.infinitePi (fun _ : ℕ => law)
def iidPrefix (n : ℕ) (sample : ℕ → A) : Fin n → A := fun i => sample i.val
def iidDrop (n : ℕ) (sample : ℕ → A) : ℕ → A := fun k => sample (k + n)

theorem measurable_iidPrefix (n : ℕ) : Measurable (iidPrefix (A := A) n) :=
  measurable_pi_lambda _ fun i => measurable_pi_apply i.val

theorem measurable_iidDrop (n : ℕ) : Measurable (iidDrop (A := A) n) :=
  measurable_pi_lambda _ fun k => measurable_pi_apply (k + n)

theorem iidPrefix_indep_iidDrop (law : Measure A) [IsProbabilityMeasure law] (n : ℕ) :
    IndepFun (iidPrefix n) (iidDrop n) (iidLaw law) := by
  let spaces : ℕ → MeasurableSpace (ℕ → A) :=
    fun k => (inferInstance : MeasurableSpace A).comap (fun sample => sample k)
  have hcoordinates : iIndep spaces (iidLaw law) :=
    (iIndepFun_infinitePi (P := fun _ : ℕ => law)
      (X := fun _ a => a) (fun _ => measurable_id)).iIndep
  have hgroup := indep_iSup_of_disjoint
    (m := spaces) (fun k => (measurable_pi_apply k).comap_le)
    hcoordinates (S := Set.Iio n) (T := Set.range (fun k : ℕ => k + n)) (by
      apply Set.disjoint_left.mpr
      intro k hk hkr
      obtain ⟨j, rfl⟩ := hkr
      exact (not_lt_of_ge (Nat.le_add_left n j)) hk)
  rw [IndepFun_iff_Indep]
  convert hgroup using 1
  · rw [MeasurableSpace.comap_process_pi]
    change (⨆ i : Fin n, spaces i.val) = ⨆ k ∈ Set.Iio n, spaces k
    apply le_antisymm
    · refine iSup_le fun i => ?_
      exact le_iSup_of_le i.val (le_iSup_of_le i.isLt le_rfl)
    · refine iSup_le fun k => iSup_le fun hk => ?_
      exact le_iSup (fun i : Fin n => spaces i.val) ⟨k, hk⟩
  · rw [MeasurableSpace.comap_process_pi]
    change (⨆ k : ℕ, spaces (k + n)) = ⨆ j ∈ Set.range (fun k : ℕ => k + n), spaces j
    apply le_antisymm
    · refine iSup_le fun k => ?_
      exact le_iSup_of_le (k + n) (le_iSup_of_le ⟨k, rfl⟩ le_rfl)
    · refine iSup_le fun j => iSup_le fun hj => ?_
      obtain ⟨k, rfl⟩ := hj
      exact le_iSup (fun k : ℕ => spaces (k + n)) k

theorem iidLaw_map_prefix (law : Measure A) [IsProbabilityMeasure law] (n : ℕ) :
    (iidLaw law).map (iidPrefix n) = Measure.pi (fun _ : Fin n => law) := by
  change (Measure.infinitePi (fun _ : ℕ => law)).map (fun sample (i : Fin n) => sample i.val) = _
  rw [Measure.map_infinitePi_infinitePi_of_inj
    (P := fun _ : ℕ => law) (f := fun i : Fin n => i.val) Fin.val_injective]
  exact Measure.infinitePi_eq_pi _

theorem iidLaw_map_drop (law : Measure A) [IsProbabilityMeasure law] (n : ℕ) :
    (iidLaw law).map (iidDrop n) = iidLaw law := by
  change (Measure.infinitePi (fun _ : ℕ => law)).map (fun sample k => sample (k + n)) = _
  exact Measure.map_infinitePi_infinitePi_of_inj
    (P := fun _ : ℕ => law) (f := fun k : ℕ => k + n)
    (fun _ _ h => Nat.add_right_cancel h)

theorem iidLaw_map_prefix_drop (law : Measure A) [IsProbabilityMeasure law] (n : ℕ) :
    (iidLaw law).map (fun sample => (iidPrefix n sample, iidDrop n sample)) =
      (Measure.pi (fun _ : Fin n => law)).prod (iidLaw law) := by
  rw [(iidPrefix_indep_iidDrop law n).map_prod_eq_prod_map_map
    (measurable_iidPrefix n).aemeasurable (measurable_iidDrop n).aemeasurable,
    iidLaw_map_prefix, iidLaw_map_drop]

theorem measurable_iidDrop_random {J : (ℕ → A) → ℕ} (hJ : Measurable J) :
    Measurable (fun sample => iidDrop (J sample + 1) sample) := by
  apply measurable_pi_lambda
  intro k
  have hm : Measurable (fun pair : (ℕ → A) × ℕ => pair.1 (k + (pair.2 + 1))) :=
    measurable_from_prod_countable_left fun n => measurable_pi_apply (k + (n + 1))
  exact hm.comp (measurable_id.prodMk hJ)

theorem iid_randomPrefix_freshTail (law : Measure A) [IsProbabilityMeasure law]
    (E : (n : ℕ) → Set (Fin (n + 1) → A))
    (G : (n : ℕ) → (Fin (n + 1) → A) → B)
    (J : (ℕ → A) → ℕ) (F : (ℕ → A) → B)
    (hE : ∀ n, MeasurableSet (E n)) (hG : ∀ n, Measurable (G n))
    (hJ : Measurable J) (hF : Measurable F)
    (hcover : ∀ᵐ sample ∂iidLaw law, ∃ n, iidPrefix (n + 1) sample ∈ E n)
    (hpiece : ∀ n sample, iidPrefix (n + 1) sample ∈ E n →
      J sample = n ∧ F sample = G n (iidPrefix (n + 1) sample)) :
    (iidLaw law).map (fun sample => (F sample, iidDrop (J sample + 1) sample)) =
      ((iidLaw law).map F).prod (iidLaw law) := by
  let P : Measure (ℕ → A) := iidLaw law
  have htail : Measurable (fun sample => iidDrop (J sample + 1) sample) := measurable_iidDrop_random hJ
  refine (Measure.prod_eq (μ := P.map F) (ν := P)
    (μν := P.map (fun sample => (F sample, iidDrop (J sample + 1) sample))) ?_).symm
  intro s t hs ht
  let D (n : ℕ) : Set (Fin (n + 1) → A) := E n ∩ G n ⁻¹' s
  let C (u : Set (ℕ → A)) (n : ℕ) : Set (ℕ → A) :=
    {sample | iidPrefix (n + 1) sample ∈ D n ∧ iidDrop (n + 1) sample ∈ u}
  have hD (n : ℕ) : MeasurableSet (D n) := (hE n).inter ((hG n) hs)
  have hC (u : Set (ℕ → A)) (hu : MeasurableSet u) (n : ℕ) : MeasurableSet (C u n) :=
    ((hD n).preimage (measurable_iidPrefix (n + 1))).inter (hu.preimage (measurable_iidDrop (n + 1)))
  have hdisj (u : Set (ℕ → A)) : Pairwise (fun n m => Disjoint (C u n) (C u m)) := by
    intro n m hnm
    apply Set.disjoint_left.mpr
    intro sample hn hm
    exact hnm ((hpiece n sample hn.1.1).1.symm.trans (hpiece m sample hm.1.1).1)
  have hmass (u : Set (ℕ → A)) (hu : MeasurableSet u) (n : ℕ) :
      P (C u n) = (Measure.pi (fun _ : Fin (n + 1) => law)) (D n) * P u := by
    change P ((fun sample => (iidPrefix (n + 1) sample, iidDrop (n + 1) sample)) ⁻¹'
      (D n ×ˢ u)) = _
    rw [← Measure.map_apply
      ((measurable_iidPrefix (n + 1)).prodMk (measurable_iidDrop (n + 1))) ((hD n).prod hu)]
    change ((iidLaw law).map _ ) (D n ×ˢ u) = _
    rw [iidLaw_map_prefix_drop, Measure.prod_prod]
  have hdecomp (u : Set (ℕ → A)) :
      {sample | F sample ∈ s ∧ iidDrop (J sample + 1) sample ∈ u} =ᵐ[P] ⋃ n, C u n := by
    rw [Filter.eventuallyEq_set]
    filter_upwards [hcover] with sample hsample
    simp only [Set.mem_setOf_eq, Set.mem_iUnion]
    constructor
    · rintro ⟨hFs, htailu⟩
      obtain ⟨n, hn⟩ := hsample
      obtain ⟨hJn, hFn⟩ := hpiece n sample hn
      refine ⟨n, ⟨hn, ?_⟩, ?_⟩
      · change G n (iidPrefix (n + 1) sample) ∈ s
        rw [← hFn]
        exact hFs
      · simpa only [hJn] using htailu
    · rintro ⟨n, hn⟩
      rcases hn with ⟨⟨hEn, hGs⟩, htailu⟩
      obtain ⟨hJn, hFn⟩ := hpiece n sample hEn
      constructor
      · rw [hFn]
        exact hGs
      · simpa only [hJn] using htailu
  have hsum (u : Set (ℕ → A)) (hu : MeasurableSet u) :
      P {sample | F sample ∈ s ∧ iidDrop (J sample + 1) sample ∈ u} =
        (∑' n, (Measure.pi (fun _ : Fin (n + 1) => law)) (D n)) * P u := by
    rw [measure_congr (hdecomp u), measure_iUnion (hdisj u) (hC u hu)]
    simp_rw [hmass u hu]
    exact ENNReal.tsum_mul_right
  have hFs : P (F ⁻¹' s) = ∑' n, (Measure.pi (fun _ : Fin (n + 1) => law)) (D n) := by
    change P {sample | F sample ∈ s} = _
    simpa only [Set.mem_univ, and_true, measure_univ, mul_one] using hsum Set.univ MeasurableSet.univ
  rw [Measure.map_apply (hF.prodMk htail) (hs.prod ht), Measure.map_apply hF hs]
  change P {sample | F sample ∈ s ∧ iidDrop (J sample + 1) sample ∈ t} = P (F ⁻¹' s) * P t
  rw [hsum t ht, hFs]

end IID

theorem labelSum_by_card {X : Type*} [MeasurableSpace X]
    (n : ℕ) (p q : ℝ≥0∞) (family : ℕ → Measure X) :
    Measure.sum (fun labels : Finset (Fin n) =>
      (p ^ labels.card * q ^ (n - labels.card)) • family labels.card) =
    Measure.sum (fun k : Fin (n + 1) =>
      ((n.choose k : ℝ≥0∞) * p ^ (k : ℕ) * q ^ (n - (k : ℕ))) • family k) := by
  classical
  rw [Measure.sum_fintype, Measure.sum_fintype]
  have huniv : (Finset.univ : Finset (Finset (Fin n))) = (Finset.univ : Finset (Fin n)).powerset := by
    ext labels
    simp
  rw [huniv]
  let grouped : ℕ → Measure X := fun k => (p ^ k * q ^ (n - k)) • family k
  change (∑ labels ∈ (Finset.univ : Finset (Fin n)).powerset, grouped labels.card) = _
  rw [Finset.sum_powerset_apply_card]
  dsimp only [grouped]
  simp only [Finset.card_univ, Fintype.card_fin]
  rw [Finset.sum_fin_eq_sum_range]
  apply Finset.sum_congr rfl
  intro k hk
  have hlt : k < n + 1 := Finset.mem_range.mp hk
  rw [dif_pos hlt]
  simp only [Fin.val_mk]
  rw [← Nat.cast_smul_eq_nsmul ℝ≥0∞, smul_smul]
  congr 1
  ring

theorem poisson_weight_atom (rate p q : ℝ≥0) (hrate : 0 < rate) (hpq : p + q = 1) (k l : ℕ) :
    poissonMeasure rate {k + l} * ((k + l).choose k : ℝ≥0∞) * (p : ℝ≥0∞) ^ k * (q : ℝ≥0∞) ^ l =
      poissonMeasure (rate * p) {k} * poissonMeasure (rate * q) {l} := by
  have hsum : rate * p + rate * q = rate := by rw [← mul_add, hpq, mul_one]
  have hr : (rate : ℝ) ≠ 0 := by exact_mod_cast hrate.ne'
  have hleft : poissonMeasure rate {k + l} * ((k + l).choose k : ℝ≥0∞) *
      (p : ℝ≥0∞) ^ k * (q : ℝ≥0∞) ^ l ≠ ∞ := by finiteness
  have hright : poissonMeasure (rate * p) {k} * poissonMeasure (rate * q) {l} ≠ ∞ := by finiteness
  apply (ENNReal.toReal_eq_toReal_iff' hleft hright).mp
  simp only [ENNReal.toReal_mul, ENNReal.toReal_pow, ENNReal.toReal_natCast, ENNReal.coe_toReal]
  have h := TimedFiniteWordLawProjectivity.poisson_binomial_atom_factorization
    (rate * p) (rate * q) k l (by rw [hsum]; exact hrate)
  rw [hsum] at h
  have hsumReal : ((rate * p : ℝ≥0) : ℝ) + ((rate * q : ℝ≥0) : ℝ) = (rate : ℝ) := by
    exact_mod_cast hsum
  rw [hsumReal] at h
  have hratio (x : ℝ≥0) : ((rate * x : ℝ≥0) : ℝ) / (rate : ℝ) = x := by
    rw [NNReal.coe_mul]
    field_simp
  simpa only [Measure.real, hratio] using h

theorem poisson_split_mixture {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (rate p q : ℝ≥0) (hrate : 0 < rate) (hpq : p + q = 1)
    (leftLaws : ℕ → Measure X) (rightLaws : ℕ → Measure Y) [∀ n, SFinite (rightLaws n)] :
    Measure.sum (fun n : ℕ => Measure.sum (fun k : Fin (n + 1) =>
      (poissonMeasure rate {n} * (n.choose k : ℝ≥0∞) * (p : ℝ≥0∞) ^ (k : ℕ) *
        (q : ℝ≥0∞) ^ (n - (k : ℕ))) • ((leftLaws k).prod (rightLaws (n - (k : ℕ)))))) =
      (Measure.sum (fun k : ℕ => poissonMeasure (rate * p) {k} • leftLaws k)).prod
        (Measure.sum (fun l : ℕ => poissonMeasure (rate * q) {l} • rightLaws l)) := by
  let family : (Σ n : ℕ, Fin (n + 1)) → Measure (X × Y) := fun index =>
    (poissonMeasure rate {index.1} * (index.1.choose index.2 : ℝ≥0∞) *
      (p : ℝ≥0∞) ^ (index.2 : ℕ) * (q : ℝ≥0∞) ^ (index.1 - (index.2 : ℕ))) •
      ((leftLaws index.2).prod (rightLaws (index.1 - (index.2 : ℕ))))
  change Measure.sum (fun n => Measure.sum (fun k => family ⟨n, k⟩)) = _
  rw [← TimedFiniteWordLawFinalProjectivity.measure_sum_sigma family]
  rw [TimedFiniteWordLawFinalProjectivity.measure_sum_equiv
    TimedFiniteWordLawFinalProjectivity.totalSurvivorEquiv]
  rw [Measure.prod_sum]
  congr 1
  funext counts
  rcases counts with ⟨k, l⟩
  change (poissonMeasure rate {k + l} * ((k + l).choose k : ℝ≥0∞) *
    (p : ℝ≥0∞) ^ k * (q : ℝ≥0∞) ^ (k + l - k)) •
      ((leftLaws k).prod (rightLaws (k + l - k))) =
    (poissonMeasure (rate * p) {k} • leftLaws k).prod (poissonMeasure (rate * q) {l} • rightLaws l)
  rw [Nat.add_sub_cancel_left]
  rw [Measure.prod_smul_left, Measure.prod_smul_right, smul_smul]
  congr 1
  exact poisson_weight_atom rate p q hrate hpq k l

section Words

variable {M : Type*} [MeasurableSpace M]
open Classical

abbrev WordSigma (M : Type*) := Σ n : ℕ, Fin n → M

theorem measurable_wordMk (k : ℕ) :
    Measurable (Sigma.mk (β := fun n : ℕ => Fin n → M) k) := by
  intro s hs
  exact (MeasurableSpace.measurableSet_iInf.mp hs) k

def wordLaw (law : Measure M) (n : ℕ) : Measure (WordSigma M) :=
  (Measure.pi (fun _ : Fin n => law)).map (Sigma.mk n)

instance wordLaw_probability (law : Measure M) [IsProbabilityMeasure law] (n : ℕ) :
    IsProbabilityMeasure (wordLaw law n) := Measure.isProbabilityMeasure_map (measurable_wordMk n).aemeasurable

def wordFromEnum {I : Type*} {k : ℕ} (enumeration : Fin k ≃ I) (values : I → M) : WordSigma M :=
  ⟨k, fun i => values (enumeration i)⟩

theorem measurable_wordFromEnum {I : Type*} {k : ℕ} (enumeration : Fin k ≃ I) :
    Measurable (wordFromEnum (M := M) enumeration) :=
  (measurable_wordMk k).comp (measurable_pi_lambda _ (fun i => measurable_pi_apply (enumeration i)))

theorem pi_map_wordFromEnum {I : Type*} [Fintype I] {k : ℕ}
    (law : Measure M) [SigmaFinite law] (enumeration : Fin k ≃ I) :
    (Measure.pi (fun _ : I => law)).map (wordFromEnum enumeration) = wordLaw law k := by
  have he : (MeasurableEquiv.piCongrLeft (fun _ : Fin k => M) enumeration.symm :
      (I → M) → (Fin k → M)) = (fun values i => values (enumeration i)) := by
    funext values i
    simpa only [Equiv.symm_apply_apply] using
      (MeasurableEquiv.piCongrLeft_apply_apply (β := fun _ : Fin k => M)
        enumeration.symm values (enumeration i))
  have hr : (Measure.pi (fun _ : I => law)).map (fun values i => values (enumeration i)) =
      Measure.pi (fun _ : Fin k => law) := by
    rw [← he]
    exact (measurePreserving_piCongrLeft (fun _ : Fin k => law) enumeration.symm).map_eq
  change (Measure.pi (fun _ : I => law)).map
      ((Sigma.mk k) ∘ (fun values i => values (enumeration i))) = wordLaw law k
  rw [← Measure.map_map (measurable_wordMk k)
    (measurable_pi_lambda _ (fun i => measurable_pi_apply (enumeration i))), hr]
  rfl

def leftLabelEnum {n : ℕ} (labels : Finset (Fin n)) :
    Fin labels.card ≃ {i : Fin n // i ∈ labels} := (labels.orderIsoOfFin rfl).toEquiv

def rightLabelEnum {n : ℕ} (labels : Finset (Fin n)) :
    Fin (n - labels.card) ≃ {i : Fin n // ¬ i ∈ labels} :=
  ((labelsᶜ).orderIsoOfFin (by simp [Finset.card_compl])).toEquiv.trans
    (Equiv.subtypeEquivRight (fun i => by simp))

def splitPatternWords {n : ℕ} (labels : Finset (Fin n)) :
    (Fin n → M) → WordSigma M × WordSigma M :=
  (Prod.map (wordFromEnum (leftLabelEnum labels)) (wordFromEnum (rightLabelEnum labels))) ∘
    (MeasurableEquiv.piEquivPiSubtypeProd (fun _ : Fin n => M) (fun i => i ∈ labels))

theorem measurable_splitPatternWords {n : ℕ} (labels : Finset (Fin n)) :
    Measurable (splitPatternWords (M := M) labels) :=
  ((measurable_wordFromEnum (leftLabelEnum labels)).prodMap
    (measurable_wordFromEnum (rightLabelEnum labels))).comp
      (MeasurableEquiv.piEquivPiSubtypeProd (fun _ : Fin n => M) (fun i => i ∈ labels)).measurable

theorem finitePi_split_pattern_words {n : ℕ} (labels : Finset (Fin n))
    (law leftLaw rightLaw : Measure M) [IsProbabilityMeasure law]
    [IsProbabilityMeasure leftLaw] [IsProbabilityMeasure rightLaw]
    (region : Set M) (p q : ℝ≥0)
    (hl : law.restrict region = (p : ℝ≥0∞) • leftLaw)
    (hr : law.restrict regionᶜ = (q : ℝ≥0∞) • rightLaw) :
    ((Measure.pi (fun _ : Fin n => law)).restrict
      (Set.univ.pi (fun i => if i ∈ labels then region else regionᶜ))).map (splitPatternWords labels) =
      ((p : ℝ≥0∞) ^ labels.card * (q : ℝ≥0∞) ^ (n - labels.card)) •
        ((wordLaw leftLaw labels.card).prod (wordLaw rightLaw (n - labels.card))) := by
  letI : Fintype {i : Fin n // i ∈ labels} := Subtype.fintype (fun i => i ∈ labels)
  letI : Fintype {i : Fin n // ¬ i ∈ labels} := Subtype.fintype (fun i => ¬ i ∈ labels)
  unfold splitPatternWords
  rw [← Measure.map_map
    ((measurable_wordFromEnum (leftLabelEnum labels)).prodMap (measurable_wordFromEnum (rightLabelEnum labels)))
    (MeasurableEquiv.piEquivPiSubtypeProd (fun _ : Fin n => M) (fun i => i ∈ labels)).measurable]
  rw [finitePi_split_pattern law leftLaw rightLaw (fun i : Fin n => i ∈ labels) region p q hl hr,
    Measure.map_smul]
  rw [← Measure.map_prod_map _ _ (measurable_wordFromEnum (leftLabelEnum labels))
    (measurable_wordFromEnum (rightLabelEnum labels)), pi_map_wordFromEnum, pi_map_wordFromEnum]
  simp only [Fintype.card_subtype_compl, Fintype.card_coe, Fintype.card_fin]

def wordPattern (region : Set M) {n : ℕ} (labels : Finset (Fin n)) : Set (Fin n → M) :=
  Set.univ.pi (fun i => if i ∈ labels then region else regionᶜ)

theorem mem_wordPattern (region : Set M) {n : ℕ} (labels : Finset (Fin n)) (values : Fin n → M) :
    values ∈ wordPattern region labels ↔ Finset.univ.filter (fun i => values i ∈ region) = labels := by
  unfold wordPattern
  simp only [Set.mem_univ_pi, Finset.ext_iff, Finset.mem_filter, Finset.mem_univ, true_and]
  constructor
  · intro h i
    have hi := h i
    by_cases hs : i ∈ labels <;> simp_all
  · intro h i
    have hi := h i
    by_cases hs : i ∈ labels <;> simp_all

theorem measurableSet_wordPattern (region : Set M) (hregion : MeasurableSet region)
    {n : ℕ} (labels : Finset (Fin n)) : MeasurableSet (wordPattern region labels) := by
  apply MeasurableSet.univ_pi
  intro i
  split_ifs <;> first | exact hregion | exact hregion.compl

def splitWord (region : Set M) (word : WordSigma M) : WordSigma M × WordSigma M :=
  splitPatternWords (Finset.univ.filter (fun i => word.2 i ∈ region)) word.2

theorem splitWord_of_pattern (region : Set M) {n : ℕ} (labels : Finset (Fin n))
    (values : Fin n → M) (h : values ∈ wordPattern region labels) :
    splitWord region ⟨n, values⟩ = splitPatternWords labels values := by
  change splitPatternWords (Finset.univ.filter (fun i => values i ∈ region)) values = _
  rw [(mem_wordPattern region labels values).mp h]

theorem measurable_splitWord (region : Set M) (hregion : MeasurableSet region) :
    Measurable (splitWord region) := by
  intro target htarget
  apply MeasurableSpace.measurableSet_iInf.mpr
  intro n
  change MeasurableSet ((fun values : Fin n → M => splitWord region ⟨n, values⟩) ⁻¹' target)
  have heq : ((fun values : Fin n → M => splitWord region ⟨n, values⟩) ⁻¹' target) =
      ⋃ labels : Finset (Fin n), wordPattern region labels ∩ splitPatternWords labels ⁻¹' target := by
    ext values
    simp only [Set.mem_preimage, Set.mem_iUnion, Set.mem_inter_iff]
    constructor
    · intro h
      let labels := Finset.univ.filter (fun i => values i ∈ region)
      have hp : values ∈ wordPattern region labels := (mem_wordPattern region labels values).mpr rfl
      exact ⟨labels, hp, by rw [← splitWord_of_pattern region labels values hp]; exact h⟩
    · rintro ⟨labels, hp, h⟩
      rw [splitWord_of_pattern region labels values hp]
      exact h
  rw [heq]
  exact MeasurableSet.iUnion fun labels =>
    (measurableSet_wordPattern region hregion labels).inter ((measurable_splitPatternWords labels) htarget)

def poissonWordLaw (rate : ℝ≥0) (law : Measure M) : Measure (WordSigma M) :=
  Measure.sum (fun n : ℕ => poissonMeasure rate {n} • wordLaw law n)

def takeWord (pair : ℕ × (ℕ → M)) : WordSigma M := ⟨pair.1, iidPrefix pair.1 pair.2⟩

theorem measurable_takeWord : Measurable (takeWord (M := M)) :=
  measurable_from_prod_countable_right (fun n => (measurable_wordMk n).comp (measurable_iidPrefix n))

theorem countReservoir_map_word (rate : ℝ≥0) (law : Measure M) [IsProbabilityMeasure law] :
    ((poissonMeasure rate).prod (iidLaw law)).map takeWord = poissonWordLaw rate law := by
  rw [← Measure.sum_smul_dirac (poissonMeasure rate), Measure.prod_sum_left,
    Measure.map_sum measurable_takeWord.aemeasurable]
  unfold poissonWordLaw
  congr 1
  funext n
  rw [Measure.prod_smul_left, Measure.map_smul, Measure.dirac_prod,
    Measure.map_map measurable_takeWord measurable_prodMk_left]
  change poissonMeasure rate {n} • (iidLaw law).map ((Sigma.mk n) ∘ iidPrefix n) =
    poissonMeasure rate {n} • wordLaw law n
  rw [← Measure.map_map (measurable_wordMk n) (measurable_iidPrefix n), iidLaw_map_prefix]
  rfl

theorem fixedWord_split_law (n : ℕ) (law leftLaw rightLaw : Measure M)
    [IsProbabilityMeasure law] [IsProbabilityMeasure leftLaw] [IsProbabilityMeasure rightLaw]
    (region : Set M) (hregion : MeasurableSet region) (p q : ℝ≥0)
    (hl : law.restrict region = (p : ℝ≥0∞) • leftLaw)
    (hr : law.restrict regionᶜ = (q : ℝ≥0∞) • rightLaw) :
    (wordLaw law n).map (splitWord region) =
      Measure.sum (fun labels : Finset (Fin n) =>
        ((p : ℝ≥0∞) ^ labels.card * (q : ℝ≥0∞) ^ (n - labels.card)) •
          ((wordLaw leftLaw labels.card).prod (wordLaw rightLaw (n - labels.card)))) := by
  have hdisj : Pairwise (fun labels other : Finset (Fin n) =>
      Disjoint (wordPattern region labels) (wordPattern region other)) := by
    intro labels other hne
    apply Set.disjoint_left.mpr
    intro values hlab hoth
    exact hne (((mem_wordPattern region labels values).mp hlab).symm.trans
      ((mem_wordPattern region other values).mp hoth))
  have hcover : (⋃ labels : Finset (Fin n), wordPattern region labels) = Set.univ := by
    apply Set.eq_univ_iff_forall.mpr
    intro values
    apply Set.mem_iUnion.mpr
    exact ⟨Finset.univ.filter (fun i => values i ∈ region), (mem_wordPattern _ _ _).mpr rfl⟩
  have hpartition : Measure.pi (fun _ : Fin n => law) =
      Measure.sum (fun labels : Finset (Fin n) =>
        (Measure.pi (fun _ : Fin n => law)).restrict (wordPattern region labels)) := by
    rw [← Measure.restrict_iUnion hdisj (measurableSet_wordPattern region hregion), hcover,
      Measure.restrict_univ]
  unfold wordLaw
  rw [Measure.map_map (measurable_splitWord region hregion) (measurable_wordMk n)]
  change (Measure.pi (fun _ : Fin n => law)).map
    (fun values => splitWord region ⟨n, values⟩) = _
  have hmeas : Measurable (fun values : Fin n → M => splitWord region ⟨n, values⟩) :=
    (measurable_splitWord region hregion).comp (measurable_wordMk n)
  rw [hpartition, Measure.map_sum hmeas.aemeasurable]
  congr 1
  funext labels
  have heq : (fun values : Fin n → M => splitWord region ⟨n, values⟩) =ᵐ[
      (Measure.pi (fun _ : Fin n => law)).restrict (wordPattern region labels)] splitPatternWords labels := by
    filter_upwards [ae_restrict_mem (measurableSet_wordPattern region hregion labels)] with values hv
    exact splitWord_of_pattern region labels values hv
  rw [Measure.map_congr heq]
  exact finitePi_split_pattern_words labels law leftLaw rightLaw region p q hl hr

/-- Full binary splitting of Poisson marked words. Both resulting complete
words are independent, not merely their counts or an unmarked marginal. -/
theorem poissonWordLaw_split (rate p q : ℝ≥0) (hrate : 0 < rate) (hpq : p + q = 1)
    (law leftLaw rightLaw : Measure M) [IsProbabilityMeasure law]
    [IsProbabilityMeasure leftLaw] [IsProbabilityMeasure rightLaw]
    (region : Set M) (hregion : MeasurableSet region)
    (hl : law.restrict region = (p : ℝ≥0∞) • leftLaw)
    (hr : law.restrict regionᶜ = (q : ℝ≥0∞) • rightLaw) :
    (poissonWordLaw rate law).map (splitWord region) =
      (poissonWordLaw (rate * p) leftLaw).prod (poissonWordLaw (rate * q) rightLaw) := by
  unfold poissonWordLaw
  rw [Measure.map_sum (measurable_splitWord region hregion).aemeasurable]
  simp_rw [Measure.map_smul, fixedWord_split_law _ law leftLaw rightLaw region hregion p q hl hr]
  have hlabels (n : ℕ) := labelSum_by_card n (p : ℝ≥0∞) (q : ℝ≥0∞)
    (fun k => (wordLaw leftLaw k).prod (wordLaw rightLaw (n - k)))
  simp_rw [hlabels, ← TimedFiniteWordLawFullProjectivity.measure_sum_smul, smul_smul]
  simpa only [mul_assoc] using poisson_split_mixture rate p q hrate hpq
    (wordLaw leftLaw) (wordLaw rightLaw)

end Words

namespace FirstAccepted

open InfiniteClockedMarkovProcess InfiniteClockedFiniteShadow
open Classical

variable {M S : Type*} [MeasurableSpace M] [MeasurableSpace S]

abbrev Stream (M : Type*) := ℕ → ℝ × M

def searchPred (accepted : Set M) (sample : Stream M) (n : ℕ) : Prop :=
  (sample n).2 ∈ accepted ∨ (n = 0 ∧ ¬ ∃ k, (sample k).2 ∈ accepted)

theorem searchExists (accepted : Set M) (sample : Stream M) : ∃ n, searchPred accepted sample n := by
  by_cases h : ∃ n, (sample n).2 ∈ accepted
  · obtain ⟨n, hn⟩ := h
    exact ⟨n, Or.inl hn⟩
  · exact ⟨0, Or.inr ⟨rfl, h⟩⟩

def index (accepted : Set M) (sample : Stream M) : ℕ := Nat.find (searchExists accepted sample)

theorem measurable_searchPred (accepted : Set M) (ha : MeasurableSet accepted) (n : ℕ) :
    MeasurableSet {sample : Stream M | searchPred accepted sample n} := by
  have hex : MeasurableSet {sample : Stream M | ∃ k, (sample k).2 ∈ accepted} := by
    simp only [Set.setOf_exists]
    exact MeasurableSet.iUnion fun k => ha.preimage (measurable_pi_apply k).snd
  exact (ha.preimage (measurable_pi_apply n).snd).union
    ((MeasurableSet.const _).inter hex.compl)

theorem measurable_index (accepted : Set M) (ha : MeasurableSet accepted) : Measurable (index accepted) :=
  measurable_find (searchExists accepted) (measurable_searchPred accepted ha)

theorem index_spec (accepted : Set M) (sample : Stream M) (hsome : ∃ n, (sample n).2 ∈ accepted) :
    (sample (index accepted sample)).2 ∈ accepted ∧
      ∀ k, k < index accepted sample → (sample k).2 ∉ accepted := by
  have hj := Nat.find_spec (searchExists accepted sample)
  refine ⟨?_, ?_⟩
  · rcases hj with hj | hj
    · exact hj
    · exact False.elim (hj.2 hsome)
  · intro k hk ha
    exact Nat.find_min (searchExists accepted sample) hk (Or.inl ha)

def block (accepted : Set M) (n : ℕ) : Set (Fin (n + 1) → ℝ × M) :=
  {x | (∀ i : Fin n, (x i.castSucc).2 ∉ accepted) ∧ (x (Fin.last n)).2 ∈ accepted}

def output (accepted : Set M) (destination : M → S) (sample : Stream M) : S × ℝ :=
  (destination (sample (index accepted sample)).2,
    arrivalTime (fun k => (sample k).1) (index accepted sample + 1))

def blockOutput (destination : M → S) (n : ℕ) (x : Fin (n + 1) → ℝ × M) : S × ℝ :=
  (destination (x (Fin.last n)).2, ∑ i, max (x i).1 0)

theorem measurable_block (accepted : Set M) (ha : MeasurableSet accepted) (n : ℕ) :
    MeasurableSet (block accepted n) := by
  simp only [block, Set.setOf_and, Set.setOf_forall]
  exact (MeasurableSet.iInter fun i : Fin n =>
    ha.compl.preimage (measurable_pi_apply i.castSucc).snd).inter
    (ha.preimage (measurable_pi_apply (Fin.last n)).snd)

theorem measurable_blockOutput (destination : M → S) (hd : Measurable destination) (n : ℕ) :
    Measurable (blockOutput destination n) := by
  exact (hd.comp (measurable_pi_apply (Fin.last n)).snd).prodMk
    (Finset.measurable_fun_sum Finset.univ fun i _ =>
      (measurable_pi_apply i).fst.max measurable_const)

theorem measurable_output (accepted : Set M) (ha : MeasurableSet accepted)
    (destination : M → S) (hd : Measurable destination) : Measurable (output accepted destination) := by
  have hw : Measurable (fun sample : Stream M => fun k => (sample k).1) :=
    measurable_pi_lambda _ fun k => (measurable_pi_apply k).fst
  exact Measurable.find
    (fun n => (hd.comp (measurable_pi_apply n).snd).prodMk
      ((measurable_arrivalTime (n + 1)).comp hw))
    (measurable_searchPred accepted ha) (searchExists accepted)

theorem ever_ae (μ : Measure ℝ) (ν : Measure M)
    [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (accepted : Set M) (ha : MeasurableSet accepted) (hpos : 0 < ν accepted) :
    ∀ᵐ sample ∂iidLaw (μ.prod ν), ∃ n, (sample n).2 ∈ accepted := by
  have hq : ν acceptedᶜ < 1 := by
    simpa using prob_compl_lt_one_sub_of_lt_prob hpos ha
  have hbound (n : ℕ) :
      (iidLaw (μ.prod ν)) {sample : Stream M | ¬ ∃ k, (sample k).2 ∈ accepted} ≤
        (ν acceptedᶜ) ^ n := by
    let box : Set (Fin n → ℝ × M) := Set.univ.pi (fun _ => Set.univ ×ˢ acceptedᶜ)
    have hbox : MeasurableSet box :=
      MeasurableSet.univ_pi fun _ => MeasurableSet.univ.prod ha.compl
    have hmass : (iidLaw (μ.prod ν)) (iidPrefix n ⁻¹' box) = (ν acceptedᶜ) ^ n := by
      rw [← Measure.map_apply (measurable_iidPrefix n) hbox, iidLaw_map_prefix]
      simp [box, Measure.pi_pi, Measure.prod_prod]
    rw [← hmass]
    apply measure_mono
    intro sample hn
    change ∀ i : Fin n, i ∈ Set.univ → sample i.val ∈ Set.univ ×ˢ acceptedᶜ
    intro i _
    exact ⟨Set.mem_univ _, fun hi => hn ⟨i.val, hi⟩⟩
  rw [ae_iff]
  apply le_antisymm _ bot_le
  exact le_of_tendsto_of_tendsto' tendsto_const_nhds
    (ENNReal.tendsto_pow_atTop_nhds_zero_of_lt_one hq) hbound

theorem block_cover (μ : Measure ℝ) (ν : Measure M) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (accepted : Set M) (ha : MeasurableSet accepted) (hpos : 0 < ν accepted) :
    ∀ᵐ sample ∂iidLaw (μ.prod ν), ∃ n, iidPrefix (n + 1) sample ∈ block accepted n := by
  filter_upwards [ever_ae μ ν accepted ha hpos] with sample hs
  refine ⟨index accepted sample, ?_⟩
  have hj := index_spec accepted sample hs
  constructor
  · intro i
    exact hj.2 i.val i.isLt
  · exact hj.1

theorem block_piece (accepted : Set M) (destination : M → S)
    (n : ℕ) (sample : Stream M) (h : iidPrefix (n + 1) sample ∈ block accepted n) :
    index accepted sample = n ∧
      output accepted destination sample = blockOutput destination n (iidPrefix (n + 1) sample) := by
  have hlast : (sample n).2 ∈ accepted := h.2
  have hbefore : ∀ k, k < n → (sample k).2 ∉ accepted := fun k hk => h.1 ⟨k, hk⟩
  have hjle : index accepted sample ≤ n := Nat.find_min' (searchExists accepted sample) (Or.inl hlast)
  have hj := index_spec accepted sample ⟨n, hlast⟩
  have he : index accepted sample = n := by
    apply Nat.le_antisymm hjle
    by_contra hn
    exact hbefore _ (by omega) hj.1
  refine ⟨he, ?_⟩
  apply Prod.ext
  · simp [output, blockOutput, he, iidPrefix]
  · change arrivalTime (fun k => (sample k).1) (index accepted sample + 1) =
      ∑ i : Fin (n + 1), max (sample i.val).1 0
    rw [he]
    exact Finset.sum_range (fun k => max (sample k).1 0)

theorem output_freshTail (μ : Measure ℝ) (ν : Measure M)
    [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (accepted : Set M) (ha : MeasurableSet accepted) (hpos : 0 < ν accepted)
    (destination : M → S) (hd : Measurable destination) :
    (iidLaw (μ.prod ν)).map (fun sample =>
      (output accepted destination sample, iidDrop (index accepted sample + 1) sample)) =
      ((iidLaw (μ.prod ν)).map (output accepted destination)).prod (iidLaw (μ.prod ν)) :=
  iid_randomPrefix_freshTail (μ.prod ν) (block accepted) (blockOutput destination)
    (index accepted) (output accepted destination) (measurable_block accepted ha)
    (measurable_blockOutput destination hd) (measurable_index accepted ha)
    (measurable_output accepted ha destination hd) (block_cover μ ν accepted ha hpos)
    (block_piece accepted destination)

def firstMarkBox (n : ℕ) (reject accept : Set M) : Set (Fin (n + 1) → M) :=
  Set.univ.pi (fun i => if i.val < n then reject else accept)

theorem firstMarkBox_mass (ν : Measure M) [IsProbabilityMeasure ν]
    (n : ℕ) (reject accept : Set M) :
    (Measure.pi (fun _ : Fin (n + 1) => ν)) (firstMarkBox n reject accept) =
      (ν reject) ^ n * ν accept := by
  rw [firstMarkBox, Measure.pi_pi, Fin.prod_univ_castSucc]
  simp

theorem finite_wait_mark_block_mass
    (μ : Measure ℝ) (ν : Measure M) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (n : ℕ) (Q : Set (Fin (n + 1) → ℝ)) (reject accept : Set M)
    (hQ : MeasurableSet Q) (hr : MeasurableSet reject) (ha : MeasurableSet accept) :
    (Measure.pi (fun _ : Fin (n + 1) => μ.prod ν))
      {x | (fun i => (x i).1) ∈ Q ∧ (fun i => (x i).2) ∈ firstMarkBox n reject accept} =
      (Measure.pi (fun _ : Fin (n + 1) => μ)) Q * ((ν reject) ^ n * ν accept) := by
  have hbox : MeasurableSet (firstMarkBox n reject accept) := by
    apply MeasurableSet.univ_pi
    intro i
    split_ifs <;> assumption
  let e := MeasurableEquiv.arrowProdEquivProdArrow ℝ M (Fin (n + 1))
  change (Measure.pi (fun _ : Fin (n + 1) => μ.prod ν))
    (e ⁻¹' (Q ×ˢ firstMarkBox n reject accept)) = _
  rw [← Measure.map_apply e.measurable (hQ.prod hbox),
      (measurePreserving_arrowProdEquivProdArrow ℝ M (Fin (n + 1))
        (fun _ => μ) (fun _ => ν)).map_eq, Measure.prod_prod, firstMarkBox_mass]

def waits (sample : Stream M) : ℕ → ℝ := fun k => (sample k).1

theorem measurable_waits : Measurable (waits (M := M)) :=
  measurable_pi_lambda _ fun k => (measurable_pi_apply k).fst

theorem waits_law (Λ : ℝ≥0) (hΛ : 0 < Λ) (ν : Measure M) [IsProbabilityMeasure ν] :
    (iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map waits =
      waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ) := by
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr hΛ)
  unfold iidLaw waits
  rw [Measure.infinitePi_map_pi (fun _ : ℕ => (expMeasure (Λ : ℝ)).prod ν) (fun _ => measurable_fst)]
  simp only [Measure.map_fst_prod, measure_univ, one_smul]
  rfl

theorem nonexplosive_ae (Λ : ℝ≥0) (hΛ : 0 < Λ) (ν : Measure M) [IsProbabilityMeasure ν] :
    ∀ᵐ sample ∂iidLaw ((expMeasure (Λ : ℝ)).prod ν), Nonexplosive (waits sample) := by
  have h := waitSequence_nonexplosive_ae (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)
  rw [← waits_law Λ hΛ ν] at h
  exact ae_of_ae_map measurable_waits.aemeasurable h

def countBox (n : ℕ) (t : ℝ) : Set (Fin (n + 1) → ℝ) :=
  {x | (∑ i : Fin n, max (x i.castSucc) 0) ≤ t ∧ t < ∑ i, max (x i) 0}

theorem measurable_countBox (n : ℕ) (t : ℝ) : MeasurableSet (countBox n t) := by
  have hbefore : Measurable (fun x : Fin (n + 1) → ℝ => ∑ i : Fin n, max (x i.castSucc) 0) := by
    fun_prop
  have hafter : Measurable (fun x : Fin (n + 1) → ℝ => ∑ i, max (x i) 0) := by fun_prop
  exact (measurableSet_le hbefore measurable_const).inter (measurableSet_lt measurable_const hafter)

theorem countBox_preimage (n : ℕ) (t : ℝ) :
    iidPrefix (n + 1) ⁻¹' countBox n t = arrivalIntervalEvent t n := by
  ext x
  simp only [Set.mem_preimage, countBox, Set.mem_setOf_eq, iidPrefix, Fin.val_castSucc,
    arrivalIntervalEvent, arrivalTime, holdingTime, Finset.sum_range]

theorem countBox_mass (Λ t : ℝ≥0) (hΛ : 0 < Λ) (n : ℕ) :
    (Measure.pi (fun _ : Fin (n + 1) => expMeasure (Λ : ℝ))) (countBox n t) =
      poissonMeasure (Λ * t) {n} := by
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr hΛ)
  have hp : (waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)).map (iidPrefix (n + 1)) =
      Measure.pi (fun _ : Fin (n + 1) => expMeasure (Λ : ℝ)) := iidLaw_map_prefix (expMeasure (Λ : ℝ)) (n + 1)
  have hc : (waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)).map
      (fun x => elapsedCount x (t : ℝ)) = poissonMeasure (Λ * t) := by
    simpa only [ClockedOscillatorIncrementBound.poissonClockCountLaw,
      ClockedOscillatorIncrementBound.poissonClockParameter] using
      waitSequenceMeasure_map_elapsedCount Λ t hΛ
  rw [← hp, Measure.map_apply (measurable_iidPrefix (n + 1)) (measurable_countBox n t), countBox_preimage]
  calc
    _ = (waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ))
        {x | elapsedCount x (t : ℝ) = n} := by
      apply measure_congr
      exact (waitSequence_nonexplosive_ae (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)).mono
        fun x hx => propext (elapsedCount_eq_iff_mem_arrivalIntervalEvent hx t.coe_nonneg n).symm
    _ = poissonMeasure (Λ * t) {n} := by
      change (waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ))
        ((fun x => elapsedCount x (t : ℝ)) ⁻¹' {n}) = _
      rw [← Measure.map_apply (measurable_elapsedCount (t : ℝ)) (measurableSet_singleton n), hc]

theorem firstMarkBox_univ_iff (n : ℕ) (reject : Set M) (x : Fin (n + 1) → M) :
    x ∈ firstMarkBox n reject Set.univ ↔ ∀ i : Fin n, x i.castSucc ∈ reject := by
  simp only [firstMarkBox, Set.mem_pi, Set.mem_univ, forall_const]
  constructor
  · intro h i
    simpa using h i.castSucc
  · intro h i
    by_cases hi : i.val < n
    · have he : (⟨i.val, hi⟩ : Fin n).castSucc = i := Fin.ext rfl
      simpa only [if_pos hi, he] using h ⟨i.val, hi⟩
    · simp [hi]

def survivalCell (accepted : Set M) (t : ℝ) (n : ℕ) : Set (Stream M) :=
  {sample | elapsedCount (waits sample) t = n ∧ ∀ i : Fin n, (sample i.val).2 ∉ accepted}

theorem measurable_survivalCell (accepted : Set M) (ha : MeasurableSet accepted) (t : ℝ) (n : ℕ) :
    MeasurableSet (survivalCell accepted t n) := by
  simp only [survivalCell, Set.setOf_and, Set.setOf_forall]
  exact (measurableSet_eq_fun ((measurable_elapsedCount t).comp measurable_waits) measurable_const).inter
    (MeasurableSet.iInter fun i : Fin n => ha.compl.preimage (measurable_pi_apply i.val).snd)

theorem survivalCell_mass (Λ t : ℝ≥0) (hΛ : 0 < Λ) (ν : Measure M) [IsProbabilityMeasure ν]
    (accepted : Set M) (ha : MeasurableSet accepted) (n : ℕ) :
    (iidLaw ((expMeasure (Λ : ℝ)).prod ν)) (survivalCell accepted t n) =
      poissonMeasure (Λ * t) {n} * (ν acceptedᶜ) ^ n := by
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr hΛ)
  let D : Set (Fin (n + 1) → ℝ × M) :=
    {x | (fun i => (x i).1) ∈ countBox n t ∧
      (fun i => (x i).2) ∈ firstMarkBox n acceptedᶜ Set.univ}
  have hb : MeasurableSet (firstMarkBox n acceptedᶜ Set.univ) := by
    apply MeasurableSet.univ_pi
    intro i
    split_ifs
    · exact ha.compl
    · exact MeasurableSet.univ
  have hD : MeasurableSet D := by
    have hfst : Measurable (fun x : Fin (n + 1) → ℝ × M => fun i => (x i).1) := by fun_prop
    have hsnd : Measurable (fun x : Fin (n + 1) → ℝ × M => fun i => (x i).2) := by fun_prop
    exact ((measurable_countBox n t).preimage hfst).inter (hb.preimage hsnd)
  have heq : survivalCell accepted t n =ᵐ[iidLaw ((expMeasure (Λ : ℝ)).prod ν)]
      iidPrefix (n + 1) ⁻¹' D := by
    rw [Filter.eventuallyEq_set]
    filter_upwards [nonexplosive_ae Λ hΛ ν] with sample hs
    change (elapsedCount (waits sample) (t : ℝ) = n ∧ _) ↔
      ((fun i : Fin (n + 1) => (sample i.val).1) ∈ countBox n t ∧
       (fun i : Fin (n + 1) => (sample i.val).2) ∈ firstMarkBox n acceptedᶜ Set.univ)
    rw [elapsedCount_eq_iff_mem_arrivalIntervalEvent hs t.coe_nonneg n, firstMarkBox_univ_iff]
    exact and_congr (Set.ext_iff.mp (countBox_preimage n t) (waits sample)).symm Iff.rfl
  rw [measure_congr heq, ← Measure.map_apply (measurable_iidPrefix (n + 1)) hD, iidLaw_map_prefix]
  change (Measure.pi (fun _ : Fin (n + 1) => (expMeasure (Λ : ℝ)).prod ν)) D = _
  dsimp only [D]
  rw [finite_wait_mark_block_mass (expMeasure (Λ : ℝ)) ν n (countBox n t) acceptedᶜ Set.univ
    (measurable_countBox n t) ha.compl MeasurableSet.univ,
    countBox_mass Λ t hΛ n, measure_univ, mul_one]

theorem arrival_after_iff {x : ℕ → ℝ} (hx : Nonexplosive x) {t : ℝ} (ht : 0 ≤ t) (j : ℕ) :
    t < arrivalTime x (j + 1) ↔ elapsedCount x t ≤ j := by
  have hb := (elapsedCount_eq_iff_mem_arrivalIntervalEvent hx ht (elapsedCount x t)).mp rfl
  constructor
  · intro hj
    by_contra hn
    have hm := arrivalTime_mono x (by omega : j + 1 ≤ elapsedCount x t)
    exact (not_lt_of_ge (hm.trans hb.1)) hj
  · intro hj
    exact lt_of_lt_of_le hb.2 (arrivalTime_mono x (Nat.add_le_add_right hj 1))

theorem output_survival (Λ t q : ℝ≥0) (hΛ : 0 < Λ) (hq1 : q ≤ 1)
    (ν : Measure M) [IsProbabilityMeasure ν] (accepted : Set M)
    (ha : MeasurableSet accepted) (hpos : 0 < ν accepted) (hq : ν acceptedᶜ = (q : ℝ≥0∞))
    (destination : M → S) :
    (iidLaw ((expMeasure (Λ : ℝ)).prod ν)) {sample | (t : ℝ) < (output accepted destination sample).2} =
      ENNReal.ofReal (Real.exp (-((Λ * t : ℝ≥0) : ℝ) * (1 - (q : ℝ)))) := by
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr hΛ)
  have hd : Pairwise (fun n m => Disjoint (survivalCell accepted t n) (survivalCell accepted t m)) := by
    intro n m hnm
    apply Set.disjoint_left.mpr
    intro sample hn hm
    exact hnm (hn.1.symm.trans hm.1)
  have heq : {sample | (t : ℝ) < (output accepted destination sample).2}
      =ᵐ[iidLaw ((expMeasure (Λ : ℝ)).prod ν)] ⋃ n, survivalCell accepted t n := by
    rw [Filter.eventuallyEq_set]
    filter_upwards [ever_ae (expMeasure (Λ : ℝ)) ν accepted ha hpos, nonexplosive_ae Λ hΛ ν]
      with sample hs hclock
    have hj := index_spec accepted sample hs
    simp only [Set.mem_setOf_eq, Set.mem_iUnion]
    constructor
    · intro htime
      have hcount : elapsedCount (waits sample) (t : ℝ) ≤ index accepted sample :=
        (arrival_after_iff hclock t.coe_nonneg _).mp htime
      refine ⟨elapsedCount (waits sample) (t : ℝ), rfl, ?_⟩
      intro i
      exact hj.2 i.val (lt_of_lt_of_le i.isLt hcount)
    · rintro ⟨n, hn⟩
      have hnj : n ≤ index accepted sample := by
        by_contra h
        exact hn.2 ⟨index accepted sample, by omega⟩ hj.1
      exact (arrival_after_iff hclock t.coe_nonneg _).mpr (hn.1.le.trans hnj)
  rw [measure_congr heq, measure_iUnion hd (measurable_survivalCell accepted ha t)]
  simp_rw [survivalCell_mass Λ t hΛ ν accepted ha, hq]
  simpa only [neg_mul] using poissonMeasure_pgf (Λ * t) q hq1

theorem iid_randomPrefix_output_mass
    {A B : Type*} [MeasurableSpace A] [MeasurableSpace B]
    (ν : Measure A) [IsProbabilityMeasure ν]
    (E : (n : ℕ) → Set (Fin (n + 1) → A))
    (G : (n : ℕ) → (Fin (n + 1) → A) → B)
    (J : (ℕ → A) → ℕ) (F : (ℕ → A) → B)
    (hE : ∀ n, MeasurableSet (E n)) (hG : ∀ n, Measurable (G n))
    (hF : Measurable F)
    (hcover : ∀ᵐ ω ∂iidLaw ν, ∃ n, iidPrefix (n + 1) ω ∈ E n)
    (hpiece : ∀ n ω, iidPrefix (n + 1) ω ∈ E n →
      J ω = n ∧ F ω = G n (iidPrefix (n + 1) ω))
    (U : Set B) (hU : MeasurableSet U) :
    ((iidLaw ν).map F) U =
      ∑' n, (Measure.pi (fun _ : Fin (n + 1) => ν)) (E n ∩ G n ⁻¹' U) := by
  let D (n : ℕ) := E n ∩ G n ⁻¹' U
  let C (n : ℕ) := iidPrefix (n + 1) ⁻¹' D n
  have hD (n : ℕ) : MeasurableSet (D n) := (hE n).inter (hU.preimage (hG n))
  have hC (n : ℕ) : MeasurableSet (C n) := (hD n).preimage (measurable_iidPrefix (n + 1))
  have hdisj : Pairwise (fun n m => Disjoint (C n) (C m)) := by
    intro n m hnm
    apply Set.disjoint_left.mpr
    intro ω hn hm
    exact hnm ((hpiece n ω hn.1).1.symm.trans (hpiece m ω hm.1).1)
  have hmass (n : ℕ) : (iidLaw ν) (C n) =
      (Measure.pi (fun _ : Fin (n + 1) => ν)) (D n) := by
    change (iidLaw ν) (iidPrefix (n + 1) ⁻¹' D n) = _
    rw [← Measure.map_apply (measurable_iidPrefix (n + 1)) (hD n), iidLaw_map_prefix]
  have heq : F ⁻¹' U =ᵐ[iidLaw ν] ⋃ n, C n := by
    rw [Filter.eventuallyEq_set]
    filter_upwards [hcover] with ω hω
    constructor
    · intro hFω
      obtain ⟨n, hn⟩ := hω
      apply Set.mem_iUnion.mpr
      refine ⟨n, hn, ?_⟩
      change G n (iidPrefix (n + 1) ω) ∈ U
      change F ω ∈ U at hFω
      simpa only [(hpiece n ω hn).2] using hFω
    · intro hω
      obtain ⟨n, hn⟩ := Set.mem_iUnion.mp hω
      change F ω ∈ U
      exact (hpiece n ω hn.1).2.symm ▸ hn.2
  rw [Measure.map_apply hF hU, measure_congr heq, measure_iUnion hdisj hC]
  exact tsum_congr hmass

theorem firstMarkBox_iff (n : ℕ) (reject accept : Set M) (x : Fin (n + 1) → M) :
    x ∈ firstMarkBox n reject accept ↔
      (∀ i : Fin n, x i.castSucc ∈ reject) ∧ x (Fin.last n) ∈ accept := by
  simp only [firstMarkBox, Set.mem_pi, Set.mem_univ, forall_const]
  constructor
  · intro h
    exact ⟨fun i => by simpa using h i.castSucc, by simpa using h (Fin.last n)⟩
  · rintro ⟨hp, hl⟩ i
    by_cases hi : i.val < n
    · have he : (⟨i.val, hi⟩ : Fin n).castSucc = i := Fin.ext rfl
      simpa only [if_pos hi, he] using hp ⟨i.val, hi⟩
    · have he : i = Fin.last n := Fin.ext (by simp only [Fin.val_last]; have := i.isLt; omega)
      subst i
      simpa using hl

def holdingBox (n : ℕ) (T : Set ℝ) : Set (Fin (n + 1) → ℝ) := {x | (∑ i, max (x i) 0) ∈ T}

theorem measurable_holdingBox (n : ℕ) (T : Set ℝ) (hT : MeasurableSet T) :
    MeasurableSet (holdingBox n T) := hT.preimage (by fun_prop)

theorem block_rectangle_mass (μ : Measure ℝ) (ν : Measure M) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (accepted : Set M) (ha : MeasurableSet accepted) (destination : M → S) (hd : Measurable destination)
    (n : ℕ) (U : Set S) (T : Set ℝ) (hU : MeasurableSet U) (hT : MeasurableSet T) :
    (Measure.pi (fun _ : Fin (n + 1) => μ.prod ν))
      (block accepted n ∩ blockOutput destination n ⁻¹' (U ×ˢ T)) =
      (Measure.pi (fun _ : Fin (n + 1) => μ)) (holdingBox n T) *
        ((ν acceptedᶜ) ^ n * ν (accepted ∩ destination ⁻¹' U)) := by
  have he : block accepted n ∩ blockOutput destination n ⁻¹' (U ×ˢ T) =
      {x | (fun i => (x i).1) ∈ holdingBox n T ∧
        (fun i => (x i).2) ∈ firstMarkBox n acceptedᶜ (accepted ∩ destination ⁻¹' U)} := by
    ext x
    simp only [Set.mem_inter_iff, Set.mem_preimage, Set.mem_prod, block, blockOutput, holdingBox,
      Set.mem_setOf_eq, firstMarkBox_iff, Set.mem_compl_iff]
    tauto
  rw [he]
  exact finite_wait_mark_block_mass μ ν n (holdingBox n T) acceptedᶜ
    (accepted ∩ destination ⁻¹' U) (measurable_holdingBox n T hT) ha.compl (ha.inter (hU.preimage hd))

theorem output_prod (μ : Measure ℝ) (ν : Measure M) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (accepted : Set M) (ha : MeasurableSet accepted) (hpos : 0 < ν accepted)
    (destination : M → S) (hd : Measurable destination) (row : Measure S) [IsProbabilityMeasure row] (a : ℝ≥0∞)
    (hmark : ∀ U, MeasurableSet U → ν (accepted ∩ destination ⁻¹' U) = a * row U) :
    (iidLaw (μ.prod ν)).map (output accepted destination) =
      row.prod ((iidLaw (μ.prod ν)).map (fun sample => (output accepted destination sample).2)) := by
  have hf := measurable_output accepted ha destination hd
  have hhold : Measurable (fun sample => (output accepted destination sample).2) := measurable_snd.comp hf
  letI : IsProbabilityMeasure ((iidLaw (μ.prod ν)).map (fun sample => (output accepted destination sample).2)) :=
    Measure.isProbabilityMeasure_map hhold.aemeasurable
  have hmass (U : Set S) (T : Set ℝ) (hU : MeasurableSet U) (hT : MeasurableSet T) :=
    iid_randomPrefix_output_mass (μ.prod ν) (block accepted) (blockOutput destination)
      (index accepted) (output accepted destination) (measurable_block accepted ha)
      (measurable_blockOutput destination hd) hf (block_cover μ ν accepted ha hpos)
      (block_piece accepted destination) (U ×ˢ T) (hU.prod hT)
  have hfactor (n : ℕ) (U : Set S) (T : Set ℝ) (hU : MeasurableSet U) (hT : MeasurableSet T) :
      (Measure.pi (fun _ : Fin (n + 1) => μ.prod ν))
        (block accepted n ∩ blockOutput destination n ⁻¹' (U ×ˢ T)) =
        row U * (Measure.pi (fun _ : Fin (n + 1) => μ.prod ν))
          (block accepted n ∩ blockOutput destination n ⁻¹' (Set.univ ×ˢ T)) := by
    rw [block_rectangle_mass μ ν accepted ha destination hd n U T hU hT,
      block_rectangle_mass μ ν accepted ha destination hd n Set.univ T MeasurableSet.univ hT,
      hmark U hU, hmark Set.univ MeasurableSet.univ]
    simp only [measure_univ, mul_one]
    ac_rfl
  refine (Measure.prod_eq (μ := row)
    (ν := (iidLaw (μ.prod ν)).map (fun sample => (output accepted destination sample).2))
    (μν := (iidLaw (μ.prod ν)).map (output accepted destination)) ?_).symm
  intro U T hU hT
  calc
    _ = row U * ((iidLaw (μ.prod ν)).map (output accepted destination)) (Set.univ ×ˢ T) := by
      rw [hmass U T hU hT, hmass Set.univ T MeasurableSet.univ hT]
      simp_rw [hfactor _ U T hU hT]
      exact ENNReal.tsum_mul_left
    _ = row U * ((iidLaw (μ.prod ν)).map (fun sample => (output accepted destination sample).2)) T := by
      rw [Measure.map_apply hf (MeasurableSet.univ.prod hT), Measure.map_apply hhold hT]
      have he : output accepted destination ⁻¹' (Set.univ ×ˢ T) =
          (fun sample => (output accepted destination sample).2) ⁻¹' T := by
        ext sample
        simp
      rw [he]

theorem eq_expMeasure_of_survival (τ : Measure ℝ) [IsProbabilityMeasure τ]
    (exitRate : ℝ) (hRate : 0 < exitRate)
    (htail : ∀ t : ℝ≥0, τ (Set.Ioi (t : ℝ)) = ENNReal.ofReal (Real.exp (-(exitRate * (t : ℝ))))) :
    τ = expMeasure exitRate := by
  letI : IsProbabilityMeasure (expMeasure exitRate) := isProbabilityMeasure_expMeasure hRate
  have hic (x : ℝ) : τ (Set.Iic x) = 1 - τ (Set.Ioi x) := by
    rw [← Set.compl_Ioi, prob_compl_eq_one_sub measurableSet_Ioi]
  have hzero : τ (Set.Iic 0) = 0 := by
    have ht0 : τ (Set.Ioi 0) = 1 := by simpa using htail 0
    rw [hic 0, ht0, tsub_self]
  apply Measure.ext_of_Iic
  intro x
  by_cases hx : 0 ≤ x
  · have htx : τ (Set.Ioi x) = ENNReal.ofReal (Real.exp (-(exitRate * x))) := htail ⟨x, hx⟩
    rw [hic x, htx, ← ofReal_cdf, cdf_expMeasure_eq hRate, if_pos hx]
    rw [← ENNReal.ofReal_one, ← ENNReal.ofReal_sub 1 (Real.exp_pos _).le]
  · have hxzero : τ (Set.Iic x) = 0 := by
      apply le_antisymm _ bot_le
      exact (measure_mono (Set.Iic_subset_Iic.mpr (le_of_not_ge hx))).trans hzero.le
    rw [hxzero, ← ofReal_cdf, cdf_expMeasure_eq hRate, if_neg hx, ENNReal.ofReal_zero]

theorem output_holding_law (Λ q : ℝ≥0) (hΛ : 0 < Λ) (hq1 : q ≤ 1) (exitRate : ℝ) (hRate : 0 < exitRate)
    (hscale : (Λ : ℝ) * (1 - (q : ℝ)) = exitRate) (ν : Measure M) [IsProbabilityMeasure ν] (accepted : Set M)
    (ha : MeasurableSet accepted) (hpos : 0 < ν accepted) (hq : ν acceptedᶜ = (q : ℝ≥0∞))
    (destination : M → S) (hd : Measurable destination) :
    (iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map
      (fun sample => (output accepted destination sample).2) = expMeasure exitRate := by
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr hΛ)
  have hh : Measurable (fun sample => (output accepted destination sample).2) :=
    measurable_snd.comp (measurable_output accepted ha destination hd)
  letI : IsProbabilityMeasure ((iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map
      (fun sample => (output accepted destination sample).2)) := Measure.isProbabilityMeasure_map hh.aemeasurable
  apply eq_expMeasure_of_survival _ exitRate hRate
  intro t
  rw [Measure.map_apply hh measurableSet_Ioi]
  change (iidLaw ((expMeasure (Λ : ℝ)).prod ν))
    {sample | (t : ℝ) < (output accepted destination sample).2} = _
  rw [output_survival Λ t q hΛ hq1 ν accepted ha hpos hq destination]
  congr 2
  rw [← hscale]
  simp only [NNReal.coe_mul]
  ring

def normalize (exitRate : ℝ) (z : S × ℝ) : S × ℝ := (z.1, exitRate * z.2)

theorem measurable_normalize (exitRate : ℝ) : Measurable (normalize (S := S) exitRate) :=
  measurable_fst.prodMk (measurable_const.mul measurable_snd)

theorem expMeasure_mul (exitRate : ℝ) (hRate : 0 < exitRate) :
    (expMeasure exitRate).map (fun t : ℝ => exitRate * t) = expMeasure 1 := by
  rw [← FinitePushedRateJumpProcessClock.map_expMeasure_one_div exitRate hRate,
    Measure.map_map (by fun_prop) (by fun_prop)]
  have he : (fun t : ℝ => exitRate * (t / exitRate)) = id := by
    funext t
    dsimp
    field_simp [ne_of_gt hRate]
  change (expMeasure 1).map (fun t : ℝ => exitRate * (t / exitRate)) = expMeasure 1
  rw [he, Measure.map_id]

/-- Operational first accepted block: successor, normalized physical holding
time, and the unused proposal stream have the asserted independent joint law. -/
theorem one_block (Λ q : ℝ≥0) (hΛ : 0 < Λ) (hq1 : q ≤ 1) (exitRate : ℝ) (hRate : 0 < exitRate)
    (hscale : (Λ : ℝ) * (1 - (q : ℝ)) = exitRate) (ν : Measure M) [IsProbabilityMeasure ν]
    (accepted : Set M) (ha : MeasurableSet accepted) (hpos : 0 < ν accepted)
    (hq : ν acceptedᶜ = (q : ℝ≥0∞)) (destination : M → S) (hd : Measurable destination)
    (row : Measure S) [IsProbabilityMeasure row] (a : ℝ≥0∞)
    (hmark : ∀ U, MeasurableSet U → ν (accepted ∩ destination ⁻¹' U) = a * row U) :
    (iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map (fun sample =>
      (normalize exitRate (output accepted destination sample), iidDrop (index accepted sample + 1) sample)) =
      (row.prod (expMeasure 1)).prod (iidLaw ((expMeasure (Λ : ℝ)).prod ν)) := by
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr hΛ)
  letI : IsProbabilityMeasure (expMeasure exitRate) := isProbabilityMeasure_expMeasure hRate
  have hf := measurable_output accepted ha destination hd
  have hn := measurable_normalize (S := S) exitRate
  have hout : (iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map (output accepted destination) =
      row.prod (expMeasure exitRate) := by
    rw [output_prod (expMeasure (Λ : ℝ)) ν accepted ha hpos destination hd row a hmark,
      output_holding_law Λ q hΛ hq1 exitRate hRate hscale ν accepted ha hpos hq destination hd]
  have hnormalized : (iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map
      (normalize exitRate ∘ output accepted destination) = row.prod (expMeasure 1) := by
    rw [← Measure.map_map hn hf, hout]
    change (row.prod (expMeasure exitRate)).map (Prod.map id (fun t : ℝ => exitRate * t)) = _
    rw [← Measure.map_prod_map row (expMeasure exitRate) measurable_id (by fun_prop),
      Measure.map_id, expMeasure_mul exitRate hRate]
  have hfresh := iid_randomPrefix_freshTail ((expMeasure (Λ : ℝ)).prod ν)
    (block accepted) (fun n => normalize exitRate ∘ blockOutput destination n)
    (index accepted) (normalize exitRate ∘ output accepted destination)
    (measurable_block accepted ha) (fun n => hn.comp (measurable_blockOutput destination hd n))
    (measurable_index accepted ha) (hn.comp hf) (block_cover (expMeasure (Λ : ℝ)) ν accepted ha hpos)
    (by
      intro n sample hs
      obtain ⟨hj, ho⟩ := block_piece accepted destination n sample hs
      exact ⟨hj, congrArg (normalize exitRate) ho⟩)
  simpa only [Function.comp_apply, hnormalized] using hfresh

end FirstAccepted

section TemporalWordSplit

open TimedFiniteWordLaw

lemma intervalTimeLaw_normalized (T : ℝ≥0) (hT : 0 < T) :
    intervalTimeLaw T = (T : ℝ≥0∞)⁻¹ •
      (volume : Measure ℝ).restrict (Set.Ioc 0 (T : ℝ)) := by
  rw [intervalTimeLaw, if_pos hT, ProbabilityTheory.cond]
  simp only [Real.volume_Ioc, sub_zero, ENNReal.ofReal_coe_nnreal]

lemma ennreal_ratio_inv_cancel (s T : ℝ≥0) (hs : 0 < s) (hT : 0 < T) :
    ((s / T : ℝ≥0) : ℝ≥0∞) * (s : ℝ≥0∞)⁻¹ = (T : ℝ≥0∞)⁻¹ := by
  rw [ENNReal.coe_div hT.ne', div_eq_mul_inv,
    mul_comm (s : ℝ≥0∞) (T : ℝ≥0∞)⁻¹]
  exact ENNReal.mul_inv_cancel_right (ENNReal.coe_ne_zero.mpr hs.ne') ENNReal.coe_ne_top

lemma volume_restrict_Ioc_add (T s : ℝ≥0) (hsT : s ≤ T) :
    ((volume : Measure ℝ).restrict (Set.Ioc 0 ((T - s : ℝ≥0) : ℝ))).map
      (fun x : ℝ => x + (s : ℝ)) =
      (volume : Measure ℝ).restrict (Set.Ioc (s : ℝ) (T : ℝ)) := by
  have hpre : (fun x : ℝ => x + (s : ℝ)) ⁻¹' Set.Ioc (s : ℝ) (T : ℝ) =
      Set.Ioc 0 ((T - s : ℝ≥0) : ℝ) := by
    ext x
    simp only [Set.mem_preimage, Set.mem_Ioc, NNReal.coe_sub hsT]
    constructor <;> rintro ⟨hl, hu⟩ <;> constructor <;> linarith
  have hmap := ((measurePreserving_add_right (volume : Measure ℝ) (s : ℝ)).restrict_preimage
    (s := Set.Ioc (s : ℝ) (T : ℝ)) measurableSet_Ioc).map_eq
  rw [hpre] at hmap
  exact hmap

lemma intervalTimeLaw_restrict_Ioc_left (T s : ℝ≥0) (hT : 0 < T) (hsT : s ≤ T) :
    (intervalTimeLaw T).restrict (Set.Ioc 0 (s : ℝ)) =
      ((s / T : ℝ≥0) : ℝ≥0∞) • intervalTimeLaw s := by
  by_cases hs : 0 < s
  · have hsub : Set.Ioc (0 : ℝ) (s : ℝ) ⊆ Set.Ioc 0 (T : ℝ) :=
      Set.Ioc_subset_Ioc le_rfl (by exact_mod_cast hsT)
    rw [intervalTimeLaw_normalized T hT, Measure.restrict_smul,
      Measure.restrict_restrict_of_subset hsub,
      intervalTimeLaw_normalized s hs, smul_smul, ennreal_ratio_inv_cancel s T hs hT]
  · have hs0 : s = 0 := le_antisymm (le_of_not_gt hs) bot_le
    subst s
    simp

lemma intervalTimeLaw_restrict_Ioc_right (T s : ℝ≥0) (hT : 0 < T) (hsT : s ≤ T) :
    (intervalTimeLaw T).restrict (Set.Ioc (s : ℝ) (T : ℝ)) =
      (((T - s) / T : ℝ≥0) : ℝ≥0∞) •
        (intervalTimeLaw (T - s)).map (fun x : ℝ => x + (s : ℝ)) := by
  by_cases hs : s < T
  · have hD : 0 < T - s := tsub_pos_iff_lt.mpr hs
    have hsub : Set.Ioc (s : ℝ) (T : ℝ) ⊆ Set.Ioc 0 (T : ℝ) :=
      Set.Ioc_subset_Ioc s.2 le_rfl
    rw [intervalTimeLaw_normalized T hT, Measure.restrict_smul,
      Measure.restrict_restrict_of_subset hsub,
      intervalTimeLaw_normalized (T - s) hD, Measure.map_smul,
      volume_restrict_Ioc_add T s hsT, smul_smul,
      ennreal_ratio_inv_cancel (T - s) T hD hT]
  · have heq : s = T := le_antisymm hsT (le_of_not_gt hs)
    subst s
    simp

lemma intervalTimeLaw_restrict_compl_Ioc (T s : ℝ≥0) (hT : 0 < T) (hsT : s ≤ T) :
    (intervalTimeLaw T).restrict ((Set.Ioc 0 (s : ℝ))ᶜ) =
      (((T - s) / T : ℝ≥0) : ℝ≥0∞) •
        (intervalTimeLaw (T - s)).map (fun x : ℝ => x + (s : ℝ)) := by
  rw [← intervalTimeLaw_restrict_Ioc_right T s hT hsT]
  have hsub : Set.Ioc (s : ℝ) (T : ℝ) ⊆ Set.Ioc 0 (T : ℝ) :=
    Set.Ioc_subset_Ioc s.2 le_rfl
  have hinter : (Set.Ioc (0 : ℝ) (s : ℝ))ᶜ ∩ Set.Ioc 0 (T : ℝ) =
      Set.Ioc (s : ℝ) (T : ℝ) := by
    ext x
    simp only [Set.mem_inter_iff, Set.mem_compl_iff, Set.mem_Ioc]
    constructor
    · rintro ⟨hn, h0, hxT⟩
      exact ⟨lt_of_not_ge (fun hxs => hn ⟨h0, hxs⟩), hxT⟩
    · rintro ⟨hsx, hxT⟩
      exact ⟨fun h => (not_lt_of_ge h.2) hsx, lt_of_le_of_lt s.2 hsx, hxT⟩
  simp only [intervalTimeLaw_normalized T hT, Measure.restrict_smul]
  rw [Measure.restrict_restrict measurableSet_Ioc.compl,
    Measure.restrict_restrict_of_subset hsub, hinter]

variable {P : Type*} [MeasurableSpace P]

lemma timePayload_restrict_left (μ : Measure P) [IsProbabilityMeasure μ]
    (T s : ℝ≥0) (hT : 0 < T) (hsT : s ≤ T) :
    ((intervalTimeLaw T).prod μ).restrict
      (Set.Ioc (0 : ℝ) (s : ℝ) ×ˢ (Set.univ : Set P)) =
      ((s / T : ℝ≥0) : ℝ≥0∞) • ((intervalTimeLaw s).prod μ) := by
  rw [← Measure.restrict_prod_eq_prod_univ,
    intervalTimeLaw_restrict_Ioc_left T s hT hsT, Measure.prod_smul_left]

lemma timePayload_restrict_right (μ : Measure P) [IsProbabilityMeasure μ]
    (T s : ℝ≥0) (hT : 0 < T) (hsT : s ≤ T) :
    ((intervalTimeLaw T).prod μ).restrict
      ((Set.Ioc (0 : ℝ) (s : ℝ) ×ˢ (Set.univ : Set P))ᶜ) =
      (((T - s) / T : ℝ≥0) : ℝ≥0∞) •
        (((intervalTimeLaw (T - s)).map (fun x : ℝ => x + (s : ℝ))).prod μ) := by
  have hcompl : (Set.Ioc (0 : ℝ) (s : ℝ) ×ˢ (Set.univ : Set P))ᶜ =
      (Set.Ioc (0 : ℝ) (s : ℝ))ᶜ ×ˢ (Set.univ : Set P) := by
    ext z
    simp
  rw [hcompl, ← Measure.restrict_prod_eq_prod_univ,
    intervalTimeLaw_restrict_compl_Ioc T s hT hsT, Measure.prod_smul_left]

lemma shiftedTimePayloadLaw (μ : Measure P) [IsProbabilityMeasure μ] (D s : ℝ≥0) :
    (((intervalTimeLaw D).map (fun x : ℝ => x + (s : ℝ))).prod μ) =
      ((intervalTimeLaw D).prod μ).map (fun z : ℝ × P => (z.1 + (s : ℝ), z.2)) := by
  change (((intervalTimeLaw D).map (fun x : ℝ => x + (s : ℝ))).prod μ) =
    ((intervalTimeLaw D).prod μ).map (Prod.map (fun x : ℝ => x + (s : ℝ)) id)
  rw [← Measure.map_prod_map (intervalTimeLaw D) μ (by fun_prop) measurable_id, Measure.map_id]

lemma temporal_split_weights (T s : ℝ≥0) (hT : 0 < T) (hsT : s ≤ T) :
    s / T + (T - s) / T = 1 := by
  rw [← add_div, add_comm s (T - s), tsub_add_cancel_of_le hsT, div_self hT.ne']

lemma temporal_split_rate (κ T x : ℝ≥0) (hT : 0 < T) :
    (κ * T) * (x / T) = κ * x := by
  rw [div_eq_mul_inv]
  calc
    κ * T * (x * T⁻¹) = κ * x * (T * T⁻¹) := by ring
    _ = κ * x := by rw [mul_inv_cancel₀ hT.ne', mul_one]

theorem poissonWordLaw_temporal_split (μ : Measure P) [IsProbabilityMeasure μ]
    (κ T s : ℝ≥0) (hκ : 0 < κ) (hT : 0 < T) (hsT : s ≤ T) :
    (poissonWordLaw (κ * T) ((intervalTimeLaw T).prod μ)).map
      (splitWord (Set.Ioc (0 : ℝ) (s : ℝ) ×ˢ (Set.univ : Set P))) =
      (poissonWordLaw (κ * s) ((intervalTimeLaw s).prod μ)).prod
        (poissonWordLaw (κ * (T - s))
          (((intervalTimeLaw (T - s)).map (fun x : ℝ => x + (s : ℝ))).prod μ)) := by
  letI : IsProbabilityMeasure
      ((intervalTimeLaw (T - s)).map (fun x : ℝ => x + (s : ℝ))) :=
    Measure.isProbabilityMeasure_map (measurable_id.add_const (s : ℝ)).aemeasurable
  have h := poissonWordLaw_split (κ * T) (s / T) ((T - s) / T)
    (mul_pos hκ hT) (temporal_split_weights T s hT hsT)
    ((intervalTimeLaw T).prod μ) ((intervalTimeLaw s).prod μ)
    (((intervalTimeLaw (T - s)).map (fun x : ℝ => x + (s : ℝ))).prod μ)
    (Set.Ioc (0 : ℝ) (s : ℝ) ×ˢ (Set.univ : Set P))
    (measurableSet_Ioc.prod MeasurableSet.univ)
    (timePayload_restrict_left μ T s hT hsT) (timePayload_restrict_right μ T s hT hsT)
  simpa only [temporal_split_rate κ T s hT,
    temporal_split_rate κ T (T - s) hT] using h

end TemporalWordSplit

namespace FiniteAddressThinning

open Classical FinitePushedRateJumpProcess
variable {A D : Type*} [Fintype A] [Nonempty A] [MeasurableSpace A] [MeasurableSingletonClass A]
  [MeasurableSpace D]

def law (A : Type*) [Fintype A] [Nonempty A] [MeasurableSpace A] [MeasurableSingletonClass A] : Measure (A × ℝ) :=
  (PMF.uniformOfFintype A).toMeasure.prod (TimedFiniteWordLaw.intervalTimeLaw 1)

instance law_probability : IsProbabilityMeasure (law A) := by unfold law; infer_instance

def accepted (r : A → ℝ) (rPlus : ℝ) : Set (A × ℝ) := {z | z.2 ≤ r z.1 / rPlus}
def destination (d : A → D) (z : A × ℝ) : D := d z.1

theorem measurable_accepted (r : A → ℝ) (rPlus : ℝ) : MeasurableSet (accepted r rPlus) :=
  measurableSet_le measurable_snd (((measurable_of_countable r).comp measurable_fst).div_const rPlus)

theorem measurable_destination (d : A → D) : Measurable (destination d) :=
  (measurable_of_countable d).comp measurable_fst

theorem unit_Iic (x : ℝ) (_hx0 : 0 ≤ x) (hx1 : x ≤ 1) :
    TimedFiniteWordLaw.intervalTimeLaw 1 (Set.Iic x) = ENNReal.ofReal x := by
  have hinter : Set.Ioc (0 : ℝ) 1 ∩ Set.Iic x = Set.Ioc 0 x := by
    rw [Set.Ioc_inter_Iic, min_eq_right hx1]
  rw [TimedFiniteWordLaw.intervalTimeLaw, if_pos (by norm_num : 0 < (1 : ℝ≥0)),
    cond_apply measurableSet_Ioc]
  norm_num only [NNReal.coe_one]
  rw [hinter]
  simp [Real.volume_Ioc]

theorem accepted_destination_mass (r : A → ℝ) (rPlus : ℝ) (hplus : 0 < rPlus)
    (hr0 : ∀ a, 0 ≤ r a) (hr1 : ∀ a, r a ≤ rPlus) (d : A → D) (U : Set D) (hU : MeasurableSet U) :
    law A (accepted r rPlus ∩ destination d ⁻¹' U) =
      ∑ a, if d a ∈ U then ENNReal.ofReal (r a / ((Fintype.card A : ℝ) * rPlus)) else 0 := by
  have hc : 0 < (Fintype.card A : ℝ) := by exact_mod_cast Fintype.card_pos
  have hm : MeasurableSet (accepted r rPlus ∩ destination d ⁻¹' U) :=
    (measurable_accepted r rPlus).inter (hU.preimage (measurable_destination d))
  rw [law, Measure.prod_apply hm, lintegral_fintype]
  apply Finset.sum_congr rfl
  intro a _
  have hsection : Prod.mk a ⁻¹' (accepted r rPlus ∩ destination d ⁻¹' U) =
      if d a ∈ U then Set.Iic (r a / rPlus) else ∅ := by
    ext u
    by_cases hd : d a ∈ U <;> simp [accepted, destination, hd]
  rw [hsection, (PMF.uniformOfFintype A).toMeasure_apply_singleton a (measurableSet_singleton a),
    PMF.uniformOfFintype_apply]
  by_cases hd : d a ∈ U
  · rw [if_pos hd, if_pos hd,
      unit_Iic _ (div_nonneg (hr0 a) hplus.le) ((div_le_one hplus).mpr (hr1 a))]
    have he : r a / ((Fintype.card A : ℝ) * rPlus) = (r a / rPlus) / (Fintype.card A : ℝ) := by
      field_simp [ne_of_gt hc, ne_of_gt hplus] <;> ring
    rw [he, ENNReal.ofReal_div_of_pos hc, ENNReal.ofReal_natCast, div_eq_mul_inv]
    rw [div_eq_mul_inv]
  · simp [hd]

def proposalIntensity (A : Type*) [Fintype A] (rPlus : ℝ) : ℝ := (Fintype.card A : ℝ) * rPlus

theorem proposalIntensity_positive (rPlus : ℝ) (hplus : 0 < rPlus) : 0 < proposalIntensity A rPlus := by
  have hc : 0 < (Fintype.card A : ℝ) := by exact_mod_cast Fintype.card_pos
  exact mul_pos hc hplus

theorem accepted_mass_ofReal (r : A → ℝ) (rPlus : ℝ) (hplus : 0 < rPlus)
    (hr0 : ∀ a, 0 ≤ r a) (hr1 : ∀ a, r a ≤ rPlus) (d : A → D) (U : Set D) (hU : MeasurableSet U) :
    law A (accepted r rPlus ∩ destination d ⁻¹' U) =
      ENNReal.ofReal ((∑ a, if d a ∈ U then r a else 0) / proposalIntensity A rPlus) := by
  have hΛ := proposalIntensity_positive (A := A) rPlus hplus
  have hnonneg (a : A) : 0 ≤ (if d a ∈ U then r a else 0) := by
    by_cases h : d a ∈ U
    · simpa [h] using hr0 a
    · simp [h]
  rw [accepted_destination_mass r rPlus hplus hr0 hr1 d U hU, Finset.sum_div,
    ENNReal.ofReal_sum_of_nonneg (fun a _ => div_nonneg (hnonneg a) hΛ.le)]
  apply Finset.sum_congr rfl
  intro a _
  by_cases h : d a ∈ U <;> simp [h, proposalIntensity]

def pushed [Fintype D] [DecidableEq D] (r : A → ℝ) (d : A → D) (next : D) : ℝ :=
  ∑ a, if d a = next then r a else 0

theorem pushed_sum_on [Fintype D] [DecidableEq D] (r : A → ℝ) (d : A → D) (U : Set D) :
    (∑ next, if next ∈ U then pushed r d next else 0) = ∑ a, if d a ∈ U then r a else 0 := by
  unfold pushed
  calc
    _ = ∑ next, ∑ a, if d a = next then (if next ∈ U then r a else 0) else 0 := by
      apply Finset.sum_congr rfl
      intro next _
      by_cases h : next ∈ U <;> simp [h]
    _ = ∑ a, ∑ next, if d a = next then (if next ∈ U then r a else 0) else 0 := by rw [Finset.sum_comm]
    _ = _ := by simp

theorem accepted_mass_pushed [Fintype D] [DecidableEq D]
    (r : A → ℝ) (rPlus : ℝ) (hplus : 0 < rPlus) (hr0 : ∀ a, 0 ≤ r a) (hr1 : ∀ a, r a ≤ rPlus)
    (d : A → D) (U : Set D) (hU : MeasurableSet U) :
    law A (accepted r rPlus ∩ destination d ⁻¹' U) =
      ENNReal.ofReal ((∑ next, if next ∈ U then pushed r d next else 0) / proposalIntensity A rPlus) := by
  rw [accepted_mass_ofReal r rPlus hplus hr0 hr1 d U hU, pushed_sum_on]

theorem accepted_total_mass (r : A → ℝ) (rPlus : ℝ) (hplus : 0 < rPlus)
    (hr0 : ∀ a, 0 ≤ r a) (hr1 : ∀ a, r a ≤ rPlus) :
    law A (accepted r rPlus) = ENNReal.ofReal ((∑ a, r a) / proposalIntensity A rPlus) := by
  simpa using accepted_mass_ofReal r rPlus hplus hr0 hr1 (fun _ : A => ()) Set.univ MeasurableSet.univ

variable [Fintype D] [Nonempty D] [DecidableEq D] [MeasurableSingletonClass D]

theorem jumpRow_event (system : RateSystem D) (state : D) (hactive : ¬ system.stopped state) (U : Set D) :
    (system.jumpRow state).toMeasure U =
      ENNReal.ofReal ((∑ next, if next ∈ U then system.rate state next else 0) / system.exitIntensity state) := by
  have hRate := system.exitIntensity_positive hactive
  have hnonneg (next : D) : 0 ≤ (if next ∈ U then system.rate state next else 0) := by
    by_cases h : next ∈ U
    · simpa [h] using system.rate_nonnegative state next
    · simp [h]
  rw [(system.jumpRow state).toMeasure_apply_fintype U]
  simp_rw [Set.indicator_apply, system.jumpRow_apply_of_active hactive]
  rw [Finset.sum_div, ENNReal.ofReal_sum_of_nonneg (fun next _ => div_nonneg (hnonneg next) hRate.le)]
  apply Finset.sum_congr rfl
  intro next _
  by_cases h : next ∈ U <;> simp [h]

theorem pushed_total_eq_exit (system : RateSystem D) (state : D) (r : A → ℝ) (d : A → D)
    (hpush : ∀ next, pushed r d next = system.rate state next) :
    (∑ a, r a) = system.exitIntensity state := by
  calc
    _ = ∑ next, pushed r d next := by simpa using (pushed_sum_on r d Set.univ).symm
    _ = ∑ next, system.rate state next := Finset.sum_congr rfl (fun next _ => hpush next)
    _ = _ := rfl

theorem rateSystem_mark_factor (system : RateSystem D) (state : D) (hactive : ¬ system.stopped state)
    (r : A → ℝ) (rPlus : ℝ) (hplus : 0 < rPlus) (hr0 : ∀ a, 0 ≤ r a) (hr1 : ∀ a, r a ≤ rPlus)
    (d : A → D) (hpush : ∀ next, pushed r d next = system.rate state next) (U : Set D) (hU : MeasurableSet U) :
    law A (accepted r rPlus ∩ destination d ⁻¹' U) =
      ENNReal.ofReal (system.exitIntensity state / proposalIntensity A rPlus) * (system.jumpRow state).toMeasure U := by
  have hΛ := proposalIntensity_positive (A := A) rPlus hplus
  have hRate := system.exitIntensity_positive hactive
  rw [accepted_mass_pushed r rPlus hplus hr0 hr1 d U hU, jumpRow_event system state hactive U]
  simp_rw [hpush]
  rw [← ENNReal.ofReal_mul (div_nonneg hRate.le hΛ.le)]
  congr 1
  field_simp [ne_of_gt hRate, ne_of_gt hΛ] <;> ring

theorem rateSystem_mark_data (system : RateSystem D) (state : D) (hactive : ¬ system.stopped state)
    (r : A → ℝ) (rPlus : ℝ) (hplus : 0 < rPlus) (hr0 : ∀ a, 0 ≤ r a) (hr1 : ∀ a, r a ≤ rPlus)
    (d : A → D) (hpush : ∀ next, pushed r d next = system.rate state next) :
    ∃ q : ℝ≥0, q ≤ 1 ∧ law A ((accepted r rPlus)ᶜ) = (q : ℝ≥0∞) ∧
      proposalIntensity A rPlus * (1 - (q : ℝ)) = system.exitIntensity state ∧
      law A (accepted r rPlus) = ENNReal.ofReal (system.exitIntensity state / proposalIntensity A rPlus) ∧
      0 < law A (accepted r rPlus) := by
  have hΛ := proposalIntensity_positive (A := A) rPlus hplus
  have hRate := system.exitIntensity_positive hactive
  have hsum := pushed_total_eq_exit system state r d hpush
  have htotal : law A (accepted r rPlus) =
      ENNReal.ofReal (system.exitIntensity state / proposalIntensity A rPlus) := by
    rw [accepted_total_mass r rPlus hplus hr0 hr1, hsum]
  let fraction : ℝ≥0 := ⟨system.exitIntensity state / proposalIntensity A rPlus, div_nonneg hRate.le hΛ.le⟩
  have hf1 : fraction ≤ 1 := by
    change system.exitIntensity state / proposalIntensity A rPlus ≤ 1
    apply (div_le_one hΛ).mpr
    rw [← hsum]
    calc
      (∑ a, r a) ≤ ∑ _ : A, rPlus := Finset.sum_le_sum (fun a _ => hr1 a)
      _ = proposalIntensity A rPlus := by simp [proposalIntensity]
  have hmass : law A (accepted r rPlus) = (fraction : ℝ≥0∞) := by
    rw [htotal]
    change ENNReal.ofReal (fraction : ℝ) = (fraction : ℝ≥0∞)
    simp
  let q : ℝ≥0 := 1 - fraction
  have hqmass : law A ((accepted r rPlus)ᶜ) = (q : ℝ≥0∞) := by
    rw [prob_compl_eq_one_sub (measurable_accepted r rPlus), hmass]
    simp [q, ENNReal.coe_sub]
  have hqcoe : (q : ℝ) = 1 - (fraction : ℝ) := NNReal.coe_sub hf1
  refine ⟨q, tsub_le_self, hqmass, ?_, htotal, ?_⟩
  · calc
      proposalIntensity A rPlus * (1 - (q : ℝ)) = proposalIntensity A rPlus * (fraction : ℝ) := by rw [hqcoe]; ring
      _ = system.exitIntensity state := by
        change proposalIntensity A rPlus * (system.exitIntensity state / proposalIntensity A rPlus) = _
        field_simp [ne_of_gt hΛ]
  · rw [htotal, ENNReal.ofReal_pos]
    exact div_pos hRate hΛ

end FiniteAddressThinning

/-! ## Iterating operational fresh blocks while retaining all previous outputs -/

namespace FiniteConsumption

open FiniteRecordBudgetAdaptiveProcess FiniteOscillatorFluctuationTheorem
open FinitePushedRateJumpProcessClock Classical

theorem freshBlock_lift {A B Ω : Type*}
    [MeasurableSpace A] [MeasurableSpace B] [MeasurableSpace Ω]
    (μ : Measure A) (P : Measure Ω) [IsProbabilityMeasure μ] [IsProbabilityMeasure P]
    (K : Kernel A B) [IsMarkovKernel K]
    (F : A × Ω → B × Ω) (hF : Measurable F)
    (hblock : ∀ᵐ a ∂μ, P.map (fun w => F (a,w)) = (K a).prod P) :
    (μ.prod P).map (fun z => ((z.1,(F z).1),(F z).2)) = (μ ⊗ₘ K).prod P := by
  have hG : Measurable (fun z : A × Ω => ((z.1,(F z).1),(F z).2)) :=
    (measurable_fst.prodMk hF.fst).prodMk hF.snd
  apply Measure.ext_prod
  intro C D hC hD
  rw [Measure.map_apply hG (hC.prod hD), Measure.prod_apply ((hC.prod hD).preimage hG),
    Measure.prod_prod, Measure.compProd_apply hC]
  calc
    _ = ∫⁻ a, K a ((Prod.mk a) ⁻¹' C) * P D ∂μ := by
      apply lintegral_congr_ae
      filter_upwards [hblock] with a ha
      have hFa : Measurable (fun w => F (a,w)) := hF.comp (measurable_const.prodMk measurable_id)
      have hCa : MeasurableSet ((Prod.mk a) ⁻¹' C) := hC.preimage measurable_prodMk_left
      change P ((fun w => F (a,w)) ⁻¹' (((Prod.mk a) ⁻¹' C) ×ˢ D)) = _
      rw [← Measure.map_apply hFa (hCa.prod hD), ha, Measure.prod_prod]
    _ = _ := lintegral_mul_const' (P D) _ (measure_ne_top P D)

theorem pmf_compProd_map {A B C : Type*} [MeasurableSpace A] [MeasurableSpace B]
    [MeasurableSpace C] [Countable A] [MeasurableSingletonClass A]
    (p : PMF A) (row : A → PMF B) (K : Kernel A B) [IsMarkovKernel K]
    (hK : ∀ a, K a = (row a).toMeasure) (f : A × B → C) (hf : Measurable f) :
    (p.toMeasure ⊗ₘ K).map f =
      (p.bind (fun a => (row a).map (fun b => f (a,b)))).toMeasure := by
  ext S hS
  rw [Measure.map_apply hf hS, Measure.compProd_apply (hS.preimage hf),
    lintegral_countable', PMF.toMeasure_bind_apply _ _ _ hS]
  apply tsum_congr
  intro a
  rw [PMF.toMeasure_apply_singleton p a (measurableSet_singleton a), hK a,
    PMF.toMeasure_map_apply (fun b => f (a,b)) (row a) S
      (by fun_prop) hS]
  exact mul_comm _ _

theorem compProd_independent_seed_shuffle {A B U V : Type*}
    [MeasurableSpace A] [MeasurableSpace B] [MeasurableSpace U] [MeasurableSpace V]
    (μ : Measure A) (ν : Measure U) (ρ : Measure V)
    [IsProbabilityMeasure μ] [IsProbabilityMeasure ν] [IsProbabilityMeasure ρ]
    (K : Kernel A B) [IsMarkovKernel K]
    (T : Kernel (A × U) (B × V)) [IsMarkovKernel T]
    (hT : ∀ a u, T (a,u) = (K a).prod ρ) :
    ((μ.prod ν) ⊗ₘ T).map (fun z => ((z.1.1,z.2.1),(z.1.2,z.2.2))) =
      (μ ⊗ₘ K).prod (ν.prod ρ) := by
  have hshuffle : Measurable (fun z : (A×U)×(B×V) => ((z.1.1,z.2.1),(z.1.2,z.2.2))) := by fun_prop
  apply Measure.ext_prod
  intro C D hC hD
  rw [Measure.map_apply hshuffle (hC.prod hD), Measure.compProd_apply ((hC.prod hD).preimage hshuffle),
    Measure.prod_prod, Measure.compProd_apply hC, Measure.prod_apply hD]
  calc
    _ = ∫⁻ z : A×U, K z.1 ((Prod.mk z.1) ⁻¹' C) * ρ ((Prod.mk z.2) ⁻¹' D) ∂μ.prod ν := by
      apply lintegral_congr
      intro z
      rw [hT z.1 z.2]
      change (K z.1).prod ρ (((Prod.mk z.1) ⁻¹' C) ×ˢ ((Prod.mk z.2) ⁻¹' D)) = _
      exact Measure.prod_prod _ _
    _ = _ := lintegral_prod_mul (Kernel.measurable_kernel_prodMk_left hC).aemeasurable
      (measurable_measure_prodMk_left hD).aemeasurable

variable {State Ω : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State] [MeasurableSpace Ω]

abbrev History (State : Type*) (n : ℕ) := FinitePath State n × (Fin n → ℝ)

def seedSnoc {n : ℕ} (z : (Fin n → ℝ) × ℝ) : Fin (n+1) → ℝ := Fin.lastCases z.2 z.1

theorem measurable_seedSnoc (n : ℕ) : Measurable (seedSnoc (n := n)) := by
  apply measurable_pi_lambda
  intro i
  refine Fin.lastCases ?_ (fun j => ?_) i
  · simpa [seedSnoc] using (measurable_snd : Measurable (fun z : (Fin n → ℝ) × ℝ => z.2))
  · simp only [seedSnoc, Fin.lastCases_castSucc]
    fun_prop

def extendHistory (n : ℕ) (z : History State n × (State × ℝ)) : History State (n+1) :=
  (snocPath z.1.1 z.2.1, seedSnoc (z.1.2,z.2.2))

theorem measurable_extendHistory (n : ℕ) : Measurable (extendHistory (State := State) n) := by
  have hs : Measurable (fun z : FinitePath State n × State => snocPath z.1 z.2) := measurable_of_countable _
  exact (hs.comp (measurable_fst.fst.prodMk measurable_snd.fst)).prodMk
    ((measurable_seedSnoc n).comp (measurable_fst.snd.prodMk measurable_snd.snd))

def historyStep (consume : State × Ω → (State × ℝ) × Ω) (n : ℕ)
    (z : History State n × Ω) : History State (n+1) × Ω :=
  let out := consume (terminalState z.1.1,z.2)
  (extendHistory n (z.1,out.1),out.2)

def historyStream (consume : State × Ω → (State × ℝ) × Ω) (initial : State) :
    (n : ℕ) → Ω → History State n × Ω
  | 0, ω => (((fun _ => initial),(fun i => Fin.elim0 i)),ω)
  | n+1, ω => historyStep consume n (historyStream consume initial n ω)

theorem measurable_historyStep (consume : State × Ω → (State × ℝ) × Ω)
    (hc : Measurable consume) (n : ℕ) : Measurable (historyStep consume n) := by
  have ht : Measurable (fun z : History State n × Ω => terminalState z.1.1) :=
    (measurable_of_countable (terminalState : FinitePath State n → State)).comp measurable_fst.fst
  have ho := hc.comp (ht.prodMk measurable_snd)
  exact ((measurable_extendHistory n).comp (measurable_fst.prodMk ho.fst)).prodMk ho.snd

theorem measurable_historyStream (consume : State × Ω → (State × ℝ) × Ω)
    (hc : Measurable consume) (initial : State) (n : ℕ) : Measurable (historyStream consume initial n) := by
  induction n with
  | zero => exact measurable_const.prodMk measurable_id
  | succ n ih => exact (measurable_historyStep consume hc n).comp ih

theorem historyStream_good (consume : State × Ω → (State × ℝ) × Ω) (G : State → Prop)
    (initial : State) (hinit : G initial)
    (hpres : ∀ state ω, G state → G (consume (state,ω)).1.1) (n : ℕ) (ω : Ω) :
    G (terminalState (historyStream consume initial n ω).1.1) := by
  induction n with
  | zero => exact hinit
  | succ n ih =>
    simpa only [historyStream, historyStep, extendHistory, terminalState_snocPath] using
      hpres (terminalState (historyStream consume initial n ω).1.1) (historyStream consume initial n ω).2 ih

theorem seedSnoc_law (ρ : Measure ℝ) [IsProbabilityMeasure ρ] (n : ℕ) :
    ((Measure.pi (fun _ : Fin n => ρ)).prod ρ).map (seedSnoc (n := n)) =
      Measure.pi (fun _ : Fin (n+1) => ρ) := by
  symm
  apply Measure.pi_eq
  intro sets hsets
  rw [Measure.map_apply (measurable_seedSnoc n) (MeasurableSet.univ_pi hsets)]
  have he : seedSnoc ⁻¹' (Set.univ.pi sets) =
      (Set.univ.pi (fun i : Fin n => sets i.castSucc)) ×ˢ sets (Fin.last n) := by
    ext z
    simp only [Set.mem_preimage, Set.mem_pi, Set.mem_univ, forall_const, Set.mem_prod]
    constructor
    · intro h
      exact ⟨fun i => by simpa [seedSnoc] using h i.castSucc,
        by simpa [seedSnoc] using h (Fin.last n)⟩
    · rintro ⟨hp, hl⟩ i
      refine Fin.lastCases ?_ (fun j => ?_) i
      · simpa [seedSnoc] using hl
      · simpa [seedSnoc] using hp j
  rw [he, Measure.prod_prod, Measure.pi_pi, Fin.prod_univ_castSucc]

def pathKernel (row : State → PMF State) (n : ℕ) : Kernel (FinitePath State n) State :=
  Kernel.ofFunOfCountable fun path => (row (terminalState path)).toMeasure

instance pathKernel_markov (row : State → PMF State) (n : ℕ) : IsMarkovKernel (pathKernel row n) := by
  constructor
  intro path
  change IsProbabilityMeasure (row (terminalState path)).toMeasure
  infer_instance

def historyKernel (row : State → PMF State) (ρ : Measure ℝ) (n : ℕ) :
    Kernel (History State n) (State × ℝ) :=
  ((pathKernel row n).comap Prod.fst measurable_fst).prod (Kernel.const (History State n) ρ)

instance historyKernel_markov (row : State → PMF State) (ρ : Measure ℝ)
    [IsProbabilityMeasure ρ] (n : ℕ) : IsMarkovKernel (historyKernel row ρ n) := by
  unfold historyKernel
  infer_instance

theorem historyKernel_apply (row : State → PMF State) (ρ : Measure ℝ)
    [IsProbabilityMeasure ρ] (n : ℕ) (h : History State n) :
    historyKernel row ρ n h = (row (terminalState h.1)).toMeasure.prod ρ := by
  unfold historyKernel
  rw [Kernel.prod_apply]
  rfl

def historyLaw (row : State → PMF State) (initial : State) (ρ : Measure ℝ) (n : ℕ) :
    Measure (History State n) :=
  (finitePathPMF row initial n).toMeasure.prod (Measure.pi (fun _ : Fin n => ρ))

instance historyLaw_probability (row : State → PMF State) (initial : State) (ρ : Measure ℝ)
    [IsProbabilityMeasure ρ] (n : ℕ) : IsProbabilityMeasure (historyLaw row initial ρ n) := by
  unfold historyLaw
  infer_instance

theorem historyLaw_step (row : State → PMF State) (initial : State) (ρ : Measure ℝ)
    [IsProbabilityMeasure ρ] (n : ℕ) :
    (historyLaw row initial ρ n ⊗ₘ historyKernel row ρ n).map (extendHistory n) =
      historyLaw row initial ρ (n+1) := by
  have hs : Measurable (fun z : FinitePath State n × State => snocPath z.1 z.2) := measurable_of_countable _
  have hp : ((finitePathPMF row initial n).toMeasure ⊗ₘ pathKernel row n).map
      (fun z => snocPath z.1 z.2) = (finitePathPMF row initial (n+1)).toMeasure :=
    pmf_compProd_map (finitePathPMF row initial n) (fun path => row (terminalState path))
      (pathKernel row n) (fun _ => rfl) (fun z => snocPath z.1 z.2) hs
  let shuffle : (History State n × (State × ℝ)) →
      (FinitePath State n × State) × ((Fin n → ℝ) × ℝ) :=
    fun z => ((z.1.1,z.2.1),(z.1.2,z.2.2))
  have hm : Measurable shuffle := by fun_prop
  have hshuffle := compProd_independent_seed_shuffle
    (finitePathPMF row initial n).toMeasure (Measure.pi (fun _ : Fin n => ρ)) ρ
    (pathKernel row n) (historyKernel row ρ n) (fun path seeds => historyKernel_apply row ρ n (path,seeds))
  calc
    _ = ((historyLaw row initial ρ n ⊗ₘ historyKernel row ρ n).map shuffle).map
        (Prod.map (fun z => snocPath z.1 z.2) (seedSnoc (n := n))) := by
      rw [Measure.map_map (hs.prodMap (measurable_seedSnoc n)) hm]
      rfl
    _ = (((finitePathPMF row initial n).toMeasure ⊗ₘ pathKernel row n).prod
        ((Measure.pi (fun _ : Fin n => ρ)).prod ρ)).map
        (Prod.map (fun z => snocPath z.1 z.2) (seedSnoc (n := n))) := by
      congr 1
    _ = historyLaw row initial ρ (n+1) := by
      rw [← Measure.map_prod_map _ _ hs (measurable_seedSnoc n), hp, seedSnoc_law]
      rfl

theorem historyStream_law (P : Measure Ω) [IsProbabilityMeasure P]
    (ρ : Measure ℝ) [IsProbabilityMeasure ρ] (row : State → PMF State)
    (consume : State × Ω → (State × ℝ) × Ω) (hc : Measurable consume)
    (G : State → Prop) (initial : State) (hinit : G initial)
    (hpres : ∀ state ω, G state → G (consume (state,ω)).1.1)
    (hblock : ∀ state, G state → P.map (fun ω => consume (state,ω)) =
      ((row state).toMeasure.prod ρ).prod P) (n : ℕ) :
    P.map (historyStream consume initial n) = (historyLaw row initial ρ n).prod P := by
  induction n with
  | zero =>
    have hzero : historyLaw row initial ρ 0 =
        Measure.dirac (((fun _ => initial),(fun i => Fin.elim0 i)) : History State 0) := by
      rw [historyLaw, finitePathPMF, PMF.toMeasure_pure,
        Measure.pi_of_empty (fun _ : Fin 0 => ρ) (fun i => Fin.elim0 i), Measure.dirac_prod_dirac]
    rw [hzero, Measure.dirac_prod]
    rfl
  | succ n ih =>
    have hprev := measurable_historyStream consume hc initial n
    have hproj : P.map (fun ω => (historyStream consume initial n ω).1) = historyLaw row initial ρ n := by
      change P.map (Prod.fst ∘ historyStream consume initial n) = _
      rw [← Measure.map_map measurable_fst hprev, ih, Measure.map_fst_prod, measure_univ, one_smul]
    have hgm : MeasurableSet {h : History State n | G (terminalState h.1)} :=
      (Set.toFinite {state : State | G state}).measurableSet.preimage
        ((measurable_of_countable (terminalState : FinitePath State n → State)).comp measurable_fst)
    have hgood : ∀ᵐ h ∂historyLaw row initial ρ n, G (terminalState h.1) := by
      rw [← hproj]
      apply (ae_map_iff hprev.fst.aemeasurable hgm).mpr
      exact Filter.Eventually.of_forall (historyStream_good consume G initial hinit hpres n)
    let F : History State n × Ω → (State × ℝ) × Ω := fun z => consume (terminalState z.1.1,z.2)
    have hF : Measurable F := hc.comp
      (((measurable_of_countable (terminalState : FinitePath State n → State)).comp
        measurable_fst.fst).prodMk measurable_snd)
    have hFb : ∀ᵐ h ∂historyLaw row initial ρ n,
        P.map (fun ω => F (h,ω)) = (historyKernel row ρ n h).prod P := by
      filter_upwards [hgood] with h hg
      rw [historyKernel_apply]
      exact hblock (terminalState h.1) hg
    have hfresh := freshBlock_lift (historyLaw row initial ρ n) P (historyKernel row ρ n) F hF hFb
    have hcapture : Measurable (fun z : History State n × Ω => ((z.1,(F z).1),(F z).2)) :=
      (measurable_fst.prodMk hF.fst).prodMk hF.snd
    have hstep : ((historyLaw row initial ρ n).prod P).map (historyStep consume n) =
        (historyLaw row initial ρ (n+1)).prod P := by
      calc
        _ = (((historyLaw row initial ρ n).prod P).map
            (fun z => ((z.1,(F z).1),(F z).2))).map (Prod.map (extendHistory n) id) := by
          rw [Measure.map_map ((measurable_extendHistory n).prodMap measurable_id) hcapture]
          rfl
        _ = ((historyLaw row initial ρ n ⊗ₘ historyKernel row ρ n).prod P).map
              (Prod.map (extendHistory n) id) := by rw [hfresh]
        _ = ((historyLaw row initial ρ n ⊗ₘ historyKernel row ρ n).map (extendHistory n)).prod P := by
          rw [← Measure.map_prod_map _ P (measurable_extendHistory n) measurable_id, Measure.map_id]
        _ = (historyLaw row initial ρ (n+1)).prod P := by rw [historyLaw_step]
    change P.map (historyStep consume n ∘ historyStream consume initial n) = _
    rw [← Measure.map_map (measurable_historyStep consume hc n) hprev, ih, hstep]

theorem historyStream_state_coherent (consume : State × Ω → (State × ℝ) × Ω)
    (initial : State) (ω : Ω) : ∀ n (i : Fin (n+1)),
    (historyStream consume initial n ω).1.1 i =
      terminalState (historyStream consume initial i.val ω).1.1 := by
  intro n
  induction n with
  | zero =>
    intro i
    have hi : i = Fin.last 0 := Fin.ext (by have := i.isLt; omega)
    subst i
    rfl
  | succ n ih =>
    intro i
    refine Fin.lastCases ?_ (fun j => ?_) i
    · rfl
    · simpa only [historyStream, historyStep, extendHistory, snocPath_castSucc, Fin.val_castSucc] using ih j

theorem historyStream_seed_coherent (consume : State × Ω → (State × ℝ) × Ω)
    (initial : State) (ω : Ω) : ∀ n (i : Fin n),
    (historyStream consume initial n ω).1.2 i =
      (historyStream consume initial (i.val+1) ω).1.2 (Fin.last i.val) := by
  intro n
  induction n with
  | zero => intro i; exact Fin.elim0 i
  | succ n ih =>
    intro i
    refine Fin.lastCases ?_ (fun j => ?_) i
    · rfl
    · simpa only [historyStream, historyStep, extendHistory, seedSnoc,
        Fin.lastCases_castSucc, Fin.val_castSucc] using ih j

def sequence (consume : State × Ω → (State × ℝ) × Ω) (initial : State) (ω : Ω) :
    SeededJumpSample State :=
  (fun n => terminalState (historyStream consume initial n ω).1.1,
   fun n => (historyStream consume initial (n+1) ω).1.2 (Fin.last n))

theorem measurable_sequence (consume : State × Ω → (State × ℝ) × Ω)
    (hc : Measurable consume) (initial : State) : Measurable (sequence consume initial) := by
  apply Measurable.prodMk
  · apply measurable_pi_lambda
    intro n
    exact (measurable_pi_apply (Fin.last n)).comp (measurable_historyStream consume hc initial n).fst.fst
  · apply measurable_pi_lambda
    intro n
    exact (measurable_pi_apply (Fin.last n)).comp (measurable_historyStream consume hc initial (n+1)).fst.snd

def seededPrefix (n : ℕ) (sample : SeededJumpSample State) : History State n :=
  (FinitePushedRateJumpProcessClock.finiteSkeletonPrefix n sample.1, iidPrefix n sample.2)

theorem measurable_seededPrefix (n : ℕ) : Measurable (seededPrefix (State := State) n) :=
  ((FinitePushedRateJumpProcessClock.measurable_finiteSkeletonPrefix n).comp measurable_fst).prodMk
    ((measurable_iidPrefix n).comp measurable_snd)

theorem seededPrefix_sequence (consume : State × Ω → (State × ℝ) × Ω)
    (initial : State) (ω : Ω) (n : ℕ) :
    seededPrefix n (sequence consume initial ω) = (historyStream consume initial n ω).1 := by
  apply Prod.ext
  · funext i
    exact (historyStream_state_coherent consume initial ω n i).symm
  · funext i
    exact (historyStream_seed_coherent consume initial ω n i).symm

theorem sequence_prefix_law (P : Measure Ω) [IsProbabilityMeasure P]
    (ρ : Measure ℝ) [IsProbabilityMeasure ρ] (row : State → PMF State)
    (consume : State × Ω → (State × ℝ) × Ω) (hc : Measurable consume)
    (initial : State) (n : ℕ)
    (hn : P.map (historyStream consume initial n) = (historyLaw row initial ρ n).prod P) :
    (P.map (sequence consume initial)).map (seededPrefix n) = historyLaw row initial ρ n := by
  rw [Measure.map_map (measurable_seededPrefix n) (measurable_sequence consume hc initial)]
  have he : seededPrefix n ∘ sequence consume initial = fun ω => (historyStream consume initial n ω).1 := by
    funext ω
    exact seededPrefix_sequence consume initial ω n
  rw [he]
  change P.map (Prod.fst ∘ historyStream consume initial n) = _
  rw [← Measure.map_map measurable_fst (measurable_historyStream consume hc initial n), hn]
  simp

theorem old_seededPrefix_law (system : FinitePushedRateJumpProcess.RateSystem State)
    (initial : State) (n : ℕ) :
    (seededJumpMeasure system initial).map (seededPrefix n) =
      historyLaw system.jumpRow initial (expMeasure 1) n := by
  letI : IsProbabilityMeasure (expMeasure 1) := isProbabilityMeasure_expMeasure zero_lt_one
  have hseed : seedSequenceMeasure.map (iidPrefix n) = Measure.pi (fun _ : Fin n => expMeasure 1) :=
    iidLaw_map_prefix (expMeasure 1) n
  change ((skeletonMeasure system initial).prod seedSequenceMeasure).map
    (Prod.map (FinitePushedRateJumpProcessClock.finiteSkeletonPrefix n) (iidPrefix n)) = _
  rw [← Measure.map_prod_map _ _ (FinitePushedRateJumpProcessClock.measurable_finiteSkeletonPrefix n) (measurable_iidPrefix n),
    skeletonMeasure_map_finiteSkeletonPrefix, hseed]
  rfl

theorem measure_eq_of_initialRestrictions {X : ℕ → Type*} [∀ n, MeasurableSpace (X n)]
    (μ ν : Measure (∀ n, X n)) [IsFiniteMeasure μ]
    (h : ∀ n, μ.map (Preorder.frestrictLe n) = ν.map (Preorder.frestrictLe n)) : μ = ν := by
  let P (I : Finset ℕ) := μ.map I.restrict
  have hμ : IsProjectiveLimit μ P := fun _ => rfl
  have hν : IsProjectiveLimit ν P := by
    intro I
    have hI := I.subset_Iic_sup_id
    let f := Finset.restrict₂ (π := X) hI
    let g := Preorder.frestrictLe (π := X) (I.sup id)
    change ν.map I.restrict = μ.map I.restrict
    calc
      ν.map I.restrict = (ν.map g).map f := by
        rw [Measure.map_map (by fun_prop) (by fun_prop)]
        rfl
      _ = (μ.map g).map f := congrArg (fun ρ => ρ.map f) (h (I.sup id)).symm
      _ = μ.map I.restrict := by
        rw [Measure.map_map (by fun_prop) (by fun_prop)]
        rfl
  exact hμ.unique hν

def historyToIicPairs (n : ℕ) (h : History State (n+1)) : (i : Finset.Iic n) → State × ℝ :=
  fun i => (h.1 ⟨i.val, by have hi := Finset.mem_Iic.mp i.property; omega⟩,
    h.2 ⟨i.val, by have hi := Finset.mem_Iic.mp i.property; omega⟩)

theorem measurable_historyToIicPairs (n : ℕ) : Measurable (historyToIicPairs (State := State) n) := by
  apply measurable_pi_lambda
  intro i
  exact ((measurable_pi_apply
    (⟨i.val, by have hi := Finset.mem_Iic.mp i.property; omega⟩ : Fin (n+2))).comp measurable_fst).prodMk
    ((measurable_pi_apply
    (⟨i.val, by have hi := Finset.mem_Iic.mp i.property; omega⟩ : Fin (n+1))).comp measurable_snd)

theorem measure_eq_of_seededPrefixes (μ ν : Measure (SeededJumpSample State)) [IsFiniteMeasure μ]
    (h : ∀ n, μ.map (seededPrefix n) = ν.map (seededPrefix n)) : μ = ν := by
  let zip : SeededJumpSample State ≃ᵐ (ℕ → State × ℝ) :=
    (MeasurableEquiv.arrowProdEquivProdArrow State ℝ ℕ).symm
  apply zip.measurableEmbedding.map_injective
  apply measure_eq_of_initialRestrictions
  intro n
  have he : Preorder.frestrictLe n ∘ zip = historyToIicPairs n ∘ seededPrefix (n+1) := by
    funext sample i
    rfl
  rw [Measure.map_map (by fun_prop) zip.measurable,
    Measure.map_map (by fun_prop) zip.measurable, he,
    ← Measure.map_map (measurable_historyToIicPairs n) (measurable_seededPrefix (n+1)),
    ← Measure.map_map (measurable_historyToIicPairs n) (measurable_seededPrefix (n+1)), h (n+1)]

/-- All finite consumed histories identify the entire original seeded jump law. -/
theorem sequence_law (P : Measure Ω) [IsProbabilityMeasure P]
    (system : FinitePushedRateJumpProcess.RateSystem State)
    (consume : State × Ω → (State × ℝ) × Ω) (hc : Measurable consume)
    (G : State → Prop) (initial : State) (hinit : G initial)
    (hpres : ∀ state ω, G state → G (consume (state,ω)).1.1)
    (hblock : ∀ state, G state → P.map (fun ω => consume (state,ω)) =
      ((system.jumpRow state).toMeasure.prod (expMeasure 1)).prod P) :
    P.map (sequence consume initial) = seededJumpMeasure system initial := by
  letI : IsProbabilityMeasure (expMeasure 1) := isProbabilityMeasure_expMeasure zero_lt_one
  apply measure_eq_of_seededPrefixes
  intro n
  calc
    _ = historyLaw system.jumpRow initial (expMeasure 1) n :=
      sequence_prefix_law P (expMeasure 1) system.jumpRow consume hc initial n
        (historyStream_law P (expMeasure 1) system.jumpRow consume hc G initial hinit hpres hblock n)
    _ = _ := (old_seededPrefix_law system initial n).symm

end FiniteConsumption

theorem iid_head_drop {A : Type*} [MeasurableSpace A] (law : Measure A) [IsProbabilityMeasure law] :
    (iidLaw law).map (fun sample => (sample 0, iidDrop 1 sample)) = law.prod (iidLaw law) := by
  have hi : IndepFun (fun sample : ℕ → A => sample 0) (iidDrop 1) (iidLaw law) := by
    change IndepFun ((fun f => f (0 : Fin 1)) ∘ iidPrefix 1) (id ∘ iidDrop 1) (iidLaw law)
    exact (iidPrefix_indep_iidDrop law 1).comp (measurable_pi_apply (0 : Fin 1)) measurable_id
  rw [hi.map_prod_eq_prod_map_map (measurable_pi_apply 0).aemeasurable
    (measurable_iidDrop 1).aemeasurable, iidLaw_map_drop]
  rw [show (iidLaw law).map (fun sample => sample 0) = law from
    Measure.infinitePi_map_eval (fun _ : ℕ => law) 0]

/-- A stopped physical state is padded with latent seeds, not an Exp(0) holding time. -/
theorem stopped_block_law {S M : Type*} [MeasurableSpace S] [MeasurableSpace M]
    (Λ : ℝ) (hΛ : 0 < Λ) (ν : Measure M) [IsProbabilityMeasure ν] (state : S) :
    (iidLaw ((expMeasure Λ).prod ν)).map
      (fun sample => ((state, Λ * (sample 0).1), iidDrop 1 sample)) =
      ((Measure.dirac state).prod (expMeasure 1)).prod (iidLaw ((expMeasure Λ).prod ν)) := by
  letI : IsProbabilityMeasure (expMeasure Λ) := isProbabilityMeasure_expMeasure hΛ
  letI : IsProbabilityMeasure (expMeasure 1) := isProbabilityMeasure_expMeasure zero_lt_one
  let law := (expMeasure Λ).prod ν
  let P := iidLaw law
  let g : ℝ × M → S × ℝ := fun z => (state, Λ * z.1)
  have hg : Measurable g := measurable_const.prodMk (measurable_const.mul measurable_fst)
  have hscalar : law.map (fun z : ℝ × M => Λ * z.1) = expMeasure 1 := by
    change law.map ((fun t : ℝ => Λ * t) ∘ Prod.fst) = _
    rw [← Measure.map_map (by fun_prop) measurable_fst,
      show law.map Prod.fst = expMeasure Λ by simp [law, Measure.map_fst_prod],
      FirstAccepted.expMeasure_mul Λ hΛ]
  have hgLaw : law.map g = (Measure.dirac state).prod (expMeasure 1) := by
    change law.map (Prod.mk state ∘ (fun z : ℝ × M => Λ * z.1)) = _
    rw [← Measure.map_map (measurable_prodMk_left (x := state))
      (by fun_prop : Measurable (fun z : ℝ × M => Λ * z.1)), hscalar, Measure.dirac_prod]
  calc
    _ = (P.map (fun sample => (sample 0, iidDrop 1 sample))).map (Prod.map g id) := by
      rw [Measure.map_map (hg.prodMap measurable_id) ((measurable_pi_apply 0).prodMk (measurable_iidDrop 1))]
      rfl
    _ = (law.prod P).map (Prod.map g id) := by rw [iid_head_drop]
    _ = _ := by rw [← Measure.map_prod_map law P hg measurable_id, hgLaw, Measure.map_id]

/-! ## Sorting complete time/payload pairs, never times alone -/

open OrderedArrivalFiniteShadow

lemma measurable_payloadSort {P : Type*} [MeasurableSpace P] (n : ℕ) :
    Measurable (fun z : (Fin n → ℝ) × (Fin n → P) => fun i => z.2 (Tuple.sort z.1 i)) := by
  apply measurable_pi_lambda
  intro i A hA
  have hpre : (fun z : (Fin n → ℝ) × (Fin n → P) => z.2 (Tuple.sort z.1 i)) ⁻¹' A =
      ⋃ σ : Equiv.Perm (Fin n),
        ((fun z : (Fin n → ℝ) × (Fin n → P) => z.1) ⁻¹' {t | StableSorts σ t}) ∩
        ((fun z : (Fin n → ℝ) × (Fin n → P) => z.2 (σ i)) ⁻¹' A) := by
    ext z
    simp only [Set.mem_preimage, Set.mem_iUnion, Set.mem_inter_iff, Set.mem_setOf_eq]
    constructor
    · intro hz
      exact ⟨Tuple.sort z.1, (stableSorts_iff_eq_tupleSort _ _).mpr rfl, hz⟩
    · rintro ⟨σ, hσ, hz⟩
      have he : σ = Tuple.sort z.1 := (stableSorts_iff_eq_tupleSort _ _).mp hσ
      simpa only [he] using hz
  rw [hpre]
  exact MeasurableSet.iUnion fun σ => ((measurableSet_stableSorts σ).preimage measurable_fst).inter
    (hA.preimage ((measurable_pi_apply (σ i)).comp measurable_snd))

lemma iidPayload_map_permutation {P : Type*} [MeasurableSpace P]
    (ν : Measure P) [SigmaFinite ν] {n : ℕ} (σ : Equiv.Perm (Fin n)) :
    (Measure.pi (fun _ : Fin n => ν)).map (fun v => fun i => v (σ i)) = Measure.pi (fun _ : Fin n => ν) := by
  have he : (MeasurableEquiv.piCongrLeft (fun _ : Fin n => P) σ.symm :
      (Fin n → P) → (Fin n → P)) = (fun v => fun i => v (σ i)) := by
    funext v i
    simpa only [Equiv.symm_apply_apply] using
      (MeasurableEquiv.piCongrLeft_apply_apply (β := fun _ : Fin n => P) σ.symm v (σ i))
  rw [← he]
  exact (measurePreserving_piCongrLeft (fun _ : Fin n => ν) σ.symm).map_eq

lemma pairedTuple_sort_law {P : Type*} [MeasurableSpace P]
    (μ : Measure ℝ) (ν : Measure P) [SigmaFinite μ] [SigmaFinite ν] (n : ℕ) :
    ((Measure.pi (fun _ : Fin n => μ)).prod (Measure.pi (fun _ : Fin n => ν))).map
      (fun z : (Fin n → ℝ) × (Fin n → P) => (sortedTimes z.1, fun i => z.2 (Tuple.sort z.1 i))) =
      ((Measure.pi (fun _ : Fin n => μ)).map sortedTimes).prod (Measure.pi (fun _ : Fin n => ν)) := by
  have ht : MeasurePreserving (sortedTimes : (Fin n → ℝ) → (Fin n → ℝ))
      (Measure.pi (fun _ : Fin n => μ)) ((Measure.pi (fun _ : Fin n => μ)).map sortedTimes) :=
    ⟨measurable_sortedTimes, rfl⟩
  exact (ht.skew_product (μc := Measure.pi (fun _ : Fin n => ν))
    (μd := Measure.pi (fun _ : Fin n => ν))
    (g := fun (t : Fin n → ℝ) (v : Fin n → P) (i : Fin n) => v (Tuple.sort t i)) (measurable_payloadSort n)
    (ae_of_all _ fun t => iidPayload_map_permutation ν (Tuple.sort t))).map_eq

lemma iidPairedMarks_sort_law {P : Type*} [MeasurableSpace P]
    (μ : Measure ℝ) (ν : Measure P) [SigmaFinite μ] [SigmaFinite ν] (n : ℕ) :
    (Measure.pi (fun _ : Fin n => μ.prod ν)).map
      (fun z : Fin n → ℝ × P => (sortedTimes (fun i => (z i).1),
        fun i => (z (Tuple.sort (fun j => (z j).1) i)).2)) =
      ((Measure.pi (fun _ : Fin n => μ)).map sortedTimes).prod (Measure.pi (fun _ : Fin n => ν)) := by
  have hs : MeasurePreserving
      (fun z : (Fin n → ℝ) × (Fin n → P) => (sortedTimes z.1, fun i => z.2 (Tuple.sort z.1 i)))
      ((Measure.pi (fun _ : Fin n => μ)).prod (Measure.pi (fun _ : Fin n => ν)))
      (((Measure.pi (fun _ : Fin n => μ)).map sortedTimes).prod (Measure.pi (fun _ : Fin n => ν))) :=
    ⟨(measurable_sortedTimes.comp measurable_fst).prodMk (measurable_payloadSort n), pairedTuple_sort_law μ ν n⟩
  exact (hs.comp (measurePreserving_arrowProdEquivProdArrow ℝ P (Fin n) (fun _ => μ) (fun _ => ν))).map_eq

lemma splitLabelLists_perm {n : ℕ} (A : Finset (Fin n)) :
    (List.ofFn (fun i => (leftLabelEnum A i).val) ++ List.ofFn (fun i => (rightLabelEnum A i).val)).Perm
      (List.ofFn (fun i : Fin n => i)) := by
  have hlmem (a : Fin n) : a ∈ List.ofFn (fun i => (leftLabelEnum A i).val) ↔ a ∈ A := by
    rw [List.mem_ofFn]
    constructor
    · rintro ⟨i, rfl⟩; exact (leftLabelEnum A i).property
    · intro ha
      exact ⟨(leftLabelEnum A).symm ⟨a,ha⟩, congrArg Subtype.val ((leftLabelEnum A).apply_symm_apply ⟨a,ha⟩)⟩
  have hrmem (a : Fin n) : a ∈ List.ofFn (fun i => (rightLabelEnum A i).val) ↔ a ∉ A := by
    rw [List.mem_ofFn]
    constructor
    · rintro ⟨i, rfl⟩; exact (rightLabelEnum A i).property
    · intro ha
      exact ⟨(rightLabelEnum A).symm ⟨a,ha⟩, congrArg Subtype.val ((rightLabelEnum A).apply_symm_apply ⟨a,ha⟩)⟩
  have hlnd : (List.ofFn (fun i => (leftLabelEnum A i).val)).Nodup :=
    List.nodup_ofFn.mpr (Subtype.val_injective.comp (leftLabelEnum A).injective)
  have hrnd : (List.ofFn (fun i => (rightLabelEnum A i).val)).Nodup :=
    List.nodup_ofFn.mpr (Subtype.val_injective.comp (rightLabelEnum A).injective)
  have hand : (List.ofFn (fun i => (leftLabelEnum A i).val) ++ List.ofFn (fun i => (rightLabelEnum A i).val)).Nodup := by
    apply List.nodup_append.mpr
    refine ⟨hlnd,hrnd,?_⟩
    intro a ha b hb hab
    exact (hrmem b).mp hb (hab ▸ (hlmem a).mp ha)
  apply (List.perm_ext_iff_of_nodup hand (List.nodup_ofFn.mpr Function.injective_id)).mpr
  intro a
  simp [List.mem_append, hlmem, hrmem, List.mem_ofFn]
  exact Classical.em _

lemma splitPatternWords_lists_perm {M : Type*} [MeasurableSpace M] {n : ℕ}
    (A : Finset (Fin n)) (z : Fin n → M) :
    (List.ofFn (splitPatternWords A z).1.2 ++ List.ofFn (splitPatternWords A z).2.2).Perm (List.ofFn z) := by
  change (List.ofFn (fun i => z (leftLabelEnum A i).val) ++ List.ofFn (fun i => z (rightLabelEnum A i).val)).Perm _
  simpa only [List.map_append, List.map_ofFn, Function.comp_def] using (splitLabelLists_perm A).map z

lemma splitWord_lists_perm {M : Type*} [MeasurableSpace M] (R : Set M) (w : WordSigma M) :
    (List.ofFn (splitWord R w).1.2 ++ List.ofFn (splitWord R w).2.2).Perm (List.ofFn w.2) := by
  classical
  exact splitPatternWords_lists_perm (Finset.univ.filter (fun i => w.2 i ∈ R)) w.2

lemma chronologicalLists_eq {M : Type*} (key : M → ℝ) (base left right : List M)
    (hu : Set.InjOn key {x | x ∈ base}) (hl : left.Perm base) (hr : right.Perm base)
    (hls : left.Pairwise (fun a b => key a ≤ key b)) (hrs : right.Pairwise (fun a b => key a ≤ key b)) : left = right := by
  exact List.Perm.eq_of_pairwise
    (fun a b ha hb hab hba => hu (hl.subset ha) (hr.subset hb) (le_antisymm hab hba))
    hls hrs (hl.trans hr.symm)

lemma chronologicalSort_eq_of_perm {M : Type*} (key : M → ℝ) (base other : List M)
    (hp : other.Perm base) (hu : Set.InjOn key {x | x ∈ base}) :
    other.insertionSort (fun a b => key a ≤ key b) = base.insertionSort (fun a b => key a ≤ key b) := by
  let r : M → M → Prop := fun a b => key a ≤ key b
  letI : Std.Total r := ⟨fun a b => le_total (key a) (key b)⟩
  letI : IsTrans M r := ⟨fun _ _ _ hab hbc => le_trans hab hbc⟩
  exact chronologicalLists_eq key base _ _ hu ((List.perm_insertionSort r other).trans hp)
    (List.perm_insertionSort r base) (List.pairwise_insertionSort r other) (List.pairwise_insertionSort r base)

lemma pairedTuple_insertionSort_eq {P : Type*} {n : ℕ} (z : Fin n → ℝ × P)
    (hinj : Function.Injective (fun i => (z i).1)) :
    (List.ofFn z).insertionSort (fun a b => a.1 ≤ b.1) =
      List.ofFn (fun i => z (Tuple.sort (fun j => (z j).1) i)) := by
  let key : ℝ × P → ℝ := Prod.fst
  let r : (ℝ × P) → (ℝ × P) → Prop := fun a b => a.1 ≤ b.1
  letI : Std.Total r := ⟨fun a b => le_total a.1 b.1⟩
  letI : IsTrans (ℝ × P) r := ⟨fun _ _ _ hab hbc => le_trans hab hbc⟩
  have hu : Set.InjOn key {x | x ∈ List.ofFn z} := by
    intro a ha b hb he
    obtain ⟨i,rfl⟩ := List.mem_ofFn.mp ha
    obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hb
    exact congrArg z (hinj he)
  apply chronologicalLists_eq key (List.ofFn z) _ _ hu (List.perm_insertionSort r (List.ofFn z))
    ((Tuple.sort (fun j => (z j).1)).ofFn_comp_perm z) (List.pairwise_insertionSort r (List.ofFn z))
  apply List.pairwise_ofFn.mpr
  intro i j hij
  exact Tuple.monotone_sort (fun j => (z j).1) hij.le
/-! ## Whole-word functoriality and finite actual cell families -/

def mapWord {M N : Type*} (f : M → N) (w : WordSigma M) : WordSigma N := ⟨w.1, fun i => f (w.2 i)⟩

lemma measurable_mapWord {M N : Type*} [MeasurableSpace M] [MeasurableSpace N]
    (f : M → N) (hf : Measurable f) : Measurable (mapWord f) := by
  intro A hA
  apply MeasurableSpace.measurableSet_iInf.mpr
  intro n
  exact hA.preimage ((measurable_wordMk n).comp
    (measurable_pi_lambda _ fun i => hf.comp (measurable_pi_apply i)))

lemma wordLaw_mapWord {M N : Type*} [MeasurableSpace M] [MeasurableSpace N]
    (ν : Measure M) [IsProbabilityMeasure ν] (f : M → N) (hf : Measurable f) (n : ℕ) :
    (wordLaw ν n).map (mapWord f) = wordLaw (ν.map f) n := by
  letI : IsProbabilityMeasure (ν.map f) := Measure.isProbabilityMeasure_map hf.aemeasurable
  have hv : (Measure.pi (fun _ : Fin n => ν)).map (fun v => fun i => f (v i)) =
      Measure.pi (fun _ : Fin n => ν.map f) := Measure.pi_map_pi (fun _ => hf.aemeasurable)
  unfold wordLaw
  rw [Measure.map_map (measurable_mapWord f hf) (measurable_wordMk n)]
  change (Measure.pi (fun _ : Fin n => ν)).map
    ((Sigma.mk (β := fun n : ℕ => Fin n → N) n) ∘ (fun v : Fin n → M => fun i => f (v i))) = _
  rw [← Measure.map_map (measurable_wordMk n)
    (show Measurable (fun v : Fin n → M => fun i => f (v i)) by fun_prop), hv]

lemma poissonWordLaw_mapWord {M N : Type*} [MeasurableSpace M] [MeasurableSpace N]
    (r : ℝ≥0) (ν : Measure M) [IsProbabilityMeasure ν] (f : M → N) (hf : Measurable f) :
    (poissonWordLaw r ν).map (mapWord f) = poissonWordLaw r (ν.map f) := by
  unfold poissonWordLaw
  rw [Measure.map_sum (measurable_mapWord f hf).aemeasurable]
  simp_rw [Measure.map_smul, wordLaw_mapWord ν f hf]

lemma poissonWordLaw_probability {M : Type*} [MeasurableSpace M] (r : ℝ≥0) (ν : Measure M)
    [IsProbabilityMeasure ν] : IsProbabilityMeasure (poissonWordLaw r ν) := by
  rw [← countReservoir_map_word r ν]
  exact Measure.isProbabilityMeasure_map measurable_takeWord.aemeasurable

lemma clockMeasure_map_finiteWords {I : Type*} [Fintype I] (κ δ : ℝ≥0)
    (address : I → Cell) (haddress : Function.Injective address) :
    (clockMeasure κ δ).map (fun sample => fun i : I => takeWord (sample (address i))) =
      Measure.pi (fun _ : I => poissonWordLaw (κ*δ) (markMeasure δ)) := by
  have hc : (clockMeasure κ δ).map (fun sample => fun i : I => sample (address i)) =
      Measure.pi (fun _ : I => cellMeasure κ δ) := by
    change (Measure.infinitePi (fun _ : Cell => cellMeasure κ δ)).map (fun sample => fun i : I => sample (address i)) = _
    rw [Measure.map_infinitePi_infinitePi_of_inj (P := fun _ : Cell => cellMeasure κ δ) haddress]
    exact Measure.infinitePi_eq_pi _
  have hm : Measurable (fun samples : I → CellSample => fun i : I => takeWord (samples i)) :=
    measurable_pi_lambda _ fun i => measurable_takeWord.comp (measurable_pi_apply i)
  have hcell : (cellMeasure κ δ).map (takeWord (M := Mark)) = poissonWordLaw (κ*δ) (markMeasure δ) :=
    countReservoir_map_word (κ*δ) (markMeasure δ)
  letI : IsProbabilityMeasure ((cellMeasure κ δ).map (takeWord (M := Mark))) :=
    Measure.isProbabilityMeasure_map measurable_takeWord.aemeasurable
  change (clockMeasure κ δ).map ((fun samples : I → CellSample => fun i : I => takeWord (samples i)) ∘
    (fun sample => fun i : I => sample (address i))) = _
  rw [← Measure.map_map hm (measurable_pi_lambda _ fun i => measurable_pi_apply (address i)), hc,
    Measure.pi_map_pi (fun _ => measurable_takeWord.aemeasurable)]
  simp_rw [hcell]

@[reducible] def SplitFamily (W : Type*) : ℕ → Type _
  | 0 => W
  | n+1 => W × SplitFamily W n

instance splitFamily_measurableSpace (W : Type*) [MeasurableSpace W] :
    (n : ℕ) → MeasurableSpace (SplitFamily W n)
  | 0 => inferInstanceAs (MeasurableSpace W)
  | n+1 => @Prod.instMeasurableSpace W (SplitFamily W n) inferInstance (splitFamily_measurableSpace W n)

def splitFamilyMap {W : Type*} (cut : ℕ → W → W × W) : (n k : ℕ) → W → SplitFamily W n
  | 0, _ => id
  | n+1, k => fun w => ((cut k w).1, splitFamilyMap cut n (k+1) (cut k w).2)

def splitFamilyLaw {W : Type*} [MeasurableSpace W] (source piece : ℕ → Measure W) :
    (n k : ℕ) → Measure (SplitFamily W n)
  | 0, k => source k
  | n+1, k => (piece k).prod (splitFamilyLaw source piece n (k+1))

lemma measurable_splitFamilyMap {W : Type*} [MeasurableSpace W]
    (cut : ℕ → W → W × W) (hc : ∀ i, Measurable (cut i)) (n k : ℕ) : Measurable (splitFamilyMap cut n k) := by
  induction n generalizing k with
  | zero => exact measurable_id
  | succ n ih => exact (hc k).fst.prodMk ((ih (k+1)).comp (hc k).snd)

lemma splitFamily_map_law {W : Type*} [MeasurableSpace W] (source piece : ℕ → Measure W)
    [∀ i, IsProbabilityMeasure (source i)] [∀ i, IsProbabilityMeasure (piece i)]
    (cut : ℕ → W → W × W) (hc : ∀ i, Measurable (cut i)) (n k : ℕ)
    (hstep : ∀ i, k ≤ i → i < k+n → (source i).map (cut i) = (piece i).prod (source (i+1))) :
    (source k).map (splitFamilyMap cut n k) = splitFamilyLaw source piece n k := by
  induction n generalizing k with
  | zero => simp [splitFamilyMap,splitFamilyLaw]
  | succ n ih =>
    have hnext : ∀ i, k+1 ≤ i → i < k+1+n → (source i).map (cut i) = (piece i).prod (source (i+1)) := by
      intro i hki hin
      exact hstep i (by omega) (by omega)
    have hm := measurable_splitFamilyMap cut hc n (k+1)
    have he : splitFamilyMap cut (n+1) k = (Prod.map id (splitFamilyMap cut n (k+1))) ∘ cut k := rfl
    rw [he, ← Measure.map_map (measurable_id.prodMap hm) (hc k), hstep k le_rfl (by omega),
      ← Measure.map_prod_map _ _ measurable_id hm, Measure.map_id, ih (k+1) hnext]
    rfl

def familyFromTuple {W : Type*} : (n : ℕ) → (Fin (n+1) → W) → SplitFamily W n
  | 0 => fun v => v 0
  | n+1 => fun v => (v 0, familyFromTuple n (fun i => v i.succ))

def familyPiLaw {W : Type*} [MeasurableSpace W] : (n : ℕ) → (Fin (n+1) → Measure W) → Measure (SplitFamily W n)
  | 0, μ => μ 0
  | n+1, μ => (μ 0).prod (familyPiLaw n (fun i => μ i.succ))

lemma measurable_familyFromTuple {W : Type*} [MeasurableSpace W] (n : ℕ) :
    Measurable (familyFromTuple (W := W) n) := by
  induction n with
  | zero => exact measurable_pi_apply 0
  | succ n ih =>
      exact (measurable_pi_apply 0).prodMk
        (ih.comp (measurable_pi_lambda _ fun i => measurable_pi_apply i.succ))

lemma familyFromTuple_map_pi {W : Type*} [MeasurableSpace W] (n : ℕ)
    (μ : Fin (n+1) → Measure W) [∀ i, IsProbabilityMeasure (μ i)] :
    (Measure.pi μ).map (familyFromTuple n) = familyPiLaw n μ := by
  induction n with
  | zero => exact (measurePreserving_eval μ 0).map_eq
  | succ n ih =>
    have hhead : (Measure.pi μ).map (fun v : Fin (n+2) → W => (v 0, fun i : Fin (n+1) => v i.succ)) =
        (μ 0).prod (Measure.pi (fun i : Fin (n+1) => μ i.succ)) :=
      (measurePreserving_piFinSuccAbove μ (0 : Fin (n+2))).map_eq
    have hm := measurable_familyFromTuple (W := W) n
    have he : familyFromTuple (W := W) (n+1) = (Prod.map id (familyFromTuple n)) ∘
        (fun v : Fin (n+2) → W => (v 0, fun i : Fin (n+1) => v i.succ)) := rfl
    rw [he, ← Measure.map_map (measurable_id.prodMap hm)
      (show Measurable (fun v : Fin (n+2) → W => (v 0, fun i : Fin (n+1) => v i.succ)) by fun_prop),
      hhead, ← Measure.map_prod_map _ _ measurable_id hm, Measure.map_id, ih (fun i => μ i.succ)]
    rfl

def flattenWordFamily {M : Type*} : (n : ℕ) → SplitFamily (WordSigma M) n → List M
  | 0 => fun w => List.ofFn w.2
  | n+1 => fun w => List.ofFn w.1.2 ++ flattenWordFamily n w.2

lemma flatten_splitFamily_perm {M : Type*} [MeasurableSpace M] (R : ℕ → Set M)
    (n k : ℕ) (w : WordSigma M) :
    (flattenWordFamily n (splitFamilyMap (fun i => splitWord (R i)) n k w)).Perm (List.ofFn w.2) := by
  induction n generalizing k w with
  | zero => exact List.Perm.refl _
  | succ n ih =>
    exact ((List.Perm.refl _).append (ih (k+1) (splitWord (R k) w).2)).trans (splitWord_lists_perm (R k) w)

section PairStreams
variable {A B : Type*} [MeasurableSpace A] [MeasurableSpace B]

def zipStreams (z : (ℕ → A) × (ℕ → B)) : ℕ → A × B := fun i => (z.1 i,z.2 i)
lemma measurable_zipStreams : Measurable (zipStreams (A := A) (B := B)) :=
  measurable_pi_lambda _ fun i => ((measurable_pi_apply i).comp measurable_fst).prodMk
    ((measurable_pi_apply i).comp measurable_snd)

lemma iidLaw_zipStreams (μ : Measure A) (ν : Measure B) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν] :
    ((iidLaw μ).prod (iidLaw ν)).map zipStreams = iidLaw (μ.prod ν) := by
  have hp : IsProjectiveLimit (((iidLaw μ).prod (iidLaw ν)).map zipStreams)
      (fun I : Finset ℕ => Measure.pi (fun _ : I => μ.prod ν)) := by
    intro I
    let e := MeasurableEquiv.arrowProdEquivProdArrow A B I
    have hI : Measurable (I.restrict : (ℕ → A) → (I → A)) := by fun_prop
    have hJ : Measurable (I.restrict : (ℕ → B) → (I → B)) := by fun_prop
    calc
      _ = (((iidLaw μ).prod (iidLaw ν)).map (Prod.map I.restrict I.restrict)).map e.symm := by
        rw [Measure.map_map (by fun_prop) measurable_zipStreams,
          Measure.map_map e.symm.measurable (hI.prodMap hJ)]
        rfl
      _ = ((Measure.pi (fun _ : I => μ)).prod (Measure.pi (fun _ : I => ν))).map e.symm := by
        rw [← Measure.map_prod_map (iidLaw μ) (iidLaw ν) hI hJ]
        change (((Measure.infinitePi (fun _ : ℕ => μ)).map I.restrict).prod
          ((Measure.infinitePi (fun _ : ℕ => ν)).map I.restrict)).map e.symm = _
        rw [Measure.infinitePi_map_restrict, Measure.infinitePi_map_restrict]
      _ = _ := (MeasurePreserving.symm e
        (measurePreserving_arrowProdEquivProdArrow A B I (fun _ => μ) (fun _ => ν))).map_eq
  exact hp.unique (Measure.isProjectiveLimit_infinitePi (fun _ : ℕ => μ.prod ν))

lemma iidLaw_unzipStreams (μ : Measure A) (ν : Measure B) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν] :
    (iidLaw (μ.prod ν)).map (MeasurableEquiv.arrowProdEquivProdArrow A B ℕ) = (iidLaw μ).prod (iidLaw ν) := by
  rw [← iidLaw_zipStreams μ ν, Measure.map_map (MeasurableEquiv.arrowProdEquivProdArrow A B ℕ).measurable
    measurable_zipStreams]
  change ((iidLaw μ).prod (iidLaw ν)).map id = _
  exact Measure.map_id
end PairStreams

open InfiniteClockedMarkovProcess InfiniteClockedFiniteShadow TimedFiniteWordLaw ClockedOscillatorIncrementBound
section RenewalMarkedWord
variable {M : Type*} [MeasurableSpace M]

def packPairs (n : ℕ) (z : (Fin n → ℝ) × (Fin n → M)) : WordSigma (ℝ × M) := ⟨n, fun i => (z.1 i,z.2 i)⟩
lemma measurable_packPairs (n : ℕ) : Measurable (packPairs (M := M) n) :=
  (measurable_wordMk n).comp (measurable_pi_lambda _ fun i =>
    ((measurable_pi_apply i).comp measurable_fst).prodMk ((measurable_pi_apply i).comp measurable_snd))

def sortedPairedWord (w : WordSigma (ℝ × M)) : WordSigma (ℝ × M) :=
  ⟨w.1, fun i => w.2 (Tuple.sort (fun j => (w.2 j).1) i)⟩
lemma measurable_pairedSortTuple (n : ℕ) : Measurable (fun z : Fin n → ℝ × M =>
    (sortedTimes (fun i => (z i).1), fun i => (z (Tuple.sort (fun j => (z j).1) i)).2)) := by
  exact ((measurable_sortedTimes.comp measurable_fst).prodMk (measurable_payloadSort n)).comp
    (MeasurableEquiv.arrowProdEquivProdArrow ℝ M (Fin n)).measurable

lemma measurable_sortedPairedWord : Measurable (sortedPairedWord (M := M)) := by
  intro S hS
  apply MeasurableSpace.measurableSet_iInf.mpr
  intro n
  exact ((measurable_packPairs n).comp (measurable_pairedSortTuple n)) hS

lemma wordLaw_sortedPairedWord (ν : Measure M) [IsProbabilityMeasure ν] (T : ℝ≥0) (n : ℕ) :
    (wordLaw ((intervalTimeLaw T).prod ν) n).map sortedPairedWord =
      (((fixedCountTimeLaw T n).map sortedTimes).prod (Measure.pi (fun _ : Fin n => ν))).map (packPairs n) := by
  unfold wordLaw
  rw [Measure.map_map measurable_sortedPairedWord (measurable_wordMk n)]
  calc
    _ = ((Measure.pi (fun _ : Fin n => (intervalTimeLaw T).prod ν)).map
        (fun z : Fin n → ℝ × M => (sortedTimes (fun i => (z i).1),
          fun i => (z (Tuple.sort (fun j => (z j).1) i)).2))).map (packPairs n) := by
      rw [Measure.map_map (measurable_packPairs n) (measurable_pairedSortTuple n)]
      rfl
    _ = _ := by rw [iidPairedMarks_sort_law]; rfl

def renewalFiberWord (n : ℕ) (z : (ℕ → ℝ) × (ℕ → M)) : WordSigma (ℝ × M) :=
  packPairs n (arrivalPrefix n z.1,iidPrefix n z.2)
lemma measurable_renewalFiberWord (n : ℕ) : Measurable (renewalFiberWord (M := M) n) :=
  (measurable_packPairs n).comp (((measurable_arrivalPrefix n).comp measurable_fst).prodMk
    ((measurable_iidPrefix n).comp measurable_snd))
def renewalMarkedWord (T : ℝ) (z : (ℕ → ℝ) × (ℕ → M)) : WordSigma (ℝ × M) :=
  renewalFiberWord (elapsedCount z.1 T) z
lemma measurable_renewalMarkedWord (T : ℝ) : Measurable (renewalMarkedWord (M := M) T) := by
  have h : Measurable (fun z : ((ℕ → ℝ) × (ℕ → M)) × ℕ => renewalFiberWord z.2 z.1) :=
    measurable_from_prod_countable_left (fun n => measurable_renewalFiberWord n)
  exact h.comp (measurable_id.prodMk ((InfiniteClockedMarkovProcess.measurable_elapsedCount T).comp measurable_fst))

lemma map_eq_sum_countFibers {Ω X : Type*} [MeasurableSpace Ω] [MeasurableSpace X]
    (P : Measure Ω) (J : Ω → ℕ) (hJ : Measurable J) (f : Ω → X) (hf : Measurable f) :
    P.map f = Measure.sum (fun n => (P.restrict {ω | J ω = n}).map f) := by
  have hm (n : ℕ) : MeasurableSet {ω | J ω = n} := hJ (measurableSet_singleton n)
  have hd : Pairwise (fun n m => Disjoint {ω | J ω = n} {ω | J ω = m}) := by
    intro n m hnm
    exact Set.disjoint_left.mpr (fun ω hn hm => hnm (hn.symm.trans hm))
  have hu : (⋃ n : ℕ, {ω | J ω = n}) = Set.univ := by ext ω; simp
  rw [← Measure.map_sum hf.aemeasurable, ← Measure.restrict_iUnion hd hm, hu, Measure.restrict_univ]

lemma renewalFiber_restricted_law (Λ T : ℝ≥0) (hΛ : 0 < Λ) (ν : Measure M) [IsProbabilityMeasure ν] (n : ℕ) :
    (((waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)).prod (iidLaw ν)).restrict
      {z : (ℕ → ℝ) × (ℕ → M) | elapsedCount z.1 (T : ℝ) = n}).map (renewalFiberWord n) =
      poissonMeasure (Λ*T) {n} • (wordLaw ((intervalTimeLaw T).prod ν) n).map sortedPairedWord := by
  let μ := waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)
  have hcount : μ.restrict {w | elapsedCount w (T : ℝ) = n} = μ.restrict (arrivalIntervalEvent (T : ℝ) n) := by
    apply Measure.restrict_congr_set
    filter_upwards [waitSequence_nonexplosive_ae (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)] with w hw
    exact propext (elapsedCount_eq_iff_mem_arrivalIntervalEvent hw T.coe_nonneg n)
  have hrestrict : (μ.prod (iidLaw ν)).restrict {z : (ℕ → ℝ) × (ℕ → M) | elapsedCount z.1 (T : ℝ) = n} =
      (μ.restrict {w | elapsedCount w (T : ℝ) = n}).prod (iidLaw ν) := by
    rw [Measure.restrict_prod_eq_prod_univ]
    congr 1
    ext z
    simp
  change ((μ.prod (iidLaw ν)).restrict _).map _ = _
  rw [hrestrict,hcount]
  change ((μ.restrict (arrivalIntervalEvent (T : ℝ) n)).prod (iidLaw ν)).map
    (packPairs n ∘ Prod.map (arrivalPrefix n) (iidPrefix n)) = _
  rw [← Measure.map_map (measurable_packPairs n) ((measurable_arrivalPrefix n).prodMap (measurable_iidPrefix n)),
    ← Measure.map_prod_map (μ.restrict (arrivalIntervalEvent (T : ℝ) n)) (iidLaw ν)
      (measurable_arrivalPrefix n) (measurable_iidPrefix n), iidLaw_map_prefix]
  change ((renewalOrderedTimeMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ) (T : ℝ) n).prod
    (Measure.pi (fun _ : Fin n => ν))).map (packPairs n) = _
  rw [OrderedArrivalOrderStatistics.conditionalOrderStatisticsIdentity_all Λ T hΛ n]
  change ((poissonMeasure (Λ*T) {n} • (fixedCountTimeLaw T n).map sortedTimes).prod
    (Measure.pi (fun _ : Fin n => ν))).map (packPairs n) = _
  rw [Measure.prod_smul_left, Measure.map_smul, ← wordLaw_sortedPairedWord ν T n]

lemma renewalMarkedWord_law (Λ T : ℝ≥0) (hΛ : 0 < Λ) (ν : Measure M) [IsProbabilityMeasure ν] :
    ((waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)).prod (iidLaw ν)).map (renewalMarkedWord (T : ℝ)) =
      (poissonWordLaw (Λ*T) ((intervalTimeLaw T).prod ν)).map sortedPairedWord := by
  let P := (waitSequenceMeasure (Λ : ℝ) (NNReal.coe_pos.mpr hΛ)).prod (iidLaw ν)
  let J : ((ℕ → ℝ) × (ℕ → M)) → ℕ := fun z => elapsedCount z.1 (T : ℝ)
  have hJ : Measurable J := (InfiniteClockedMarkovProcess.measurable_elapsedCount (T : ℝ)).comp measurable_fst
  have hfiber (n : ℕ) : (P.restrict {z | J z = n}).map (renewalMarkedWord (T : ℝ)) =
      poissonMeasure (Λ*T) {n} • (wordLaw ((intervalTimeLaw T).prod ν) n).map sortedPairedWord := by
    calc
      _ = (P.restrict {z | J z = n}).map (renewalFiberWord n) := by
        apply Measure.map_congr
        filter_upwards [ae_restrict_mem (hJ (measurableSet_singleton n))] with z hz
        change renewalFiberWord (J z) z = renewalFiberWord n z
        rw [hz]
      _ = _ := renewalFiber_restricted_law Λ T hΛ ν n
  calc
    _ = Measure.sum (fun n => (P.restrict {z | J z = n}).map (renewalMarkedWord (T : ℝ))) :=
      map_eq_sum_countFibers P J hJ _ (measurable_renewalMarkedWord (T : ℝ))
    _ = Measure.sum (fun n => poissonMeasure (Λ*T) {n} •
        (wordLaw ((intervalTimeLaw T).prod ν) n).map sortedPairedWord) := by
      congr 1
      funext n
      exact hfiber n
    _ = _ := by
      rw [poissonWordLaw, Measure.map_sum measurable_sortedPairedWord.aemeasurable]
      simp only [Measure.map_smul]

def streamRenewalMarkedWord (T : ℝ) (sample : ℕ → ℝ × M) : WordSigma (ℝ × M) :=
  renewalMarkedWord T ((MeasurableEquiv.arrowProdEquivProdArrow ℝ M ℕ) sample)
lemma measurable_streamRenewalMarkedWord (T : ℝ) : Measurable (streamRenewalMarkedWord (M := M) T) :=
  (measurable_renewalMarkedWord T).comp (MeasurableEquiv.arrowProdEquivProdArrow ℝ M ℕ).measurable
lemma streamRenewalMarkedWord_law (Λ T : ℝ≥0) (hΛ : 0 < Λ) (ν : Measure M) [IsProbabilityMeasure ν] :
    (iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map (streamRenewalMarkedWord (T : ℝ)) =
      (poissonWordLaw (Λ*T) ((intervalTimeLaw T).prod ν)).map sortedPairedWord := by
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr hΛ)
  change (iidLaw ((expMeasure (Λ : ℝ)).prod ν)).map
    (renewalMarkedWord (T : ℝ) ∘ MeasurableEquiv.arrowProdEquivProdArrow ℝ M ℕ) = _
  rw [← Measure.map_map (measurable_renewalMarkedWord (T : ℝ))
    (MeasurableEquiv.arrowProdEquivProdArrow ℝ M ℕ).measurable, iidLaw_unzipStreams]
  exact renewalMarkedWord_law Λ T hΛ ν
end RenewalMarkedWord

/-! ## Literal uniform cell peeling, including the final residual cell -/

lemma uniformFinset_restrict_subset {C : Type*} [Fintype C] [DecidableEq C]
    [MeasurableSpace C] [MeasurableSingletonClass C] (base A : Finset C)
    (hbase : base.Nonempty) (hA : A.Nonempty) (hsub : A ⊆ base) :
    ((PMF.uniformOfFinset base hbase).toMeasure).restrict (A : Set C) =
      (((A.card : ℝ≥0) / (base.card : ℝ≥0) : ℝ≥0) : ℝ≥0∞) • (PMF.uniformOfFinset A hA).toMeasure := by
  have hcardA : (0 : ℝ≥0) < A.card := by exact_mod_cast Finset.card_pos.mpr hA
  have hcardB : (0 : ℝ≥0) < base.card := by exact_mod_cast Finset.card_pos.mpr hbase
  apply Measure.ext_of_singleton
  intro c
  rw [Measure.restrict_apply (measurableSet_singleton c), Measure.smul_apply]
  by_cases hc : c ∈ A
  · rw [Set.singleton_inter_of_mem (show c ∈ (A : Set C) from hc),
      PMF.toMeasure_apply_singleton _ c (measurableSet_singleton c),
      PMF.toMeasure_apply_singleton _ c (measurableSet_singleton c)]
    simp only [PMF.uniformOfFinset_apply,hc,hsub hc,if_true,smul_eq_mul]
    simpa only [ENNReal.coe_natCast] using
      (ennreal_ratio_inv_cancel (A.card : ℝ≥0) (base.card : ℝ≥0) hcardA hcardB).symm
  · rw [Set.singleton_inter_of_notMem (show c ∉ (A : Set C) from hc)]
    simp [PMF.toMeasure_apply_singleton,PMF.uniformOfFinset_apply,hc]

lemma poissonWordLaw_uniform_label_peel {C P : Type*} [Fintype C] [DecidableEq C]
    [MeasurableSpace C] [MeasurableSingletonClass C] [MeasurableSpace P]
    (B : Finset C) (hB : B.Nonempty) (c : C) (hc : c ∈ B) (hrest : (B.erase c).Nonempty)
    (ν : Measure P) [IsProbabilityMeasure ν] (cellMean : ℝ≥0) (hmean : 0 < cellMean) :
    (poissonWordLaw ((B.card : ℝ≥0)*cellMean) (((PMF.uniformOfFinset B hB).toMeasure).prod ν)).map
      (splitWord ({c} ×ˢ (Set.univ : Set P))) =
      (poissonWordLaw cellMean ((Measure.dirac c).prod ν)).prod
        (poissonWordLaw (((B.erase c).card : ℝ≥0)*cellMean)
          (((PMF.uniformOfFinset (B.erase c) hrest).toMeasure).prod ν)) := by
  let p : ℝ≥0 := (B.card : ℝ≥0)⁻¹
  let q : ℝ≥0 := ((B.erase c).card : ℝ≥0)/(B.card : ℝ≥0)
  have hb : (0 : ℝ≥0) < B.card := by exact_mod_cast Finset.card_pos.mpr hB
  have hcards : (1 : ℝ≥0)+(B.erase c).card = B.card := by
    have he := Finset.card_erase_of_mem hc
    have hp := Finset.card_pos.mpr hB
    have he' : 1+(B.erase c).card = B.card := by omega
    exact_mod_cast he'
  have hpq : p+q=1 := by
    dsimp [p,q]
    rw [inv_eq_one_div,← add_div,hcards,div_self hb.ne']
  have hl : ((PMF.uniformOfFinset B hB).toMeasure).restrict {c} = (p : ℝ≥0∞) • Measure.dirac c := by
    rw [Measure.restrict_singleton,PMF.toMeasure_apply_singleton _ c (measurableSet_singleton c),
      PMF.uniformOfFinset_apply_of_mem hB hc]
    congr 1
    simp [p,ENNReal.coe_inv hb.ne']
  have hsupp : ((PMF.uniformOfFinset B hB).toMeasure).restrict (B : Set C) = (PMF.uniformOfFinset B hB).toMeasure := by
    simpa only [PMF.support_uniformOfFinset] using PMF.restrict_toMeasure_support (PMF.uniformOfFinset B hB)
  have hr : ((PMF.uniformOfFinset B hB).toMeasure).restrict ({c}ᶜ) =
      (q : ℝ≥0∞) • (PMF.uniformOfFinset (B.erase c) hrest).toMeasure := by
    nth_rw 1 [← hsupp]
    rw [Measure.restrict_restrict (measurableSet_singleton c).compl]
    have hi : ({c}ᶜ : Set C) ∩ (B : Set C) = (B.erase c : Set C) := by ext x; simp [and_comm]
    rw [hi]
    exact uniformFinset_restrict_subset B (B.erase c) hB hrest (Finset.erase_subset c B)
  have hleft : ((B.card : ℝ≥0)*cellMean)*p = cellMean := by
    dsimp [p]
    calc
      _ = cellMean*((B.card : ℝ≥0)*(B.card : ℝ≥0)⁻¹) := by ring
      _ = _ := by rw [mul_inv_cancel₀ hb.ne',mul_one]
  have hright : ((B.card : ℝ≥0)*cellMean)*q = ((B.erase c).card : ℝ≥0)*cellMean := by
    dsimp [q]
    calc
      _ = (cellMean*(B.card : ℝ≥0))*(((B.erase c).card : ℝ≥0)/(B.card : ℝ≥0)) := by ring
      _ = cellMean*((B.erase c).card : ℝ≥0) := temporal_split_rate cellMean B.card (B.erase c).card hb
      _ = _ := mul_comm _ _
  have hcompl : ({c} ×ˢ (Set.univ : Set P))ᶜ = {c}ᶜ ×ˢ (Set.univ : Set P) := by ext z; simp
  have hh := poissonWordLaw_split ((B.card : ℝ≥0)*cellMean) p q (mul_pos hb hmean) hpq
    (((PMF.uniformOfFinset B hB).toMeasure).prod ν) ((Measure.dirac c).prod ν)
    (((PMF.uniformOfFinset (B.erase c) hrest).toMeasure).prod ν)
    ({c} ×ˢ (Set.univ : Set P)) ((measurableSet_singleton c).prod MeasurableSet.univ)
    (by rw [← Measure.restrict_prod_eq_prod_univ,hl,Measure.prod_smul_left])
    (by rw [hcompl,← Measure.restrict_prod_eq_prod_univ,hr,Measure.prod_smul_left])
  simpa only [hleft,hright] using hh

def windowStage (n i : ℕ) : Fin (n+1) := ⟨min i n,Nat.lt_succ_of_le (Nat.min_le_right i n)⟩
def windowRemaining (n i : ℕ) : Finset (Fin (n+1)) := Finset.Ici (windowStage n i)
lemma windowRemaining_nonempty (n i : ℕ) : (windowRemaining n i).Nonempty := ⟨windowStage n i,by simp [windowRemaining]⟩
lemma windowRemaining_zero (n : ℕ) : windowRemaining n 0 = Finset.univ := by
  ext j
  simp [windowRemaining,windowStage,Fin.le_def]
lemma windowRemaining_last (n : ℕ) : windowRemaining n n = {windowStage n n} := by
  ext j
  simp only [windowRemaining,Finset.mem_Ici,Finset.mem_singleton,Fin.le_def,Fin.ext_iff,windowStage,Nat.min_self]
  omega
lemma windowRemaining_erase (n i : ℕ) (hi : i < n) :
    (windowRemaining n i).erase (windowStage n i) = windowRemaining n (i+1) := by
  ext j
  have h0 : min i n = i := Nat.min_eq_left (by omega)
  have h1 : min (i+1) n = i+1 := Nat.min_eq_left (by omega)
  simp only [windowRemaining,Finset.mem_erase,Finset.mem_Ici,ne_eq,Fin.ext_iff,Fin.le_def,windowStage,h0,h1]
  omega
lemma windowRemaining_card (n i : ℕ) : (windowRemaining n i).card = n+1-min i n := by
  simpa [windowRemaining,windowStage] using Fin.card_Ici (a := windowStage n i)

def windowSource {P : Type*} [MeasurableSpace P] (ν : Measure P) (cellMean : ℝ≥0) (n i : ℕ) :
    Measure (WordSigma (Fin (n+1) × P)) :=
  poissonWordLaw (((windowRemaining n i).card : ℝ≥0)*cellMean)
    (((PMF.uniformOfFinset (windowRemaining n i) (windowRemaining_nonempty n i)).toMeasure).prod ν)
def windowPiece {P : Type*} [MeasurableSpace P] (ν : Measure P) (cellMean : ℝ≥0) (n i : ℕ) :
    Measure (WordSigma (Fin (n+1) × P)) := poissonWordLaw cellMean ((Measure.dirac (windowStage n i)).prod ν)
lemma windowSource_step {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (cellMean : ℝ≥0) (hmean : 0 < cellMean) (n i : ℕ) (hi : i < n) :
    (windowSource ν cellMean n i).map (splitWord ({windowStage n i} ×ˢ (Set.univ : Set P))) =
      (windowPiece ν cellMean n i).prod (windowSource ν cellMean n (i+1)) := by
  have he := windowRemaining_erase n i hi
  have hr : ((windowRemaining n i).erase (windowStage n i)).Nonempty := by rw [he]; exact windowRemaining_nonempty n (i+1)
  have hh := poissonWordLaw_uniform_label_peel (windowRemaining n i) (windowRemaining_nonempty n i)
    (windowStage n i) (by simp [windowRemaining]) hr ν cellMean hmean
  simpa only [windowSource,windowPiece,he] using hh

lemma uniformSingleton_measure {C : Type*} [MeasurableSpace C] [MeasurableSingletonClass C]
    [Countable C] (c : C) : (PMF.uniformOfFinset ({c} : Finset C) (by simp)).toMeasure = Measure.dirac c := by
  classical
  apply Measure.ext_of_singleton
  intro x
  rw [PMF.toMeasure_apply_singleton _ x (measurableSet_singleton x)]
  by_cases hx : c = x <;> simp [PMF.uniformOfFinset_apply,eq_comm,hx,Pi.single_apply]
lemma windowSource_zero {P : Type*} [MeasurableSpace P] (ν : Measure P) (cellMean : ℝ≥0) (n : ℕ) :
    windowSource ν cellMean n 0 = poissonWordLaw ((n+1 : ℝ≥0)*cellMean)
      (((PMF.uniformOfFintype (Fin (n+1))).toMeasure).prod ν) := by
  unfold windowSource
  simp only [windowRemaining_zero,Finset.card_univ,Fintype.card_fin,Nat.cast_add,Nat.cast_one]
  rfl
lemma windowSource_last {P : Type*} [MeasurableSpace P] (ν : Measure P) (cellMean : ℝ≥0) (n : ℕ) :
    windowSource ν cellMean n n = windowPiece ν cellMean n n := by
  unfold windowSource windowPiece
  simp only [windowRemaining_last,Finset.card_singleton,Nat.cast_one,one_mul,uniformSingleton_measure]
lemma windowFamily_factorization {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (cellMean : ℝ≥0) (hmean : 0 < cellMean) (n : ℕ) :
    (poissonWordLaw ((n+1 : ℝ≥0)*cellMean) (((PMF.uniformOfFintype (Fin (n+1))).toMeasure).prod ν)).map
      (splitFamilyMap (fun i => splitWord ({windowStage n i} ×ˢ (Set.univ : Set P))) n 0) =
      splitFamilyLaw (windowSource ν cellMean n) (windowPiece ν cellMean n) n 0 := by
  letI (i : ℕ) : IsProbabilityMeasure (windowSource ν cellMean n i) := by unfold windowSource; exact poissonWordLaw_probability _ _
  letI (i : ℕ) : IsProbabilityMeasure (windowPiece ν cellMean n i) := by unfold windowPiece; exact poissonWordLaw_probability _ _
  rw [← windowSource_zero ν cellMean n]
  apply splitFamily_map_law (windowSource ν cellMean n) (windowPiece ν cellMean n)
    (fun i => splitWord ({windowStage n i} ×ˢ (Set.univ : Set P)))
    (fun i => measurable_splitWord _ ((measurableSet_singleton _).prod MeasurableSet.univ)) n 0
  intro i _ hi
  exact windowSource_step ν cellMean hmean n i (by omega)

lemma splitFamilyLaw_eq_familyPiLaw {W : Type*} [MeasurableSpace W] (source piece : ℕ → Measure W)
    (n k : ℕ) (μ : Fin (n+1) → Measure W) (hp : ∀ i : Fin n, piece (k+i.val) = μ i.castSucc)
    (hlast : source (k+n) = μ (Fin.last n)) : splitFamilyLaw source piece n k = familyPiLaw n μ := by
  induction n generalizing k with
  | zero => simpa [splitFamilyLaw,familyPiLaw] using hlast
  | succ n ih =>
    change (piece k).prod (splitFamilyLaw source piece n (k+1)) = (μ 0).prod (familyPiLaw n (fun i => μ i.succ))
    have hp0 : piece k = μ 0 := by simpa using hp (0 : Fin (n+1))
    rw [hp0]
    congr 1
    apply ih (k+1) (fun i => μ i.succ)
    · intro i
      simpa only [Fin.val_succ,Fin.castSucc_succ,Nat.add_assoc,Nat.add_comm,Nat.add_left_comm] using hp i.succ
    · simpa only [Nat.add_assoc,Nat.add_comm,Nat.add_left_comm,Fin.succ_last] using hlast
lemma windowStage_index (n : ℕ) (i : Fin (n+1)) : windowStage n i.val = i := by
  apply Fin.ext
  exact Nat.min_eq_left (by omega)
lemma windowFamily_is_cell_product {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (cellMean : ℝ≥0) (n : ℕ) : splitFamilyLaw (windowSource ν cellMean n) (windowPiece ν cellMean n) n 0 =
      (Measure.pi (fun j : Fin (n+1) => poissonWordLaw cellMean ((Measure.dirac j).prod ν))).map (familyFromTuple n) := by
  letI (j : Fin (n+1)) : IsProbabilityMeasure (poissonWordLaw cellMean ((Measure.dirac j).prod ν)) := poissonWordLaw_probability _ _
  rw [familyFromTuple_map_pi]
  apply splitFamilyLaw_eq_familyPiLaw
  · intro i
    simp only [Nat.zero_add,windowPiece]
    change poissonWordLaw cellMean ((Measure.dirac (windowStage n i.val)).prod ν) =
      poissonWordLaw cellMean ((Measure.dirac i.castSucc).prod ν)
    rw [show windowStage n i.val = i.castSucc from windowStage_index n i.castSucc]
  · rw [Nat.zero_add,windowSource_last]
    change poissonWordLaw cellMean ((Measure.dirac (windowStage n n)).prod ν) = _
    rw [show windowStage n n = Fin.last n from Fin.ext (Nat.min_self n)]

def actualCellFamily (n : ℕ) (address : Fin (n+1) → Cell) (sample : Sample) :
    SplitFamily (WordSigma (Fin (n+1) × Mark)) n :=
  familyFromTuple n (fun j => mapWord (Prod.mk j) (takeWord (sample (address j))))
lemma actualCellFamily_law (κ δ : ℝ≥0) (n : ℕ) (address : Fin (n+1) → Cell)
    (hi : Function.Injective address) : (clockMeasure κ δ).map (actualCellFamily n address) =
      (Measure.pi (fun j : Fin (n+1) => poissonWordLaw (κ*δ) ((Measure.dirac j).prod (markMeasure δ)))).map
        (familyFromTuple n) := by
  let g : (Fin (n+1) → WordSigma Mark) → (Fin (n+1) → WordSigma (Fin (n+1) × Mark)) := fun w j => mapWord (Prod.mk j) (w j)
  have hg : Measurable g := measurable_pi_lambda _ fun j =>
    (measurable_mapWord (Prod.mk j) measurable_prodMk_left).comp (measurable_pi_apply j)
  have hp : Measurable (fun sample : Sample => fun j : Fin (n+1) => takeWord (sample (address j))) :=
    measurable_pi_lambda _ fun j => measurable_takeWord.comp (measurable_pi_apply (address j))
  have hatom (j : Fin (n+1)) : (poissonWordLaw (κ*δ) (markMeasure δ)).map (mapWord (Prod.mk j)) =
      poissonWordLaw (κ*δ) ((Measure.dirac j).prod (markMeasure δ)) := by
    rw [poissonWordLaw_mapWord _ _ _ measurable_prodMk_left,Measure.dirac_prod]
  letI : IsProbabilityMeasure (poissonWordLaw (κ*δ) (markMeasure δ)) := poissonWordLaw_probability _ _
  letI (j : Fin (n+1)) : IsProbabilityMeasure ((poissonWordLaw (κ*δ) (markMeasure δ)).map (mapWord (Prod.mk j))) :=
    Measure.isProbabilityMeasure_map (measurable_mapWord (Prod.mk j) measurable_prodMk_left).aemeasurable
  have htag : (Measure.pi (fun _ : Fin (n+1) => poissonWordLaw (κ*δ) (markMeasure δ))).map g =
      Measure.pi (fun j : Fin (n+1) => poissonWordLaw (κ*δ) ((Measure.dirac j).prod (markMeasure δ))) := by
    rw [Measure.pi_map_pi (fun j => (measurable_mapWord (Prod.mk j) measurable_prodMk_left).aemeasurable)]
    simp_rw [hatom]
  change (clockMeasure κ δ).map ((familyFromTuple n) ∘ g ∘
    (fun sample => fun j : Fin (n+1) => takeWord (sample (address j)))) = _
  rw [← Measure.map_map (measurable_familyFromTuple n) (hg.comp hp),← Measure.map_map hg hp,
    clockMeasure_map_finiteWords κ δ address hi,htag]
lemma actualCellFamily_eq_global_split (κ δ : ℝ≥0) (hκ : 0 < κ) (hδ : 0 < δ) (n : ℕ)
    (address : Fin (n+1) → Cell) (hi : Function.Injective address) :
    (clockMeasure κ δ).map (actualCellFamily n address) =
      (poissonWordLaw ((n+1 : ℝ≥0)*(κ*δ)) (((PMF.uniformOfFintype (Fin (n+1))).toMeasure).prod (markMeasure δ))).map
        (splitFamilyMap (fun i => splitWord ({windowStage n i} ×ˢ (Set.univ : Set Mark))) n 0) := by
  rw [actualCellFamily_law κ δ n address hi,← windowFamily_is_cell_product (markMeasure δ) (κ*δ) n,
    ← windowFamily_factorization (markMeasure δ) (κ*δ) (mul_pos hκ hδ) n]

section MergeWords
variable {M : Type*} [MeasurableSpace M] [Inhabited M]
omit [Inhabited M] in
lemma measurable_wordCount : Measurable (fun w : WordSigma M => w.1) := by
  intro A hA
  apply MeasurableSpace.measurableSet_iInf.mpr
  intro n
  change MeasurableSet ((fun _ : Fin n → M => n) ⁻¹' A)
  exact measurable_const hA
def wordGet (k : ℕ) (w : WordSigma M) : M :=
  if h : k < w.1 then w.2 ⟨k,h⟩ else default
lemma measurable_wordGet (k : ℕ) : Measurable (wordGet (M := M) k) := by
  intro A hA
  apply MeasurableSpace.measurableSet_iInf.mpr
  intro n
  change MeasurableSet ((fun v : Fin n → M => wordGet k ⟨n,v⟩) ⁻¹' A)
  by_cases h : k < n
  · simpa only [wordGet,dif_pos h] using (measurable_pi_apply (⟨k,h⟩ : Fin n)) hA
  · simpa only [wordGet,dif_neg h] using
      (measurable_const : Measurable (fun _ : Fin n → M => (default : M))) hA
lemma measurable_wordGet_pair : Measurable (fun z : WordSigma M × ℕ => wordGet z.2 z.1) :=
  measurable_from_prod_countable_left measurable_wordGet
def concatWords (u v : WordSigma M) : WordSigma M :=
  takeWord (u.1+v.1,fun k => if k < u.1 then wordGet k u else wordGet (k-u.1) v)
lemma measurable_concatWords : Measurable (Function.uncurry (concatWords (M := M))) := by
  have hc1 : Measurable (fun z : WordSigma M × WordSigma M => z.1.1) :=
    measurable_wordCount.comp measurable_fst
  have hc2 : Measurable (fun z : WordSigma M × WordSigma M => z.2.1) :=
    measurable_wordCount.comp measurable_snd
  have hv : Measurable (fun z : WordSigma M × WordSigma M =>
      fun k => if k < z.1.1 then wordGet k z.1 else wordGet (k-z.1.1) z.2) := by
    apply measurable_pi_lambda
    intro k
    exact Measurable.ite (measurableSet_lt measurable_const hc1)
      ((measurable_wordGet k).comp measurable_fst)
      (measurable_wordGet_pair.comp (measurable_snd.prodMk
        ((measurable_of_countable (fun n : ℕ => k-n)).comp hc1)))
  exact measurable_takeWord.comp ((hc1.add hc2).prodMk hv)
lemma concatWords_list (u v : WordSigma M) :
    List.ofFn (concatWords u v).2 = List.ofFn u.2 ++ List.ofFn v.2 := by
  change List.ofFn (fun i : Fin (u.1+v.1) =>
    if i.val < u.1 then wordGet i.val u else wordGet (i.val-u.1) v) = _
  rw [List.ofFn_add]
  apply congrArg₂ (fun a b : List M => a ++ b)
  · apply congrArg List.ofFn
    funext i
    simp [wordGet,i.isLt]
  · apply congrArg List.ofFn
    funext i
    have hn : ¬ u.1+i.val < u.1 := by omega
    simp [wordGet,hn,i.isLt]
def mergeWordFamily : (n : ℕ) → SplitFamily (WordSigma M) n → WordSigma M
  | 0 => id
  | n+1 => fun w => concatWords w.1 (mergeWordFamily n w.2)
lemma measurable_mergeWordFamily (n : ℕ) : Measurable (mergeWordFamily (M := M) n) := by
  induction n with
  | zero => exact measurable_id
  | succ n ih => exact measurable_concatWords.comp (measurable_fst.prodMk (ih.comp measurable_snd))
lemma mergeWordFamily_list (n : ℕ) (w : SplitFamily (WordSigma M) n) :
    List.ofFn (mergeWordFamily n w).2 = flattenWordFamily n w := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change List.ofFn (concatWords w.1 (mergeWordFamily n w.2)).2 = _
    rw [concatWords_list,ih]
    rfl
end MergeWords

lemma mapWord_list {M N : Type*} (f : M → N) (w : WordSigma M) :
    List.ofFn (mapWord f w).2 = (List.ofFn w.2).map f := by
  simp only [mapWord,List.map_ofFn,Function.comp_def]
lemma sortedPairedWord_list_perm {P : Type*} [MeasurableSpace P] (w : WordSigma (ℝ × P)) :
    (List.ofFn (sortedPairedWord w).2).Perm (List.ofFn w.2) :=
  (Tuple.sort (fun i => (w.2 i).1)).ofFn_comp_perm w.2
lemma sortedPairedWord_list_pairwise {P : Type*} [MeasurableSpace P] (w : WordSigma (ℝ × P)) :
    (List.ofFn (sortedPairedWord w).2).Pairwise (fun a b => a.1 ≤ b.1) := by
  apply List.pairwise_ofFn.mpr
  intro i j hij
  exact Tuple.monotone_sort (fun i => (w.2 i).1) hij.le
lemma sortedPairedWord_eq_of_perm {P : Type*} [MeasurableSpace P] (u v : WordSigma (ℝ × P))
    (hp : (List.ofFn u.2).Perm (List.ofFn v.2))
    (hu : Set.InjOn Prod.fst {x | x ∈ List.ofFn v.2}) : sortedPairedWord u = sortedPairedWord v := by
  apply (List.equivSigmaTuple (α := ℝ × P)).symm.injective
  exact chronologicalLists_eq Prod.fst (List.ofFn v.2) _ _ hu
    ((sortedPairedWord_list_perm u).trans hp) (sortedPairedWord_list_perm v)
    (sortedPairedWord_list_pairwise u) (sortedPairedWord_list_pairwise v)
lemma sorted_decorated_merge_split {A P : Type*} [MeasurableSpace A] [MeasurableSpace P] [Inhabited A]
    (D : A → ℝ × P) (R : ℕ → Set A) (n k : ℕ) (w : WordSigma A)
    (hi : Function.Injective (fun i => (D (w.2 i)).1)) :
    sortedPairedWord (mapWord D (mergeWordFamily n (splitFamilyMap (fun i => splitWord (R i)) n k w))) =
      sortedPairedWord (mapWord D w) := by
  apply sortedPairedWord_eq_of_perm
  · simp only [mapWord_list,mergeWordFamily_list]
    exact (flatten_splitFamily_perm R n k w).map D
  · intro a ha b hb he
    obtain ⟨i,rfl⟩ := List.mem_ofFn.mp ha
    obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hb
    exact congrArg (fun i => D (w.2 i)) (hi he)

lemma measurableSet_wordTimeInjective {P : Type*} [MeasurableSpace P] :
    MeasurableSet {w : WordSigma (ℝ × P) | Function.Injective (fun i => (w.2 i).1)} := by
  apply MeasurableSpace.measurableSet_iInf.mpr
  intro n
  change MeasurableSet {v : Fin n → ℝ × P | Function.Injective (fun i => (v i).1)}
  exact (OrderedArrivalOrderStatistics.measurableSet_injectiveTupleSet n).preimage
    (show Measurable (fun v : Fin n → ℝ × P => fun i => (v i).1) from
      measurable_pi_lambda _ fun i => (measurable_pi_apply i).fst)
lemma poissonWord_timeInjective_ae {P : Type*} [MeasurableSpace P]
    (r T : ℝ≥0) (hT : 0 < T) (ν : Measure P) [IsProbabilityMeasure ν] :
    ∀ᵐ w ∂poissonWordLaw r ((intervalTimeLaw T).prod ν),
      Function.Injective (fun i => (w.2 i).1) := by
  unfold poissonWordLaw
  apply Measure.ae_sum_iff.mpr
  intro n
  apply Measure.ae_smul_measure
  unfold wordLaw
  apply (ae_map_iff (measurable_wordMk n).aemeasurable measurableSet_wordTimeInjective).mpr
  have ht : ∀ᵐ t ∂Measure.pi (fun _ : Fin n => intervalTimeLaw T), Function.Injective t := by
    rw [ae_iff]
    exact OrderedArrivalOrderStatistics.pi_noninjective_null n (intervalTimeLaw T)
      (OrderedArrivalOrderStatistics.intervalTimeLaw_singleton_zero T hT)
  letI : IsProbabilityMeasure (((intervalTimeLaw T).prod ν).map (Prod.fst : ℝ × P → ℝ)) :=
    Measure.isProbabilityMeasure_map measurable_fst.aemeasurable
  have hp : (Measure.pi (fun _ : Fin n => (intervalTimeLaw T).prod ν)).map
      (fun z => fun i => (z i).1) = Measure.pi (fun _ : Fin n => intervalTimeLaw T) := by
    rw [Measure.pi_map_pi (fun _ => measurable_fst.aemeasurable)]
    simp only [Measure.map_fst_prod,measure_univ,one_smul]
  rw [← hp] at ht
  exact ae_of_ae_map (measurable_pi_lambda _ fun i => (measurable_pi_apply i).fst).aemeasurable ht

lemma intervalTimeLaw_shift_normalized (a : ℝ) (δ : ℝ≥0) (hδ : 0 < δ) :
    (intervalTimeLaw δ).map (fun x : ℝ => a+x) =
      (δ : ℝ≥0∞)⁻¹ • (volume : Measure ℝ).restrict (Set.Ioc a (a+(δ : ℝ))) := by
  have hp : (fun x : ℝ => a+x) ⁻¹' Set.Ioc a (a+(δ : ℝ)) = Set.Ioc 0 (δ : ℝ) := by
    ext x
    simp only [Set.mem_preimage,Set.mem_Ioc]
    constructor <;> rintro ⟨hl,hu⟩ <;> constructor <;> linarith
  have hv := ((measurePreserving_add_left (volume : Measure ℝ) a).restrict_preimage
    (s := Set.Ioc a (a+(δ : ℝ))) measurableSet_Ioc).map_eq
  rw [hp] at hv
  rw [intervalTimeLaw_normalized δ hδ,Measure.map_smul,hv]
lemma volume_slabs_sum (δ : ℝ≥0) (S : ℕ) :
    (∑ j : Fin S, (volume : Measure ℝ).restrict
      (Set.Ioc ((j.val : ℝ)*δ) (((j.val : ℝ)+1)*δ))) =
      (volume : Measure ℝ).restrict (Set.Ioc 0 ((S : ℝ)*δ)) := by
  induction S with
  | zero => simp
  | succ S ih =>
    rw [Fin.sum_univ_castSucc]
    simp only [Fin.val_castSucc,Fin.val_last]
    rw [ih,← Measure.restrict_union
      (Set.Ioc_disjoint_Ioc_of_le (le_refl ((S : ℝ)*δ))) measurableSet_Ioc,
      Set.Ioc_union_Ioc_eq_Ioc (by positivity) (by nlinarith [δ.coe_nonneg])]
    simp only [Nat.cast_add,Nat.cast_one]
lemma uniformSlab_intervalTimeLaw (δ : ℝ≥0) (hδ : 0 < δ) (S : ℕ) (hS : 0 < S) :
    (∑ j : Fin S, (S : ℝ≥0∞)⁻¹ •
      ((intervalTimeLaw δ).map (fun x : ℝ => (j.val : ℝ)*δ+x))) =
      intervalTimeLaw ((S : ℝ≥0)*δ) := by
  simp_rw [intervalTimeLaw_shift_normalized _ δ hδ,smul_smul]
  have hend (j : Fin S) : (j.val : ℝ)*δ+δ = ((j.val : ℝ)+1)*δ := by ring
  simp_rw [hend]
  rw [← Finset.smul_sum,volume_slabs_sum,
    intervalTimeLaw_normalized ((S : ℝ≥0)*δ) (mul_pos (by exact_mod_cast hS) hδ)]
  congr 1
  rw [ENNReal.coe_mul,ENNReal.coe_natCast,
    ENNReal.mul_inv (Or.inr ENNReal.coe_ne_top) (Or.inl (ENNReal.natCast_ne_top S))]
lemma uniformSlab_add_law (δ : ℝ≥0) (hδ : 0 < δ) (S : ℕ) [NeZero S] :
    (((PMF.uniformOfFintype (Fin S)).toMeasure).prod (intervalTimeLaw δ)).map
      (fun z : Fin S × ℝ => (z.1.val : ℝ)*δ+z.2) = intervalTimeLaw ((S : ℝ≥0)*δ) := by
  let f : Fin S × ℝ → ℝ := fun z => (z.1.val : ℝ)*δ+z.2
  have hf : Measurable f := by fun_prop
  have ha (j : Fin S) : (PMF.uniformOfFintype (Fin S)).toMeasure {j} = (S : ℝ≥0∞)⁻¹ := by
    rw [PMF.toMeasure_apply_singleton _ j (measurableSet_singleton j),PMF.uniformOfFintype_apply,Fintype.card_fin]
  have hd (j : Fin S) : ((Measure.dirac j).prod (intervalTimeLaw δ)).map f =
      (intervalTimeLaw δ).map (fun x : ℝ => (j.val : ℝ)*δ+x) := by
    rw [Measure.dirac_prod,Measure.map_map hf measurable_prodMk_left]
    rfl
  change (((PMF.uniformOfFintype (Fin S)).toMeasure).prod (intervalTimeLaw δ)).map f = _
  rw [← Measure.sum_smul_dirac (PMF.uniformOfFintype (Fin S)).toMeasure,
    Measure.prod_sum_left,Measure.map_sum hf.aemeasurable,Measure.sum_fintype]
  simp_rw [ha,Measure.prod_smul_left,Measure.map_smul,hd]
  exact uniformSlab_intervalTimeLaw δ hδ S (Nat.pos_of_ne_zero (NeZero.ne S))

section TimedWordFold
variable {S P : Type*} [MeasurableSpace S] [MeasurableSpace P]
lemma measurable_tupleFold (step : S → P → S) (hs : Measurable (Function.uncurry step)) (n : ℕ) :
    Measurable (fun z : S × (Fin n → P) => (List.ofFn z.2).foldl step z.1) := by
  induction n with
  | zero => simpa only [List.ofFn_zero,List.foldl_nil] using
      (measurable_fst : Measurable (fun z : S × (Fin 0 → P) => z.1))
  | succ n ih =>
    have h : Measurable (fun z : S × (Fin (n+1) → P) =>
        (step z.1 (z.2 0),fun i : Fin n => z.2 i.succ)) :=
      (hs.comp (measurable_fst.prodMk ((measurable_pi_apply 0).comp measurable_snd))).prodMk
        (measurable_pi_lambda _ fun i => (measurable_pi_apply i.succ).comp measurable_snd)
    simpa only [List.ofFn_succ,List.foldl_cons,Function.comp_def] using ih.comp h
def timedWordFold (step : S → P → S) (initial : S) (time : ℝ) (w : WordSigma (ℝ × P)) : S :=
  (List.ofFn w.2).foldl (fun state e => if e.1 ≤ time then step state e.2 else state) initial
lemma measurable_timedWordFold (step : S → P → S) (hs : Measurable (Function.uncurry step))
    (initial : S) (time : ℝ) : Measurable (timedWordFold step initial time) := by
  have hstep : Measurable (fun z : S × (ℝ × P) =>
      if z.2.1 ≤ time then step z.1 z.2.2 else z.1) :=
    Measurable.ite (measurableSet_le measurable_snd.fst measurable_const)
      (hs.comp (measurable_fst.prodMk measurable_snd.snd)) measurable_fst
  intro A hA
  apply MeasurableSpace.measurableSet_iInf.mpr
  intro n
  exact ((measurable_tupleFold _ hstep n).comp (measurable_const.prodMk measurable_id)) hA
lemma timedWordFold_eq_filter (step : S → P → S) (initial : S) (time : ℝ) (w : WordSigma (ℝ × P)) :
    timedWordFold step initial time w =
      (((List.ofFn w.2).filter (fun e => e.1 ≤ time)).map Prod.snd).foldl step initial := by
  simp only [timedWordFold,List.foldl_map,List.foldl_filter,decide_eq_true_eq]
end TimedWordFold
lemma arrivalTime_succ_le_iff_lt_elapsedCount {waits : ℕ → ℝ}
    (hw : InfiniteClockedMarkovProcess.Nonexplosive waits) (time : ℝ) (n : ℕ) :
    arrivalTime waits (n+1) ≤ time ↔ n < elapsedCount waits time := by
  by_cases ht : 0 ≤ time
  · have hi := (elapsedCount_eq_iff_mem_arrivalIntervalEvent hw ht (elapsedCount waits time)).mp rfl
    constructor
    · intro hn
      by_contra h
      have hle : elapsedCount waits time ≤ n := Nat.le_of_not_gt h
      exact (not_le_of_gt hi.2) ((arrivalTime_mono waits (Nat.succ_le_succ hle)).trans hn)
    · intro hn
      exact (arrivalTime_mono waits (Nat.succ_le_iff.mpr hn)).trans hi.1
  · have hn : ¬ arrivalTime waits (n+1) ≤ time :=
      not_le_of_gt (lt_of_lt_of_le (lt_of_not_ge ht) (arrivalTime_nonnegative waits (n+1)))
    rw [elapsedCount_eq_zero_of_neg waits (lt_of_not_ge ht)]
    simp [hn]
lemma elapsedCount_mono_of_nonexplosive {waits : ℕ → ℝ}
    (hw : InfiniteClockedMarkovProcess.Nonexplosive waits) : Monotone (elapsedCount waits) := by
  intro s t hst
  by_contra h
  have hn : elapsedCount waits t < elapsedCount waits s := Nat.lt_of_not_ge h
  have ha := (arrivalTime_succ_le_iff_lt_elapsedCount hw s (elapsedCount waits t)).mpr hn
  exact (not_le_of_gt (elapsedCount_crosses_of_nonexplosive hw t)) (ha.trans hst)
def prefixFold {S P : Type*} (step : S → P → S) (initial : S) (marks : ℕ → P) : ℕ → S
  | 0 => initial
  | n+1 => step (prefixFold step initial marks n) (marks n)
lemma timed_renewalFiber_succ {S P : Type*} [MeasurableSpace S] [MeasurableSpace P]
    (step : S → P → S) (initial : S) (time : ℝ) (z : (ℕ → ℝ) × (ℕ → P)) (n : ℕ) :
    timedWordFold step initial time (renewalFiberWord (n+1) z) =
      if arrivalTime z.1 (n+1) ≤ time
      then step (timedWordFold step initial time (renewalFiberWord n z)) (z.2 n)
      else timedWordFold step initial time (renewalFiberWord n z) := by
  simp only [timedWordFold,renewalFiberWord,packPairs,List.ofFn_succ_last,
    List.foldl_append,List.foldl_cons,List.foldl_nil,arrivalPrefix,iidPrefix]
  rfl
lemma timed_renewalFiber_eq_prefixFold {S P : Type*} [MeasurableSpace S] [MeasurableSpace P]
    (step : S → P → S) (initial : S) (time : ℝ) (z : (ℕ → ℝ) × (ℕ → P))
    (hw : InfiniteClockedMarkovProcess.Nonexplosive z.1) (n : ℕ) :
    timedWordFold step initial time (renewalFiberWord n z) =
      prefixFold step initial z.2 (min n (elapsedCount z.1 time)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [timed_renewalFiber_succ,ih]
    simp only [arrivalTime_succ_le_iff_lt_elapsedCount hw time n]
    by_cases hn : n < elapsedCount z.1 time
    · rw [if_pos hn,Nat.min_eq_left hn.le,Nat.min_eq_left (Nat.succ_le_iff.mpr hn)]
      rfl
    · have hle : elapsedCount z.1 time ≤ n := Nat.le_of_not_gt hn
      rw [if_neg hn,Nat.min_eq_right hle,Nat.min_eq_right (hle.trans (Nat.le_succ n))]
lemma timed_streamRenewalMarkedWord_eq {S P : Type*} [MeasurableSpace S] [MeasurableSpace P]
    (step : S → P → S) (initial : S) (sample : ℕ → ℝ × P)
    (hw : InfiniteClockedMarkovProcess.Nonexplosive (fun k => (sample k).1))
    (time H : ℝ) (ht : time ≤ H) :
    timedWordFold step initial time (streamRenewalMarkedWord H sample) =
      prefixFold step initial (fun k => (sample k).2) (elapsedCount (fun k => (sample k).1) time) := by
  unfold streamRenewalMarkedWord renewalMarkedWord
  rw [timed_renewalFiber_eq_prefixFold step initial time _ hw]
  change prefixFold step initial (fun k => (sample k).2)
    (min (elapsedCount (fun k => (sample k).1) H) (elapsedCount (fun k => (sample k).1) time)) = _
  rw [Nat.min_eq_right ((elapsedCount_mono_of_nonexplosive hw) ht)]

lemma uniform_product_equiv_law {A B C : Type*}
    [Fintype A] [Fintype B] [Fintype C] [Nonempty A] [Nonempty B] [Nonempty C]
    [MeasurableSpace A] [MeasurableSpace B] [MeasurableSpace C]
    [MeasurableSingletonClass A] [MeasurableSingletonClass B] [MeasurableSingletonClass C]
    (e : A × B ≃ C) :
    (((PMF.uniformOfFintype A).toMeasure).prod ((PMF.uniformOfFintype B).toMeasure)).map e =
      (PMF.uniformOfFintype C).toMeasure := by
  classical
  apply Measure.ext_of_singleton
  intro c
  have hp : (e : A × B → C) ⁻¹' {c} = {(e.symm c).1} ×ˢ {(e.symm c).2} := by
    ext z
    change e z = c ↔ z.1 = (e.symm c).1 ∧ z.2 = (e.symm c).2
    constructor
    · intro hz
      have he : z = e.symm c := e.injective (hz.trans (e.apply_symm_apply c).symm)
      exact ⟨congrArg Prod.fst he,congrArg Prod.snd he⟩
    · rintro ⟨h1,h2⟩
      rw [Prod.ext h1 h2,e.apply_symm_apply]
  rw [Measure.map_apply (measurable_of_countable e) (measurableSet_singleton c),hp,Measure.prod_prod,
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _),
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _),
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)]
  simp only [PMF.uniformOfFintype_apply]
  have hc : Fintype.card C = Fintype.card A * Fintype.card B := by
    rw [← Fintype.card_congr e,Fintype.card_prod]
  rw [hc,Nat.cast_mul]
  exact (ENNReal.mul_inv (Or.inr (by simp)) (Or.inl (by simp))).symm
lemma uniform_address_with_thinning {A B C U : Type*}
    [Fintype A] [Fintype B] [Fintype C] [Nonempty A] [Nonempty B] [Nonempty C]
    [MeasurableSpace A] [MeasurableSpace B] [MeasurableSpace C] [MeasurableSpace U]
    [MeasurableSingletonClass A] [MeasurableSingletonClass B] [MeasurableSingletonClass C]
    (e : A × B ≃ C) (η : Measure U) [IsProbabilityMeasure η] :
    (((PMF.uniformOfFintype A).toMeasure).prod (((PMF.uniformOfFintype B).toMeasure).prod η)).map
      (fun z : A × (B × U) => (e (z.1,z.2.1),z.2.2)) =
      ((PMF.uniformOfFintype C).toMeasure).prod η := by
  let μ := (PMF.uniformOfFintype A).toMeasure
  let ν := (PMF.uniformOfFintype B).toMeasure
  have he : Measurable e := measurable_of_countable e
  have hf : Measurable (fun z : A × (B × U) => (e (z.1,z.2.1),z.2.2)) :=
    (he.comp (measurable_fst.prodMk measurable_snd.fst)).prodMk measurable_snd.snd
  calc
    _ = (((μ.prod ν).prod η).map
        (MeasurableEquiv.prodAssoc : (A × B) × U ≃ᵐ A × (B × U))).map
        (fun z : A × (B × U) => (e (z.1,z.2.1),z.2.2)) := by
      rw [(measurePreserving_prodAssoc μ ν η).map_eq]
    _ = ((μ.prod ν).prod η).map (Prod.map e id) := by
      rw [Measure.map_map hf (MeasurableEquiv.prodAssoc : (A × B) × U ≃ᵐ A × (B × U)).measurable]
      rfl
    _ = _ := by
      rw [← Measure.map_prod_map (μ.prod ν) η he measurable_id,uniform_product_equiv_law e,Measure.map_id]
theorem measurePreserving_middleShuffle {A B C D : Type*}
    [MeasurableSpace A] [MeasurableSpace B] [MeasurableSpace C] [MeasurableSpace D]
    (μA : Measure A) (μB : Measure B) (μC : Measure C) (μD : Measure D)
    [SFinite μA] [SFinite μB] [SFinite μC] [SFinite μD] :
    MeasurePreserving (fun z : (A × B) × (C × D) => ((z.1.2,z.2.1),(z.1.1,z.2.2)))
      ((μA.prod μB).prod (μC.prod μD)) ((μB.prod μC).prod (μA.prod μD)) := by
  have h1 := measurePreserving_prodAssoc μA μB (μC.prod μD)
  have h2 := (MeasurePreserving.id μA).prod
    (MeasurePreserving.symm (MeasurableEquiv.prodAssoc : (B × C) × D ≃ᵐ B × C × D)
      (measurePreserving_prodAssoc μB μC μD))
  have h3 := MeasurePreserving.symm
    (MeasurableEquiv.prodAssoc : (A × (B × C)) × D ≃ᵐ A × (B × C) × D)
    (measurePreserving_prodAssoc μA (μB.prod μC) μD)
  have h4 := (Measure.measurePreserving_swap (μ := μA) (ν := μB.prod μC)).prod (MeasurePreserving.id μD)
  have h5 := measurePreserving_prodAssoc (μB.prod μC) μA μD
  exact h5.comp (h4.comp (h3.comp (h2.comp h1)))
theorem rectangularMark_law (C S : ℕ) [NeZero C] [NeZero S] (δ : ℝ≥0) (hδ : 0 < δ) :
    ((((PMF.uniformOfFintype (Fin C × Fin S)).toMeasure).prod (markMeasure δ)).map
      (fun z : (Fin C × Fin S) × Mark => ((z.1.2.val : ℝ)*δ+z.2.1,(z.1.1,z.2.2)))) =
      (intervalTimeLaw ((S : ℝ≥0)*δ)).prod
        (((PMF.uniformOfFintype (Fin C)).toMeasure).prod (labelMeasure.prod (intervalTimeLaw 1))) := by
  let μC := (PMF.uniformOfFintype (Fin C)).toMeasure
  let μS := (PMF.uniformOfFintype (Fin S)).toMeasure
  let η := labelMeasure.prod (intervalTimeLaw 1)
  have hprod : μC.prod μS = (PMF.uniformOfFintype (Fin C × Fin S)).toMeasure := by
    have h := uniform_product_equiv_law (Equiv.refl (Fin C × Fin S))
    change (μC.prod μS).map id = _ at h
    rwa [Measure.map_id] at h
  have htime : MeasurePreserving (fun z : Fin S × ℝ => (z.1.val : ℝ)*δ+z.2)
      (μS.prod (intervalTimeLaw δ)) (intervalTimeLaw ((S : ℝ≥0)*δ)) :=
    ⟨by fun_prop,uniformSlab_add_law δ hδ S⟩
  have h := (htime.prod (MeasurePreserving.id (μC.prod η))).comp
    (measurePreserving_middleShuffle μC μS (intervalTimeLaw δ) η)
  rw [← hprod]
  exact h.map_eq

def decorateCellMark {N : ℕ} (δ : ℝ≥0) (address : Fin N → Cell) (z : Fin N × Mark) : ℝ × (ℕ × (Label × ℝ)) :=
  (((address z.1).2 : ℝ)*δ+z.2.1,((address z.1).1,z.2.2))
lemma measurable_decorateCellMark {N : ℕ} (δ : ℝ≥0) (address : Fin N → Cell) :
    Measurable (decorateCellMark δ address) :=
  ((((measurable_of_countable (fun j : Fin N => ((address j).2 : ℝ))).comp measurable_fst).mul_const
      (δ : ℝ)).add measurable_snd.fst).prodMk
    (((measurable_of_countable (fun j : Fin N => (address j).1)).comp measurable_fst).prodMk measurable_snd.snd)
def rectangularCellEquiv (C S : ℕ) (hC : 0 < C) (hS : 0 < S) :
    Fin (C*S-1+1) ≃ Fin C × Fin S :=
  (finCongr (Nat.sub_add_cancel (Nat.succ_le_iff.mpr (Nat.mul_pos hC hS)))).trans
    (finProdFinEquiv : Fin C × Fin S ≃ Fin (C*S)).symm
def rectangularCellAddress (C S : ℕ) (hC : 0 < C) (hS : 0 < S) (j : Fin (C*S-1+1)) : Cell :=
  let p := rectangularCellEquiv C S hC hS j
  (p.1.val,p.2.val)
lemma rectangularCellAddress_injective (C S : ℕ) (hC : 0 < C) (hS : 0 < S) :
    Function.Injective (rectangularCellAddress C S hC hS) := by
  intro i j h
  apply (rectangularCellEquiv C S hC hS).injective
  exact Prod.ext (Fin.ext (congrArg Prod.fst h)) (Fin.ext (congrArg Prod.snd h))
lemma rectangularCellAddress_cover (C S : ℕ) (hC : 0 < C) (hS : 0 < S) (c : Cell) :
    (∃ j,rectangularCellAddress C S hC hS j=c) ↔ c.1<C ∧ c.2<S := by
  constructor
  · rintro ⟨j,rfl⟩
    exact ⟨(rectangularCellEquiv C S hC hS j).1.isLt,(rectangularCellEquiv C S hC hS j).2.isLt⟩
  · rintro ⟨hc,hs⟩
    refine ⟨(rectangularCellEquiv C S hC hS).symm (⟨c.1,hc⟩,⟨c.2,hs⟩),?_⟩
    simp [rectangularCellAddress]
lemma uniform_equiv_law {A B : Type*} [Fintype A] [Fintype B] [Nonempty A] [Nonempty B]
    [MeasurableSpace A] [MeasurableSpace B] [MeasurableSingletonClass A] [MeasurableSingletonClass B]
    (e : A ≃ B) : ((PMF.uniformOfFintype A).toMeasure).map e = (PMF.uniformOfFintype B).toMeasure := by
  apply Measure.ext_of_singleton
  intro b
  have hp : (e : A → B) ⁻¹' {b} = {e.symm b} := by
    ext a
    change e a=b ↔ a=e.symm b
    constructor
    · intro h; exact e.injective (h.trans (e.apply_symm_apply b).symm)
    · intro h; rw [h,e.apply_symm_apply]
  rw [Measure.map_apply (measurable_of_countable e) (measurableSet_singleton b),hp,
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _),
    PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton _)]
  simp only [PMF.uniformOfFintype_apply,Fintype.card_congr e]
lemma rectangular_mean (κ δ : ℝ≥0) (C S : ℕ) (hC : 0 < C) (hS : 0 < S) :
    ((C*S-1+1 : ℕ) : ℝ≥0)*(κ*δ) = ((C : ℝ≥0)*κ)*((S : ℝ≥0)*δ) := by
  rw [Nat.sub_add_cancel (Nat.succ_le_iff.mpr (Nat.mul_pos hC hS))]
  push_cast
  ring
def columnPayloadLaw (C : ℕ) [NeZero C] : Measure (ℕ × (Label × ℝ)) :=
  (((PMF.uniformOfFintype (Fin C)).toMeasure).prod (labelMeasure.prod (intervalTimeLaw 1))).map
    (fun z : Fin C × (Label × ℝ) => (z.1.val,z.2))
lemma measurable_columnForget (C : ℕ) : Measurable (fun z : Fin C × (Label × ℝ) => (z.1.val,z.2)) :=
  ((measurable_of_countable (Fin.val : Fin C → ℕ)).comp measurable_fst).prodMk measurable_snd
instance columnPayloadLaw_probability (C : ℕ) [NeZero C] : IsProbabilityMeasure (columnPayloadLaw C) :=
  Measure.isProbabilityMeasure_map (measurable_columnForget C).aemeasurable
lemma rectangular_address_mark_law (C S : ℕ) [NeZero C] [NeZero S] (δ : ℝ≥0) (hδ : 0 < δ) :
    ((((PMF.uniformOfFintype (Fin (C*S-1+1))).toMeasure).prod (markMeasure δ)).map
      (decorateCellMark δ (rectangularCellAddress C S (Nat.pos_of_ne_zero (NeZero.ne C))
        (Nat.pos_of_ne_zero (NeZero.ne S))))) =
      (intervalTimeLaw ((S : ℝ≥0)*δ)).prod (columnPayloadLaw C) := by
  let hC : 0 < C := Nat.pos_of_ne_zero (NeZero.ne C)
  let hS : 0 < S := Nat.pos_of_ne_zero (NeZero.ne S)
  let e := rectangularCellEquiv C S hC hS
  let μ := ((PMF.uniformOfFintype (Fin (C*S-1+1))).toMeasure).prod (markMeasure δ)
  let L := ((PMF.uniformOfFintype (Fin C × Fin S)).toMeasure).prod (markMeasure δ)
  let f : (Fin C × Fin S) × Mark → ℝ × (Fin C × (Label × ℝ)) :=
    fun z => ((z.1.2.val : ℝ)*δ+z.2.1,(z.1.1,z.2.2))
  let q : ℝ × (Fin C × (Label × ℝ)) → ℝ × (ℕ × (Label × ℝ)) :=
    Prod.map id (fun z => (z.1.val,z.2))
  have he : Measurable e := measurable_of_countable e
  have hf : Measurable f := by
    exact ((((measurable_of_countable (fun z : Fin C × Fin S => (z.2.val : ℝ))).comp
      measurable_fst).mul_const (δ : ℝ)).add measurable_snd.fst).prodMk
      (measurable_fst.fst.prodMk measurable_snd.snd)
  have hq : Measurable q := measurable_id.prodMap (measurable_columnForget C)
  have heLaw : μ.map (Prod.map e id) = L := by
    rw [← Measure.map_prod_map _ _ he measurable_id,uniform_equiv_law e,Measure.map_id]
  have hfLaw : L.map f = (intervalTimeLaw ((S : ℝ≥0)*δ)).prod
      (((PMF.uniformOfFintype (Fin C)).toMeasure).prod (labelMeasure.prod (intervalTimeLaw 1))) :=
    rectangularMark_law C S δ hδ
  change μ.map (q ∘ f ∘ Prod.map e id) = _
  rw [← Measure.map_map hq (hf.comp (he.prodMap measurable_id)),
    ← Measure.map_map hf (he.prodMap measurable_id),heLaw,hfLaw]
  change ((intervalTimeLaw ((S : ℝ≥0)*δ)).prod
    (((PMF.uniformOfFintype (Fin C)).toMeasure).prod (labelMeasure.prod (intervalTimeLaw 1)))).map
      (Prod.map id (fun z : Fin C × (Label × ℝ) => (z.1.val,z.2))) = _
  rw [← Measure.map_prod_map _ _ measurable_id (measurable_columnForget C),Measure.map_id]
  rfl

lemma actualCellFamily_collated_law (κ δ : ℝ≥0) (hκ : 0 < κ) (hδ : 0 < δ) (n : ℕ)
    (address : Fin (n+1) → Cell) (hi : Function.Injective address)
    (T : ℝ≥0) (hT : 0 < T) (ν : Measure (ℕ × (Label × ℝ))) [IsProbabilityMeasure ν]
    (hdecor : (((PMF.uniformOfFintype (Fin (n+1))).toMeasure).prod (markMeasure δ)).map
      (decorateCellMark δ address) = (intervalTimeLaw T).prod ν) :
    (clockMeasure κ δ).map (fun sample => sortedPairedWord (mapWord (decorateCellMark δ address)
      (mergeWordFamily n (actualCellFamily n address sample)))) =
      (poissonWordLaw ((n+1 : ℝ≥0)*(κ*δ)) ((intervalTimeLaw T).prod ν)).map sortedPairedWord := by
  let L := ((PMF.uniformOfFintype (Fin (n+1))).toMeasure).prod (markMeasure δ)
  let P := poissonWordLaw ((n+1 : ℝ≥0)*(κ*δ)) L
  let D := decorateCellMark δ address
  let R := fun i => ({windowStage n i} ×ˢ (Set.univ : Set Mark))
  let split := splitFamilyMap (fun i => splitWord (R i)) n 0
  let F := actualCellFamily n address
  let K := fun w => sortedPairedWord (mapWord D (mergeWordFamily n w))
  have hD : Measurable D := measurable_decorateCellMark δ address
  have hK : Measurable K := measurable_sortedPairedWord.comp
    ((measurable_mapWord D hD).comp (measurable_mergeWordFamily n))
  have hF : Measurable F := (measurable_familyFromTuple n).comp
    (measurable_pi_lambda _ fun j =>
      (measurable_mapWord (Prod.mk j) measurable_prodMk_left).comp
        (measurable_takeWord.comp (measurable_pi_apply (address j))))
  have hsplit : Measurable split := measurable_splitFamilyMap _
    (fun i => measurable_splitWord (R i) ((measurableSet_singleton _).prod MeasurableSet.univ)) n 0
  have hfamily : (clockMeasure κ δ).map F = P.map split :=
    actualCellFamily_eq_global_split κ δ hκ hδ n address hi
  have hmapD : P.map (mapWord D) = poissonWordLaw ((n+1 : ℝ≥0)*(κ*δ)) ((intervalTimeLaw T).prod ν) := by
    change (poissonWordLaw _ L).map (mapWord D) = _
    rw [poissonWordLaw_mapWord _ L D hD,hdecor]
  have htime : ∀ᵐ w ∂P,Function.Injective (fun i => (D (w.2 i)).1) := by
    have h : ∀ᵐ v ∂P.map (mapWord D),Function.Injective (fun i => (v.2 i).1) := by
      rw [hmapD]
      exact poissonWord_timeInjective_ae _ T hT ν
    exact ae_of_ae_map (measurable_mapWord D hD).aemeasurable h
  have hrecombine : K ∘ split =ᵐ[P] sortedPairedWord ∘ mapWord D := by
    filter_upwards [htime] with w hw
    exact sorted_decorated_merge_split D R n 0 w hw
  calc
    _ = ((clockMeasure κ δ).map F).map K := (Measure.map_map hK hF).symm
    _ = (P.map split).map K := by rw [hfamily]
    _ = P.map (K ∘ split) := Measure.map_map hK hsplit
    _ = P.map (sortedPairedWord ∘ mapWord D) := Measure.map_congr hrecombine
    _ = (P.map (mapWord D)).map sortedPairedWord :=
      (Measure.map_map measurable_sortedPairedWord (measurable_mapWord D hD)).symm
    _ = _ := by rw [hmapD]
def actualClockWindowWord (δ : ℝ≥0) (C S : ℕ) [NeZero C] [NeZero S] (sample : Sample) :
    WordSigma (ℝ × (ℕ × (Label × ℝ))) :=
  let address := rectangularCellAddress C S (Nat.pos_of_ne_zero (NeZero.ne C)) (Nat.pos_of_ne_zero (NeZero.ne S))
  sortedPairedWord (mapWord (decorateCellMark δ address)
    (mergeWordFamily (C*S-1) (actualCellFamily (C*S-1) address sample)))
lemma actualClockWindowWord_law (κ δ : ℝ≥0) (hκ : 0 < κ) (hδ : 0 < δ)
    (C S : ℕ) [NeZero C] [NeZero S] :
    (clockMeasure κ δ).map (actualClockWindowWord δ C S) =
      (poissonWordLaw (((C : ℝ≥0)*κ)*((S : ℝ≥0)*δ))
        ((intervalTimeLaw ((S : ℝ≥0)*δ)).prod (columnPayloadLaw C))).map sortedPairedWord := by
  let hC : 0 < C := Nat.pos_of_ne_zero (NeZero.ne C)
  let hS : 0 < S := Nat.pos_of_ne_zero (NeZero.ne S)
  have h := actualCellFamily_collated_law κ δ hκ hδ (C*S-1)
    (rectangularCellAddress C S hC hS) (rectangularCellAddress_injective C S hC hS)
    ((S : ℝ≥0)*δ) (mul_pos (by exact_mod_cast hS) hδ) (columnPayloadLaw C)
    (rectangular_address_mark_law C S δ hδ)
  have hmean : (((C*S-1 : ℕ) : ℝ≥0)+1)*(κ*δ)=((C : ℝ≥0)*κ)*((S : ℝ≥0)*δ) := by
    simpa only [Nat.cast_add,Nat.cast_one] using rectangular_mean κ δ C S hC hS
  rw [hmean] at h
  exact h

def spanTimeLaw (a b : ℝ≥0) : Measure ℝ :=
  (intervalTimeLaw (b-a)).map (fun x : ℝ => x+(a : ℝ))
instance spanTimeLaw_probability (a b : ℝ≥0) : IsProbabilityMeasure (spanTimeLaw a b) :=
  Measure.isProbabilityMeasure_map (measurable_id.add_const (a : ℝ)).aemeasurable
lemma spanTimeLaw_normalized (a b : ℝ≥0) (hab : a<b) :
    spanTimeLaw a b=((b-a : ℝ≥0) : ℝ≥0∞)⁻¹ • (volume : Measure ℝ).restrict (Set.Ioc (a : ℝ) (b : ℝ)) := by
  rw [spanTimeLaw,intervalTimeLaw_normalized (b-a) (tsub_pos_iff_lt.mpr hab),
    Measure.map_smul,volume_restrict_Ioc_add b a hab.le]
lemma spanTimeLaw_restrict_left (a c b : ℝ≥0) (hac : a<c) (hcb : c<b) :
    (spanTimeLaw a b).restrict (Set.Ioc (0 : ℝ) (c : ℝ))=
      (((c-a)/(b-a) : ℝ≥0) : ℝ≥0∞) • spanTimeLaw a c := by
  have hi : Set.Ioc (0 : ℝ) (c : ℝ) ∩ Set.Ioc (a : ℝ) (b : ℝ)=Set.Ioc (a : ℝ) (c : ℝ) := by
    ext x
    simp only [Set.mem_inter_iff,Set.mem_Ioc]
    constructor
    · rintro ⟨⟨h0,hxc⟩,hax,hxb⟩
      exact ⟨hax,hxc⟩
    · rintro ⟨hax,hxc⟩
      exact ⟨⟨lt_of_le_of_lt a.2 hax,hxc⟩,hax,(lt_of_le_of_lt hxc (show (c : ℝ)<b from hcb)).le⟩
  rw [spanTimeLaw_normalized a b (hac.trans hcb),Measure.restrict_smul,
    Measure.restrict_restrict measurableSet_Ioc,hi,spanTimeLaw_normalized a c hac,smul_smul,
    ennreal_ratio_inv_cancel (c-a) (b-a) (tsub_pos_iff_lt.mpr hac) (tsub_pos_iff_lt.mpr (hac.trans hcb))]
lemma spanTimeLaw_restrict_right (a c b : ℝ≥0) (hac : a<c) (hcb : c<b) :
    (spanTimeLaw a b).restrict (Set.Ioc (0 : ℝ) (c : ℝ))ᶜ=
      (((b-c)/(b-a) : ℝ≥0) : ℝ≥0∞) • spanTimeLaw c b := by
  have hi : (Set.Ioc (0 : ℝ) (c : ℝ))ᶜ ∩ Set.Ioc (a : ℝ) (b : ℝ)=Set.Ioc (c : ℝ) (b : ℝ) := by
    ext x
    simp only [Set.mem_inter_iff,Set.mem_compl_iff,Set.mem_Ioc]
    constructor
    · rintro ⟨hn,hax,hxb⟩
      exact ⟨lt_of_not_ge (fun hxc => hn ⟨lt_of_le_of_lt a.2 hax,hxc⟩),hxb⟩
    · rintro ⟨hcx,hxb⟩
      exact ⟨fun h => (not_lt_of_ge h.2) hcx,lt_trans (show (a : ℝ)<c from hac) hcx,hxb⟩
  rw [spanTimeLaw_normalized a b (hac.trans hcb),Measure.restrict_smul,
    Measure.restrict_restrict measurableSet_Ioc.compl,hi,spanTimeLaw_normalized c b hcb,smul_smul,
    ennreal_ratio_inv_cancel (b-c) (b-a) (tsub_pos_iff_lt.mpr hcb) (tsub_pos_iff_lt.mpr (hac.trans hcb))]
def spanMarkedLaw {P : Type*} [MeasurableSpace P] (ν : Measure P) (a b : ℝ≥0) : Measure (ℝ × P) :=
  (spanTimeLaw a b).prod ν
instance spanMarkedLaw_probability {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (a b : ℝ≥0) : IsProbabilityMeasure (spanMarkedLaw ν a b) := by unfold spanMarkedLaw; infer_instance
lemma spanMarkedLaw_left {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (a c b : ℝ≥0) (hac : a<c) (hcb : c<b) :
    (spanMarkedLaw ν a b).restrict (Set.Ioc (0 : ℝ) (c : ℝ) ×ˢ (Set.univ : Set P))=
      (((c-a)/(b-a) : ℝ≥0) : ℝ≥0∞) • spanMarkedLaw ν a c := by
  rw [spanMarkedLaw,← Measure.restrict_prod_eq_prod_univ,spanTimeLaw_restrict_left a c b hac hcb,Measure.prod_smul_left]
  rfl
lemma spanMarkedLaw_right {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (a c b : ℝ≥0) (hac : a<c) (hcb : c<b) :
    (spanMarkedLaw ν a b).restrict (Set.Ioc (0 : ℝ) (c : ℝ) ×ˢ (Set.univ : Set P))ᶜ=
      (((b-c)/(b-a) : ℝ≥0) : ℝ≥0∞) • spanMarkedLaw ν c b := by
  have hc : (Set.Ioc (0 : ℝ) (c : ℝ) ×ˢ (Set.univ : Set P))ᶜ=
      (Set.Ioc (0 : ℝ) (c : ℝ))ᶜ ×ˢ (Set.univ : Set P) := by ext z; simp
  rw [hc,spanMarkedLaw,← Measure.restrict_prod_eq_prod_univ,spanTimeLaw_restrict_right a c b hac hcb,Measure.prod_smul_left]
  rfl
lemma spanWordLaw_split {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (κ a c b : ℝ≥0) (hκ : 0<κ) (hac : a<c) (hcb : c<b) :
    (poissonWordLaw (κ*(b-a)) (spanMarkedLaw ν a b)).map
      (splitWord (Set.Ioc (0 : ℝ) (c : ℝ) ×ˢ (Set.univ : Set P)))=
      (poissonWordLaw (κ*(c-a)) (spanMarkedLaw ν a c)).prod
        (poissonWordLaw (κ*(b-c)) (spanMarkedLaw ν c b)) := by
  have hD : 0<b-a := tsub_pos_iff_lt.mpr (hac.trans hcb)
  have hadd : (c-a)+(b-c)=b-a := by
    apply NNReal.eq
    simp only [NNReal.coe_add,NNReal.coe_sub hac.le,NNReal.coe_sub hcb.le,NNReal.coe_sub (hac.trans hcb).le]
    ring
  have hw : (c-a)/(b-a)+(b-c)/(b-a)=1 := by rw [← add_div,hadd,div_self hD.ne']
  have h := poissonWordLaw_split (κ*(b-a)) ((c-a)/(b-a)) ((b-c)/(b-a)) (mul_pos hκ hD) hw
    (spanMarkedLaw ν a b) (spanMarkedLaw ν a c) (spanMarkedLaw ν c b)
    (Set.Ioc (0 : ℝ) (c : ℝ) ×ˢ (Set.univ : Set P)) (measurableSet_Ioc.prod MeasurableSet.univ)
    (spanMarkedLaw_left ν a c b hac hcb) (spanMarkedLaw_right ν a c b hac hcb)
  simpa only [temporal_split_rate κ (b-a) (c-a) hD,temporal_split_rate κ (b-a) (b-c) hD] using h
def timeCut {n : ℕ} (cut : Fin (n+2) → ℝ≥0) (i : ℕ) : ℝ≥0 := cut ⟨min i (n+1),by omega⟩
lemma timeCut_index {n : ℕ} (cut : Fin (n+2) → ℝ≥0) (i : Fin (n+2)) : timeCut cut i.val=cut i := by
  unfold timeCut
  congr 1
  apply Fin.ext
  exact Nat.min_eq_left (by omega)
def timePartitionSource {P : Type*} [MeasurableSpace P] (ν : Measure P) (κ : ℝ≥0)
    {n : ℕ} (cut : Fin (n+2) → ℝ≥0) (i : ℕ) : Measure (WordSigma (ℝ × P)) :=
  poissonWordLaw (κ*(cut (Fin.last (n+1))-timeCut cut i))
    (spanMarkedLaw ν (timeCut cut i) (cut (Fin.last (n+1))))
def timePartitionPiece {P : Type*} [MeasurableSpace P] (ν : Measure P) (κ : ℝ≥0)
    {n : ℕ} (cut : Fin (n+2) → ℝ≥0) (i : ℕ) : Measure (WordSigma (ℝ × P)) :=
  poissonWordLaw (κ*(timeCut cut (i+1)-timeCut cut i)) (spanMarkedLaw ν (timeCut cut i) (timeCut cut (i+1)))
def timePartitionSplit {P : Type*} [MeasurableSpace P] {n : ℕ} (cut : Fin (n+2) → ℝ≥0) (i : ℕ) :
    WordSigma (ℝ × P) → WordSigma (ℝ × P) × WordSigma (ℝ × P) :=
  splitWord (Set.Ioc (0 : ℝ) (timeCut cut (i+1) : ℝ) ×ˢ (Set.univ : Set P))
lemma timePartition_factorization {P : Type*} [MeasurableSpace P] (ν : Measure P) [IsProbabilityMeasure ν]
    (κ : ℝ≥0) (hκ : 0<κ) (n : ℕ) (cut : Fin (n+2) → ℝ≥0) (hcut : StrictMono cut) :
    (timePartitionSource ν κ cut 0).map (splitFamilyMap (timePartitionSplit (P := P) cut) n 0)=
      familyPiLaw n (fun i : Fin (n+1) =>
        poissonWordLaw (κ*(cut i.succ-cut i.castSucc)) (spanMarkedLaw ν (cut i.castSucc) (cut i.succ))) := by
  letI (i : ℕ) : IsProbabilityMeasure (timePartitionSource ν κ cut i) := by
    unfold timePartitionSource; exact poissonWordLaw_probability _ _
  letI (i : ℕ) : IsProbabilityMeasure (timePartitionPiece ν κ cut i) := by
    unfold timePartitionPiece; exact poissonWordLaw_probability _ _
  rw [splitFamily_map_law (timePartitionSource ν κ cut) (timePartitionPiece ν κ cut)
    (timePartitionSplit (P := P) cut)
    (fun i => measurable_splitWord _ (measurableSet_Ioc.prod MeasurableSet.univ)) n 0 (by
      intro i _ hi
      have hac : timeCut cut i<timeCut cut (i+1) := by
        apply hcut
        change min i (n+1) < min (i+1) (n+1)
        omega
      have hcb : timeCut cut (i+1)<cut (Fin.last (n+1)) := by
        apply hcut
        change min (i+1) (n+1) < n+1
        omega
      exact spanWordLaw_split ν κ _ _ _ hκ hac hcb)]
  apply splitFamilyLaw_eq_familyPiLaw
  · intro i
    simp only [Nat.zero_add,timePartitionPiece]
    rw [show timeCut cut i.val=cut i.castSucc.castSucc from timeCut_index cut i.castSucc.castSucc,
      show timeCut cut (i.val+1)=cut i.castSucc.succ from timeCut_index cut i.castSucc.succ]
  · simp only [Nat.zero_add,timePartitionSource]
    rw [show timeCut cut n=cut (Fin.last n).castSucc from timeCut_index cut (Fin.last n).castSucc]
    rfl
lemma splitWord_left_support {M : Type*} [MeasurableSpace M] (R : Set M) (w : WordSigma M)
    (x : M) (hx : x ∈ List.ofFn (splitWord R w).1.2) : x ∈ R := by
  classical
  obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hx
  change w.2 (leftLabelEnum (Finset.univ.filter (fun j => w.2 j ∈ R)) i).val ∈ R
  exact (Finset.mem_filter.mp (leftLabelEnum (Finset.univ.filter (fun j => w.2 j ∈ R)) i).property).2
lemma splitWord_right_support {M : Type*} [MeasurableSpace M] (R : Set M) (w : WordSigma M)
    (x : M) (hx : x ∈ List.ofFn (splitWord R w).2.2) : x ∉ R := by
  classical
  obtain ⟨i,rfl⟩ := List.mem_ofFn.mp hx
  change w.2 (rightLabelEnum (Finset.univ.filter (fun j => w.2 j ∈ R)) i).val ∉ R
  intro hx
  exact (rightLabelEnum (Finset.univ.filter (fun j => w.2 j ∈ R)) i).property (Finset.mem_filter.mpr ⟨Finset.mem_univ _,hx⟩)
open scoped Classical in
lemma splitWord_filter_perms {M : Type*} [MeasurableSpace M] (R : Set M) (w : WordSigma M) :
    (List.ofFn (splitWord R w).1.2).Perm ((List.ofFn w.2).filter (fun x => decide (x ∈ R))) ∧
    (List.ofFn (splitWord R w).2.2).Perm ((List.ofFn w.2).filter (fun x => decide (x ∉ R))) := by
  classical
  have hll : (List.ofFn (splitWord R w).1.2).filter (fun x => decide (x ∈ R))=List.ofFn (splitWord R w).1.2 := by
    apply List.filter_eq_self.mpr
    intro x hx
    simpa only [decide_eq_true_eq] using splitWord_left_support R w x hx
  have hlr : (List.ofFn (splitWord R w).2.2).filter (fun x => decide (x ∈ R))=[] := by
    apply List.filter_eq_nil_iff.mpr
    intro x hx
    simp [splitWord_right_support R w x hx]
  have hrl : (List.ofFn (splitWord R w).1.2).filter (fun x => decide (x ∉ R))=[] := by
    apply List.filter_eq_nil_iff.mpr
    intro x hx
    simp [splitWord_left_support R w x hx]
  have hrr : (List.ofFn (splitWord R w).2.2).filter (fun x => decide (x ∉ R))=List.ofFn (splitWord R w).2.2 := by
    apply List.filter_eq_self.mpr
    intro x hx
    simpa only [decide_eq_true_eq] using splitWord_right_support R w x hx
  constructor
  · simpa only [List.filter_append,hll,hlr,List.append_nil] using
      List.Perm.filter (fun x => decide (x ∈ R)) (splitWord_lists_perm R w)
  · simpa only [List.filter_append,hrl,hrr,List.nil_append] using
      List.Perm.filter (fun x => decide (x ∉ R)) (splitWord_lists_perm R w)
lemma splitWord_perm {M : Type*} [MeasurableSpace M] (R : Set M) (w v : WordSigma M)
    (hp : (List.ofFn w.2).Perm (List.ofFn v.2)) :
    (List.ofFn (splitWord R w).1.2).Perm (List.ofFn (splitWord R v).1.2) ∧
    (List.ofFn (splitWord R w).2.2).Perm (List.ofFn (splitWord R v).2.2) := by
  classical
  constructor
  · exact (splitWord_filter_perms R w).1.trans
      ((List.Perm.filter (fun x => decide (x ∈ R)) hp).trans (splitWord_filter_perms R v).1.symm)
  · exact (splitWord_filter_perms R w).2.trans
      ((List.Perm.filter (fun x => decide (x ∉ R)) hp).trans (splitWord_filter_perms R v).2.symm)
def familyCounts {M : Type*} : (n : ℕ) → SplitFamily (WordSigma M) n → SplitFamily ℕ n
  | 0 => fun w => w.1
  | n+1 => fun w => (w.1.1,familyCounts n w.2)
lemma measurable_familyCounts {M : Type*} [MeasurableSpace M] (n : ℕ) : Measurable (familyCounts (M := M) n) := by
  induction n with
  | zero => exact measurable_wordCount
  | succ n ih => exact (measurable_wordCount.comp measurable_fst).prodMk (ih.comp measurable_snd)
lemma familyCounts_split_perm {M : Type*} [MeasurableSpace M] (R : ℕ → Set M)
    (n k : ℕ) (w v : WordSigma M) (hp : (List.ofFn w.2).Perm (List.ofFn v.2)) :
    familyCounts n (splitFamilyMap (fun i => splitWord (R i)) n k w)=
      familyCounts n (splitFamilyMap (fun i => splitWord (R i)) n k v) := by
  induction n generalizing k w v with
  | zero =>
    change w.1=v.1
    simpa only [List.length_ofFn] using hp.length_eq
  | succ n ih =>
    have hs := splitWord_perm (R k) w v hp
    apply Prod.ext
    · simpa only [familyCounts,splitFamilyMap,List.length_ofFn] using hs.1.length_eq
    · exact ih (k+1) (splitWord (R k) w).2 (splitWord (R k) v).2 hs.2
lemma familyCounts_split_sorted {P : Type*} [MeasurableSpace P] (R : ℕ → Set (ℝ × P))
    (n k : ℕ) (w : WordSigma (ℝ × P)) :
    familyCounts n (splitFamilyMap (fun i => splitWord (R i)) n k (sortedPairedWord w))=
      familyCounts n (splitFamilyMap (fun i => splitWord (R i)) n k w) :=
  familyCounts_split_perm R n k (sortedPairedWord w) w (sortedPairedWord_list_perm w)
lemma poissonWordLaw_count {M : Type*} [MeasurableSpace M] (rate : ℝ≥0) (ν : Measure M) [IsProbabilityMeasure ν] :
    (poissonWordLaw rate ν).map (fun w => w.1)=poissonMeasure rate := by
  rw [← countReservoir_map_word rate ν,Measure.map_map measurable_wordCount measurable_takeWord]
  change ((poissonMeasure rate).prod (iidLaw ν)).map Prod.fst=poissonMeasure rate
  simp only [Measure.map_fst_prod,measure_univ,one_smul]
lemma familyPiLaw_probability {W : Type*} [MeasurableSpace W] (n : ℕ) (μ : Fin (n+1) → Measure W)
    [∀ i,IsProbabilityMeasure (μ i)] : IsProbabilityMeasure (familyPiLaw n μ) := by
  rw [← familyFromTuple_map_pi n μ]
  exact Measure.isProbabilityMeasure_map (measurable_familyFromTuple n).aemeasurable
lemma familyCounts_map_familyPiLaw {M : Type*} [MeasurableSpace M] (n : ℕ)
    (μ : Fin (n+1) → Measure (WordSigma M)) [∀ i,IsProbabilityMeasure (μ i)] :
    (familyPiLaw n μ).map (familyCounts n)=familyPiLaw n (fun i => (μ i).map (fun w => w.1)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    letI : IsProbabilityMeasure (familyPiLaw n (fun i => μ i.succ)) := familyPiLaw_probability _ _
    change ((μ 0).prod (familyPiLaw n (fun i => μ i.succ))).map
      (Prod.map (fun w => w.1) (familyCounts n))=_
    rw [← Measure.map_prod_map _ _ measurable_wordCount (measurable_familyCounts n),ih]
    rfl
lemma measurable_actualClockWindowWord (δ : ℝ≥0) (C S : ℕ) [NeZero C] [NeZero S] :
    Measurable (actualClockWindowWord δ C S) := by
  unfold actualClockWindowWord
  exact measurable_sortedPairedWord.comp ((measurable_mapWord _ (measurable_decorateCellMark _ _)).comp
    ((measurable_mergeWordFamily _).comp ((measurable_familyFromTuple _).comp
      (measurable_pi_lambda _ fun j => (measurable_mapWord (Prod.mk j) measurable_prodMk_left).comp
        (measurable_takeWord.comp (measurable_pi_apply _))))))
def actualClockPartitionCounts (δ : ℝ≥0) (C S : ℕ) [NeZero C] [NeZero S]
    (n : ℕ) (cut : Fin (n+2) → ℝ≥0) (sample : Sample) : SplitFamily ℕ n :=
  familyCounts n (splitFamilyMap (timePartitionSplit (P := ℕ × (Label × ℝ)) cut) n 0 (actualClockWindowWord δ C S sample))
theorem markedClock_independentIncrements (κ δ : ℝ≥0) (hκ : 0<κ) (hδ : 0<δ)
    (C S : ℕ) [NeZero C] [NeZero S] (n : ℕ) (cut : Fin (n+2) → ℝ≥0) (hcut : StrictMono cut)
    (hzero : cut 0=0) (hlast : cut (Fin.last (n+1))=(S : ℝ≥0)*δ) :
    (clockMeasure κ δ).map (actualClockPartitionCounts δ C S n cut)=
      familyPiLaw n (fun i : Fin (n+1) => poissonMeasure ((C : ℝ≥0)*κ*(cut i.succ-cut i.castSucc))) := by
  let ν := columnPayloadLaw C
  let Λ : ℝ≥0 := (C : ℝ≥0)*κ
  have hΛ : 0<Λ := mul_pos (by exact_mod_cast Nat.pos_of_ne_zero (NeZero.ne C)) hκ
  let f : WordSigma (ℝ × (ℕ × (Label × ℝ))) → SplitFamily ℕ n :=
    fun w => familyCounts n (splitFamilyMap (timePartitionSplit (P := ℕ × (Label × ℝ)) cut) n 0 w)
  have hs : Measurable (splitFamilyMap (timePartitionSplit (P := ℕ × (Label × ℝ)) cut) n 0) :=
    measurable_splitFamilyMap _ (fun i => measurable_splitWord _ (measurableSet_Ioc.prod MeasurableSet.univ)) n 0
  have hf : Measurable f := (measurable_familyCounts n).comp hs
  have he : f ∘ sortedPairedWord=f := by
    funext w
    exact familyCounts_split_sorted
      (fun i => Set.Ioc (0 : ℝ) (timeCut cut (i+1) : ℝ) ×ˢ (Set.univ : Set (ℕ × (Label × ℝ)))) n 0 w
  have hsource : timePartitionSource ν Λ cut 0=
      poissonWordLaw (Λ*((S : ℝ≥0)*δ)) ((intervalTimeLaw ((S : ℝ≥0)*δ)).prod ν) := by
    have hs0 : timeCut cut 0=0 := (timeCut_index cut (0 : Fin (n+2))).trans hzero
    unfold timePartitionSource
    rw [hs0,hlast,tsub_zero]
    simp only [spanMarkedLaw,spanTimeLaw,tsub_zero,NNReal.coe_zero,add_zero,Measure.map_id]
    change poissonWordLaw _ (((intervalTimeLaw _).map id).prod ν)=_
    rw [Measure.map_id]
  have hcounts : (timePartitionSource ν Λ cut 0).map f=
      familyPiLaw n (fun i : Fin (n+1) => poissonMeasure (Λ*(cut i.succ-cut i.castSucc))) := by
    letI (i : Fin (n+1)) : IsProbabilityMeasure
        (poissonWordLaw (Λ*(cut i.succ-cut i.castSucc)) (spanMarkedLaw ν (cut i.castSucc) (cut i.succ))) :=
      poissonWordLaw_probability _ _
    change (timePartitionSource ν Λ cut 0).map
      ((familyCounts n) ∘ splitFamilyMap (timePartitionSplit (P := ℕ × (Label × ℝ)) cut) n 0)=_
    rw [← Measure.map_map (measurable_familyCounts n) hs,timePartition_factorization ν Λ hΛ n cut hcut,
      familyCounts_map_familyPiLaw]
    congr 1
    funext i
    exact poissonWordLaw_count _ _
  change (clockMeasure κ δ).map (f ∘ actualClockWindowWord δ C S)=_
  rw [← Measure.map_map hf (measurable_actualClockWindowWord δ C S),actualClockWindowWord_law κ δ hκ hδ C S,
    Measure.map_map hf measurable_sortedPairedWord,he]
  change (poissonWordLaw (Λ*((S : ℝ≥0)*δ)) ((intervalTimeLaw ((S : ℝ≥0)*δ)).prod ν)).map f=_
  rw [← hsource]
  exact hcounts

def shiftClockSample (offset : ℕ) (sample : Sample) : Sample :=
  fun cell => sample (offset+cell.1,cell.2)
lemma measurable_shiftClockSample (offset : ℕ) : Measurable (shiftClockSample offset) :=
  measurable_pi_lambda _ fun cell => measurable_pi_apply (offset+cell.1,cell.2)
lemma clockMeasure_shift (κ δ : ℝ≥0) (offset : ℕ) :
    (clockMeasure κ δ).map (shiftClockSample offset)=clockMeasure κ δ := by
  have hi : Function.Injective (fun cell : Cell => (offset+cell.1,cell.2)) := by
    intro a b h
    apply Prod.ext
    · have hh := congrArg Prod.fst h
      dsimp only at hh
      omega
    · simpa only using congrArg (fun c : Cell => c.2) h
  change (Measure.infinitePi (fun _ : Cell => cellMeasure κ δ)).map
    (fun sample => fun cell : Cell => sample (offset+cell.1,cell.2))=_
  rw [Measure.map_infinitePi_infinitePi_of_inj (P := fun _ : Cell => cellMeasure κ δ) hi]
  rfl
theorem markedClock_shifted_independentIncrements (κ δ : ℝ≥0) (hκ : 0<κ) (hδ : 0<δ)
    (offset C S : ℕ) [NeZero C] [NeZero S] (n : ℕ) (cut : Fin (n+2) → ℝ≥0)
    (hcut : StrictMono cut) (hzero : cut 0=0) (hlast : cut (Fin.last (n+1))=(S : ℝ≥0)*δ) :
    (clockMeasure κ δ).map (actualClockPartitionCounts δ C S n cut ∘ shiftClockSample offset)=
      familyPiLaw n (fun i : Fin (n+1) => poissonMeasure ((C : ℝ≥0)*κ*(cut i.succ-cut i.castSucc))) := by
  have hf : Measurable (actualClockPartitionCounts δ C S n cut) :=
    (measurable_familyCounts n).comp ((measurable_splitFamilyMap _
      (fun i => measurable_splitWord _ (measurableSet_Ioc.prod MeasurableSet.univ)) n 0).comp
        (measurable_actualClockWindowWord δ C S))
  rw [← Measure.map_map hf (measurable_shiftClockSample offset),clockMeasure_shift]
  exact markedClock_independentIncrements κ δ hκ hδ C S n cut hcut hzero hlast

section FiniteClockThinning
open FinitePushedRateJumpProcess FinitePushedRateJumpProcessClock Classical
variable {A State : Type*} [Fintype A] [Nonempty A] [MeasurableSpace A]
  [MeasurableSingletonClass A] [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State]
def finiteClockIntensity (A : Type*) [Fintype A] (rPlus : ℝ≥0) : ℝ≥0 := (Fintype.card A : ℝ≥0)*rPlus
lemma finiteClockIntensity_positive (rPlus : ℝ≥0) (hp : 0<rPlus) : 0<finiteClockIntensity A rPlus := by
  change (0 : ℝ)<(Fintype.card A : ℝ)*(rPlus : ℝ)
  exact FiniteAddressThinning.proposalIntensity_positive (A := A) rPlus hp
def finiteClockProposalLaw (A : Type*) [Fintype A] [Nonempty A] [MeasurableSpace A]
    [MeasurableSingletonClass A] (rPlus : ℝ≥0) : Measure (ℕ → ℝ × (A × ℝ)) :=
  iidLaw ((expMeasure (finiteClockIntensity A rPlus : ℝ)).prod (FiniteAddressThinning.law A))
def finiteClockConsume (system : RateSystem State) (r : State → A → ℝ) (d : State → A → State) (rPlus : ℝ≥0)
    (z : State × (ℕ → ℝ × (A × ℝ))) : (State × ℝ) × (ℕ → ℝ × (A × ℝ)) :=
  if system.stopped z.1 then ((z.1,(finiteClockIntensity A rPlus : ℝ)*(z.2 0).1),iidDrop 1 z.2)
  else (FirstAccepted.normalize (system.exitIntensity z.1)
    (FirstAccepted.output (FiniteAddressThinning.accepted (r z.1) rPlus)
      (FiniteAddressThinning.destination (d z.1)) z.2),
    iidDrop (FirstAccepted.index (FiniteAddressThinning.accepted (r z.1) rPlus) z.2+1) z.2)
lemma measurable_finiteClockConsume (system : RateSystem State) (r : State → A → ℝ)
    (d : State → A → State) (rPlus : ℝ≥0) : Measurable (finiteClockConsume system r d rPlus) := by
  apply measurable_from_prod_countable_right
  intro state
  by_cases ht : system.stopped state
  · simpa only [finiteClockConsume,if_pos ht] using
      (measurable_const.prodMk (measurable_const.mul (measurable_pi_apply 0).fst)).prodMk
        (measurable_iidDrop (A := ℝ × (A × ℝ)) 1)
  · have ha := FiniteAddressThinning.measurable_accepted (r state) (rPlus : ℝ)
    have hd := FiniteAddressThinning.measurable_destination (d state)
    have ho := (FirstAccepted.measurable_normalize (system.exitIntensity state)).comp
      (FirstAccepted.measurable_output _ ha _ hd)
    have htail := measurable_iidDrop_random (FirstAccepted.measurable_index _ ha)
    simpa only [finiteClockConsume,if_neg ht,Function.comp_def] using ho.prodMk htail
lemma finiteClockConsume_preserves (system : RateSystem State) (r : State → A → ℝ)
    (d : State → A → State) (rPlus : ℝ≥0) (G : State → Prop)
    (hd : ∀ state,G state → ∀ a,G (d state a)) (state : State)
    (sample : ℕ → ℝ × (A × ℝ)) (hg : G state) :
    G (finiteClockConsume system r d rPlus (state,sample)).1.1 := by
  by_cases ht : system.stopped state
  · simpa only [finiteClockConsume,if_pos ht] using hg
  · simp only [finiteClockConsume,if_neg ht,FirstAccepted.normalize,FirstAccepted.output,FiniteAddressThinning.destination]
    exact hd state hg _
theorem finiteClock_thinningLaw (system : RateSystem State) (r : State → A → ℝ)
    (d : State → A → State) (rPlus : ℝ≥0) (hp : 0<rPlus) (G : State → Prop) (initial : State) (hi : G initial)
    (hd : ∀ state,G state → ∀ a,G (d state a))
    (hr0 : ∀ state,G state → ¬ system.stopped state → ∀ a,0≤r state a)
    (hr1 : ∀ state,G state → ¬ system.stopped state → ∀ a,r state a≤rPlus)
    (hpush : ∀ state,G state → ¬ system.stopped state → ∀ next,
      FiniteAddressThinning.pushed (r state) (d state) next=system.rate state next) :
    ((finiteClockProposalLaw A rPlus).map (FiniteConsumption.sequence (finiteClockConsume system r d rPlus) initial)=
      seededJumpMeasure system initial) ∧
    (∀ T : ℝ≥0,(finiteClockProposalLaw A rPlus).map (streamRenewalMarkedWord (T : ℝ))=
      (poissonWordLaw (finiteClockIntensity A rPlus*T)
        ((intervalTimeLaw T).prod (FiniteAddressThinning.law A))).map sortedPairedWord) := by
  let Λ := finiteClockIntensity A rPlus
  have hΛ : 0<Λ := finiteClockIntensity_positive rPlus hp
  let P := finiteClockProposalLaw A rPlus
  let consume := finiteClockConsume system r d rPlus
  letI : IsProbabilityMeasure (expMeasure (Λ : ℝ)) := isProbabilityMeasure_expMeasure hΛ
  letI : IsProbabilityMeasure P := by
    change IsProbabilityMeasure (iidLaw ((expMeasure (Λ : ℝ)).prod (FiniteAddressThinning.law A)))
    infer_instance
  have hblock : ∀ state,G state → P.map (fun sample => consume (state,sample))=
      ((system.jumpRow state).toMeasure.prod (expMeasure 1)).prod P := by
    intro state hg
    by_cases ht : system.stopped state
    · rw [system.jumpRow_stopped ht,PMF.toMeasure_pure]
      simpa only [P,consume,finiteClockProposalLaw,finiteClockConsume,if_pos ht,Λ] using
        stopped_block_law (Λ : ℝ) hΛ (FiniteAddressThinning.law A) state
    · obtain ⟨q,hq1,hqmass,hscale,_,hpos⟩ :=
        FiniteAddressThinning.rateSystem_mark_data system state ht (r state) rPlus hp
          (hr0 state hg ht) (hr1 state hg ht) (d state) (hpush state hg ht)
      have hscale' : (Λ : ℝ)*(1-(q : ℝ))=system.exitIntensity state := by
        simpa only [Λ,finiteClockIntensity,NNReal.coe_mul,NNReal.coe_natCast,
          FiniteAddressThinning.proposalIntensity] using hscale
      have hb := FirstAccepted.one_block Λ q hΛ hq1 (system.exitIntensity state)
        (system.exitIntensity_positive ht) hscale' (FiniteAddressThinning.law A)
        (FiniteAddressThinning.accepted (r state) rPlus)
        (FiniteAddressThinning.measurable_accepted (r state) rPlus) hpos hqmass
        (FiniteAddressThinning.destination (d state)) (FiniteAddressThinning.measurable_destination (d state))
        (system.jumpRow state).toMeasure
        (ENNReal.ofReal (system.exitIntensity state/FiniteAddressThinning.proposalIntensity A rPlus))
        (fun U hU => FiniteAddressThinning.rateSystem_mark_factor system state ht
          (r state) rPlus hp (hr0 state hg ht) (hr1 state hg ht) (d state) (hpush state hg ht) U hU)
      simpa only [P,consume,finiteClockProposalLaw,finiteClockConsume,if_neg ht,Λ] using hb
  constructor
  · exact FiniteConsumption.sequence_law P system consume (measurable_finiteClockConsume system r d rPlus)
      G initial hi (fun state sample hg => finiteClockConsume_preserves system r d rPlus G hd state sample hg) hblock
  · intro T
    exact streamRenewalMarkedWord_law Λ T hΛ (FiniteAddressThinning.law A)
end FiniteClockThinning

end
end CountableMarkedLocalClocks
end Foundation.Rung0

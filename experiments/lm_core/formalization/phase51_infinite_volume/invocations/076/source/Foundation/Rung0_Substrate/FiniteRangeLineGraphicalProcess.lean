/-
Phase51: deterministic finite-range replay infrastructure. Probability-one
barrier existence and the all-time construction are separate obligations.
-/
import Foundation.Rung0_Substrate.CountableMarkedLocalClocks
import Mathlib.MeasureTheory.Function.Floor

namespace Foundation.Rung0
namespace FiniteRangeLineGraphicalProcess

open MeasureTheory ProbabilityTheory Filter Set
open Classical
open scoped BigOperators ENNReal NNReal Topology

noncomputable section

abbrev Configuration (Alphabet : Type*) := ℕ → Alphabet

def InFootprint (center coordinate : ℕ) : Prop :=
  coordinate ≤ center + 1 ∧ center ≤ coordinate + 1

/-- Structural read/write constraints only. No success, finite influence,
existence, convergence or path-law conclusion is part of this interface. -/
structure RadiusOneRule (Alphabet Mark : Type*) where
  update : ℕ → Mark → Configuration Alphabet → Configuration Alphabet
  unchanged : ∀ center mark state coordinate,
    ¬ InFootprint center coordinate → update center mark state coordinate = state coordinate
  reads : ∀ center mark state other,
    (∀ coordinate, InFootprint center coordinate → state coordinate = other coordinate) →
    ∀ coordinate, InFootprint center coordinate →
      update center mark state coordinate = update center mark other coordinate

variable {Alphabet Mark : Type*}

def PrefixAgree (boundary : ℕ) (state other : Configuration Alphabet) : Prop :=
  ∀ coordinate, coordinate ≤ boundary → state coordinate = other coordinate

def replay (rule : RadiusOneRule Alphabet Mark) (state : Configuration Alphabet)
    (events : List (ℕ × Mark)) : Configuration Alphabet :=
  events.foldl (fun current event => rule.update event.1 event.2 current) state

theorem update_prefix_local (rule : RadiusOneRule Alphabet Mark)
    {boundary center : ℕ} (hcenter : center < boundary) (mark : Mark)
    {state other : Configuration Alphabet} (hagree : PrefixAgree boundary state other) :
    PrefixAgree boundary (rule.update center mark state) (rule.update center mark other) := by
  intro coordinate hc
  by_cases hfoot : InFootprint center coordinate
  · apply rule.reads center mark state other
    · intro j hj
      exact hagree j (by rcases hj with ⟨hj, _⟩; omega)
    · exact hfoot
  · rw [rule.unchanged center mark state coordinate hfoot,
      rule.unchanged center mark other coordinate hfoot]
    exact hagree coordinate hc

theorem update_right_inert (rule : RadiusOneRule Alphabet Mark)
    {boundary center : ℕ} (hcenter : boundary + 1 < center) (mark : Mark)
    (state : Configuration Alphabet) :
    PrefixAgree boundary (rule.update center mark state) state := by
  intro coordinate hc
  apply rule.unchanged
  unfold InFootprint
  omega

/-- An actual radius-one footprint crossing a cut requires one of the two
centers excluded by the barrier. One inactive center would not suffice. -/
theorem footprint_crossing_requires_barrier_center
    (boundary center left right : ℕ) (hleft : left ≤ boundary) (hright : boundary < right)
    (hl : InFootprint center left) (hr : InFootprint center right) :
    center = boundary ∨ center = boundary + 1 := by
  rcases hl with ⟨_, hl⟩
  rcases hr with ⟨hr, _⟩
  omega

theorem replay_prefix_filter (rule : RadiusOneRule Alphabet Mark)
    (boundary : ℕ) (events : List (ℕ × Mark))
    (hinactive : ∀ event ∈ events, event.1 ≠ boundary ∧ event.1 ≠ boundary + 1)
    {state other : Configuration Alphabet} (hagree : PrefixAgree boundary state other) :
    PrefixAgree boundary (replay rule state events)
      (replay rule other (events.filter (fun event => event.1 < boundary))) := by
  induction events generalizing state other with
  | nil => exact hagree
  | cons event tail ih =>
    have he := hinactive event (by simp)
    have ht : ∀ e ∈ tail, e.1 ≠ boundary ∧ e.1 ≠ boundary + 1 :=
      fun e h => hinactive e (by simp [h])
    by_cases hleft : event.1 < boundary
    · simp only [replay, List.foldl_cons, List.filter_cons, hleft, decide_true, Bool.true_eq,
        if_true]
      exact ih ht (update_prefix_local rule hleft event.2 hagree)
    · have hright : boundary + 1 < event.1 := by omega
      have hnew : PrefixAgree boundary (rule.update event.1 event.2 state) other := by
        intro coordinate hc
        exact (update_right_inert rule hright event.2 state coordinate hc).trans
          (hagree coordinate hc)
      simp only [replay, List.foldl_cons, List.filter_cons, hleft, decide_false, Bool.false_eq,
        if_false]
      exact ih ht hnew

/-- Replay consistency is an equality of the actual local updates, not an
assumed graph-separation or convergence property. -/
theorem finiteReplay_barrier_consistent (rule : RadiusOneRule Alphabet Mark)
    (boundary : ℕ) (events : List (ℕ × Mark))
    (hinactive : ∀ event ∈ events, event.1 ≠ boundary ∧ event.1 ≠ boundary + 1)
    (state : Configuration Alphabet) :
    PrefixAgree boundary (replay rule state events)
      (replay rule state (events.filter (fun event => event.1 < boundary))) ∧
    (∀ center left right, left ≤ boundary → boundary < right →
      InFootprint center left → InFootprint center right →
      center = boundary ∨ center = boundary + 1) :=
  ⟨replay_prefix_filter rule boundary events hinactive (fun _ _ => rfl),
    footprint_crossing_requires_barrier_center boundary⟩

/-! ## Two-center barriers from the explicit independent clock product -/

open CountableMarkedLocalClocks

def Barrier (sample : Sample) (slab boundary : ℕ) : Prop :=
  count sample (boundary, slab) = 0 ∧ count sample (boundary + 1, slab) = 0

def barrierEvent (slab pair : ℕ) : Set Sample := {sample | Barrier sample slab (2 * pair)}

theorem measurableSet_barrierEvent (slab pair : ℕ) : MeasurableSet (barrierEvent slab pair) := by
  exact (measurableSet_singleton 0 |>.preimage (measurable_count (2 * pair, slab))).inter
    (measurableSet_singleton 0 |>.preimage (measurable_count (2 * pair + 1, slab)))

theorem barrier_probability (rate duration : ℝ≥0) (slab pair : ℕ) :
    clockMeasure rate duration (barrierEvent slab pair) =
      ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0))) ^ 2 := by
  have hi := (clock_counts_independent rate duration).indepFun
    (show (2 * pair, slab) ≠ (2 * pair + 1, slab) by intro h; have := congrArg Prod.fst h; omega)
  have hm := hi.measure_inter_preimage_eq_mul {0} {0}
    (measurableSet_singleton 0) (measurableSet_singleton 0)
  change clockMeasure rate duration (barrierEvent slab pair) = _ at hm
  rw [show (fun sample => count sample (2 * pair, slab)) ⁻¹' ({0} : Set ℕ) =
      {sample | count sample (2 * pair, slab) = 0} by rfl,
    show (fun sample => count sample (2 * pair + 1, slab)) ⁻¹' ({0} : Set ℕ) =
      {sample | count sample (2 * pair + 1, slab) = 0} by rfl,
    inactive_cell_probability, inactive_cell_probability] at hm
  simpa only [pow_two] using hm

theorem barrierEvents_independent (rate duration : ℝ≥0) (slab : ℕ) :
    iIndepSet (barrierEvent slab) (clockMeasure rate duration) := by
  classical
  let embed : ℕ × Fin 2 → Cell := fun index => (2 * index.1 + index.2.val, slab)
  have hinj : Function.Injective embed := by
    rintro ⟨i, k⟩ ⟨j, l⟩ h
    have he := congrArg Prod.fst h
    dsimp [embed] at he
    have hk := k.isLt
    have hl := l.isLt
    apply Prod.ext
    · omega
    · apply Fin.ext
      change k.val = l.val
      omega
  have hi := (clock_counts_independent rate duration).precomp hinj
  apply (iIndepSet_iff_meas_biInter (measurableSet_barrierEvent slab)).mpr
  intro indices
  have h := hi.measure_inter_preimage_eq_mul (indices ×ˢ Finset.univ)
    (sets := fun _ => ({0} : Set ℕ)) (fun _ _ => measurableSet_singleton 0)
  have hset : (⋂ index ∈ indices ×ˢ Finset.univ,
      (fun sample => count sample (embed index)) ⁻¹' ({0} : Set ℕ)) =
      ⋂ i ∈ indices, barrierEvent slab i := by
    ext sample
    simp only [Set.mem_iInter, Finset.mem_product, Finset.mem_univ, and_true,
      Set.mem_preimage, Set.mem_singleton_iff]
    constructor
    · intro hall i hi
      exact ⟨hall (i, 0) hi, hall (i, 1) hi⟩
    · intro hall index hi
      rcases index with ⟨i, k⟩
      fin_cases k
      · exact (hall i hi).1
      · exact (hall i hi).2
  rw [hset] at h
  rw [h]
  rw [Finset.prod_product]
  apply Finset.prod_congr rfl
  intro i _
  rw [Fin.prod_univ_two, barrier_probability]
  change clockMeasure rate duration {sample | count sample (2 * i + 0, slab) = 0} *
    clockMeasure rate duration {sample | count sample (2 * i + 1, slab) = 0} = _
  rw [inactive_cell_probability, inactive_cell_probability, pow_two]

theorem barriers_unbounded_oneSlab_ae (rate duration : ℝ≥0) (slab : ℕ) :
    ∀ᵐ sample ∂clockMeasure rate duration, ∀ bound : ℕ,
      ∃ boundary, bound ≤ boundary ∧ Barrier sample slab boundary := by
  have hsum : (∑' pair, clockMeasure rate duration (barrierEvent slab pair)) = ∞ := by
    simp_rw [barrier_probability]
    exact ENNReal.tsum_const_eq_top_of_ne_zero (by positivity)
  have hmeasure := measure_limsup_eq_one (measurableSet_barrierEvent slab)
    (barrierEvents_independent rate duration slab) hsum
  have hae : ∀ᵐ sample ∂clockMeasure rate duration, sample ∈ atTop.limsup (barrierEvent slab) :=
    (mem_ae_iff_prob_eq_one (MeasurableSet.measurableSet_limsup
      (measurableSet_barrierEvent slab))).mpr hmeasure
  filter_upwards [hae] with sample hs
  rw [mem_limsup_iff_frequently_mem, Filter.frequently_atTop] at hs
  intro bound
  obtain ⟨pair, hbound, hpair⟩ := hs bound
  exact ⟨2 * pair, by omega, hpair⟩

/-- One probability-one event has arbitrarily far two-center barriers in every slab. -/
theorem barriers_unbounded_ae (rate duration : ℝ≥0) :
    ∀ᵐ sample ∂clockMeasure rate duration, ∀ slab bound : ℕ,
      ∃ boundary, bound ≤ boundary ∧ Barrier sample slab boundary := by
  rw [ae_all_iff]
  exact barriers_unbounded_oneSlab_ae rate duration

def BarrierUpTo (sample : Sample) (slabs boundary : ℕ) : Prop :=
  ∀ slab < slabs, Barrier sample slab boundary

def barrierUpToEvent (slabs pair : ℕ) : Set Sample :=
  {sample | BarrierUpTo sample slabs (2 * pair)}

theorem measurableSet_barrierUpToEvent (slabs pair : ℕ) :
    MeasurableSet (barrierUpToEvent slabs pair) := by
  simpa only [barrierUpToEvent, BarrierUpTo, barrierEvent, Set.setOf_forall] using
    (MeasurableSet.iInter fun slab => MeasurableSet.iInter fun (_ : slab < slabs) =>
      measurableSet_barrierEvent slab pair)

theorem barrierUpTo_inter_probability (rate duration : ℝ≥0) (slabs : ℕ)
    (indices : Finset ℕ) :
    clockMeasure rate duration (⋂ pair ∈ indices, barrierUpToEvent slabs pair) =
      ∏ _pair ∈ indices, ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0))) ^ (2 * slabs) := by
  classical
  let embed : ℕ × (Fin 2 × Fin slabs) → Cell :=
    fun index => (2 * index.1 + index.2.1.val, index.2.2.val)
  have hinj : Function.Injective embed := by
    rintro ⟨i, k, s⟩ ⟨j, l, t⟩ h
    have he := congrArg Prod.fst h
    have hs := congrArg Prod.snd h
    dsimp [embed] at he hs
    have hk := k.isLt
    have hl := l.isLt
    apply Prod.ext
    · omega
    · apply Prod.ext
      · apply Fin.ext
        change k.val = l.val
        omega
      · exact Fin.ext hs
  have hi := (clock_counts_independent rate duration).precomp hinj
  have h := hi.measure_inter_preimage_eq_mul (indices ×ˢ Finset.univ)
    (sets := fun _ => ({0} : Set ℕ)) (fun _ _ => measurableSet_singleton 0)
  have hset : (⋂ index ∈ indices ×ˢ Finset.univ,
      (fun sample => count sample (embed index)) ⁻¹' ({0} : Set ℕ)) =
      ⋂ i ∈ indices, barrierUpToEvent slabs i := by
    ext sample
    simp only [Set.mem_iInter, Finset.mem_product, Finset.mem_univ, and_true,
      Set.mem_preimage, Set.mem_singleton_iff]
    constructor
    · intro hall i hi slab hs
      exact ⟨hall (i, 0, ⟨slab, hs⟩) hi, hall (i, 1, ⟨slab, hs⟩) hi⟩
    · intro hall index hi
      rcases index with ⟨i, k, slab⟩
      fin_cases k
      · exact (hall i hi slab.val slab.isLt).1
      · exact (hall i hi slab.val slab.isLt).2
  rw [hset] at h
  rw [h, Finset.prod_product]
  apply Finset.prod_congr rfl
  intro i _
  simp only [show ∀ index : Fin 2 × Fin slabs,
      clockMeasure rate duration ((fun sample => count sample (embed (i, index))) ⁻¹' {0}) =
        ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0))) by
    intro index; exact inactive_cell_probability rate duration _]
  simp

theorem barrierUpTo_probability (rate duration : ℝ≥0) (slabs pair : ℕ) :
    clockMeasure rate duration (barrierUpToEvent slabs pair) =
      ENNReal.ofReal (Real.exp (-(rate * duration : ℝ≥0))) ^ (2 * slabs) := by
  simpa using barrierUpTo_inter_probability rate duration slabs {pair}

theorem barrierUpToEvents_independent (rate duration : ℝ≥0) (slabs : ℕ) :
    iIndepSet (barrierUpToEvent slabs) (clockMeasure rate duration) := by
  apply (iIndepSet_iff_meas_biInter (measurableSet_barrierUpToEvent slabs)).mpr
  intro indices
  simp_rw [barrierUpTo_probability]
  exact barrierUpTo_inter_probability rate duration slabs indices

theorem commonBarriers_unbounded_ae (rate duration : ℝ≥0) :
    ∀ᵐ sample ∂clockMeasure rate duration, ∀ slabs bound : ℕ,
      ∃ boundary, bound ≤ boundary ∧ BarrierUpTo sample slabs boundary := by
  rw [ae_all_iff]
  intro slabs
  have hsum : (∑' pair, clockMeasure rate duration (barrierUpToEvent slabs pair)) = ∞ := by
    simp_rw [barrierUpTo_probability]
    exact ENNReal.tsum_const_eq_top_of_ne_zero (by positivity)
  have hmeasure := measure_limsup_eq_one (measurableSet_barrierUpToEvent slabs)
    (barrierUpToEvents_independent rate duration slabs) hsum
  have hae : ∀ᵐ sample ∂clockMeasure rate duration,
      sample ∈ atTop.limsup (barrierUpToEvent slabs) :=
    (mem_ae_iff_prob_eq_one (MeasurableSet.measurableSet_limsup
      (measurableSet_barrierUpToEvent slabs))).mpr hmeasure
  filter_upwards [hae] with sample hs
  rw [mem_limsup_iff_frequently_mem, Filter.frequently_atTop] at hs
  intro bound
  obtain ⟨pair, hbound, hpair⟩ := hs bound
  exact ⟨2 * pair, by omega, hpair⟩

/-! ## Measurable chronological index words -/

abbrev EventIndex := Cell × ℕ

instance : MeasurableSpace (Finset EventIndex) := ⊤
instance : MeasurableSingletonClass (Finset EventIndex) := ⟨fun _ => trivial⟩
instance : MeasurableSpace (List EventIndex) := ⊤
instance : MeasurableSingletonClass (List EventIndex) := ⟨fun _ => trivial⟩

theorem measurable_finiteWindowIndices (columns slabs : ℕ) :
    Measurable (fun sample => finiteWindowIndices sample columns slabs) := by
  apply measurable_to_countable'
  intro target
  have heq : (fun sample => finiteWindowIndices sample columns slabs) ⁻¹' {target} =
      ⋂ index : EventIndex, {sample |
        (index.1.1 < columns ∧ index.1.2 < slabs ∧ index.2 < count sample index.1) ↔ index ∈ target} := by
    ext sample
    simp only [Set.mem_preimage, Set.mem_singleton_iff, Set.mem_iInter, Set.mem_setOf_eq]
    rw [Finset.ext_iff]
    simp_rw [finiteWindowIndices_mem]
  rw [heq]
  apply MeasurableSet.iInter
  intro index
  exact ((MeasurableSet.const _).inter ((MeasurableSet.const _).inter
    (measurableSet_lt measurable_const (measurable_count index.1)))).iff (MeasurableSet.const _)

def timeLE (duration : ℝ≥0) (sample : Sample) (i j : EventIndex) : Prop :=
  eventTime duration sample i.1 i.2 ≤ eventTime duration sample j.1 j.2

theorem measurableSet_timeLE (duration : ℝ≥0) (i j : EventIndex) :
    MeasurableSet {sample | timeLE duration sample i j} :=
  measurableSet_le (measurable_eventTime duration i.1 i.2) (measurable_eventTime duration j.1 j.2)

theorem measurable_orderedInsert (duration : ℝ≥0) (index : EventIndex) (indices : List EventIndex) :
    Measurable (fun sample => indices.orderedInsert (timeLE duration sample) index) := by
  classical
  induction indices with
  | nil => exact measurable_const
  | cons head tail ih =>
    simp only [List.orderedInsert_cons]
    exact Measurable.ite (measurableSet_timeLE duration index head) measurable_const
      ((Measurable.of_discrete : Measurable (fun list : List EventIndex => head :: list)).comp ih)

theorem measurable_insertionSort (duration : ℝ≥0) (indices : List EventIndex) :
    Measurable (fun sample => indices.insertionSort (timeLE duration sample)) := by
  classical
  induction indices with
  | nil => exact measurable_const
  | cons head tail ih =>
    simp only [List.insertionSort_cons]
    have h : Measurable (fun pair : Sample × List EventIndex =>
        pair.2.orderedInsert (timeLE duration pair.1) head) :=
      measurable_from_prod_countable_left (fun list => measurable_orderedInsert duration head list)
    exact h.comp (measurable_id.prodMk ih)

def chronologicalIndices (duration : ℝ≥0) (sample : Sample) (columns slabs : ℕ) : List EventIndex :=
  (finiteWindowIndices sample columns slabs).toList.insertionSort (timeLE duration sample)

theorem measurable_chronologicalIndices (duration : ℝ≥0) (columns slabs : ℕ) :
    Measurable (fun sample => chronologicalIndices duration sample columns slabs) := by
  have hlist : Measurable (fun sample => (finiteWindowIndices sample columns slabs).toList) :=
    (Measurable.of_discrete : Measurable (Finset.toList : Finset EventIndex → List EventIndex)).comp
      (measurable_finiteWindowIndices columns slabs)
  have hsort : Measurable (fun pair : Sample × List EventIndex =>
      pair.2.insertionSort (timeLE duration pair.1)) :=
    measurable_from_prod_countable_left (fun indices => measurable_insertionSort duration indices)
  exact hsort.comp (measurable_id.prodMk hlist)

theorem chronologicalIndices_mem (duration : ℝ≥0) (sample : Sample) (columns slabs : ℕ)
    (index : EventIndex) : index ∈ chronologicalIndices duration sample columns slabs ↔
      index.1.1 < columns ∧ index.1.2 < slabs ∧ index.2 < count sample index.1 := by
  simp [chronologicalIndices, List.mem_insertionSort, finiteWindowIndices_mem]

instance timeLE_total (duration : ℝ≥0) (sample : Sample) : Std.Total (timeLE duration sample) :=
  ⟨fun _ _ => le_total _ _⟩

instance timeLE_trans (duration : ℝ≥0) (sample : Sample) : IsTrans EventIndex (timeLE duration sample) :=
  ⟨fun _ _ _ => le_trans⟩

theorem sortIndices_filter (duration : ℝ≥0) (sample : Sample)
    (hno : Function.Injective (fun index : EventIndex => eventTime duration sample index.1 index.2))
    (indices : Finset EventIndex) (keep : EventIndex → Bool) :
    (indices.toList.insertionSort (timeLE duration sample)).filter keep =
      (indices.filter (fun index => keep index)).toList.insertionSort (timeLE duration sample) := by
  apply List.Perm.eq_of_pairwise (le := timeLE duration sample)
  · intro i j _ _ hij hji
    exact hno (le_antisymm hij hji)
  · exact (List.pairwise_insertionSort _ _).filter keep
  · exact List.pairwise_insertionSort _ _
  · apply (List.perm_ext_iff_of_nodup
      (((List.perm_insertionSort _ _).symm.nodup indices.nodup_toList).filter keep)
      ((List.perm_insertionSort _ _).symm.nodup (Finset.nodup_toList _))).mpr
    intro index
    simp

theorem windowIndices_cut (sample : Sample) (columns slabs boundary : ℕ) (hbound : boundary ≤ columns) :
    (finiteWindowIndices sample columns slabs).filter (fun index => index.1.1 < boundary) =
      finiteWindowIndices sample boundary slabs := by
  ext index
  simp only [Finset.mem_filter, finiteWindowIndices_mem]
  omega

theorem chronologicalIndices_cut (duration : ℝ≥0) (sample : Sample)
    (hno : Function.Injective (fun index : EventIndex => eventTime duration sample index.1 index.2))
    (columns slabs boundary : ℕ) (hbound : boundary ≤ columns) :
    (chronologicalIndices duration sample columns slabs).filter (fun index => index.1.1 < boundary) =
      chronologicalIndices duration sample boundary slabs := by
  unfold chronologicalIndices
  rw [sortIndices_filter duration sample hno]
  congr 2
  simpa using windowIndices_cut sample columns slabs boundary hbound

abbrev Payload := Label × ℝ

def indexReplay (rule : RadiusOneRule Alphabet Payload) (sample : Sample)
    (initial : Configuration Alphabet) (indices : List EventIndex) : Configuration Alphabet :=
  replay rule initial (indices.map (fun index => (index.1.1, (mark sample index.1 index.2).2)))

def finiteEvaluation (rule : RadiusOneRule Alphabet Payload) (duration : ℝ≥0) (sample : Sample)
    (initial : Configuration Alphabet) (columns slabs : ℕ) (time : ℝ) : Configuration Alphabet :=
  indexReplay rule sample initial ((chronologicalIndices duration sample columns slabs).filter
    (fun index => eventTime duration sample index.1 index.2 ≤ time))

theorem finiteEvaluation_barrier (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (sample : Sample)
    (hno : Function.Injective (fun index : EventIndex => eventTime duration sample index.1 index.2))
    (initial : Configuration Alphabet) (columns slabs boundary : ℕ)
    (hbound : boundary ≤ columns) (hbarrier : BarrierUpTo sample slabs boundary) (time : ℝ) :
    PrefixAgree boundary (finiteEvaluation rule duration sample initial columns slabs time)
      (finiteEvaluation rule duration sample initial boundary slabs time) := by
  let indices := (chronologicalIndices duration sample columns slabs).filter
    (fun index => eventTime duration sample index.1 index.2 ≤ time)
  have hinactive : ∀ event ∈ indices.map
      (fun index => (index.1.1, (mark sample index.1 index.2).2)),
      event.1 ≠ boundary ∧ event.1 ≠ boundary + 1 := by
    intro event he
    obtain ⟨index, hi, rfl⟩ := List.mem_map.mp he
    have hmem := (chronologicalIndices_mem duration sample columns slabs index).mp
      (List.mem_filter.mp hi).1
    have hb := hbarrier index.1.2 hmem.2.1
    constructor
    · intro h
      have hz : count sample index.1 = 0 := by
        have he : index.1 = (boundary, index.1.2) := Prod.ext h rfl
        rw [he]; exact hb.1
      omega
    · intro h
      have hz : count sample index.1 = 0 := by
        have he : index.1 = (boundary + 1, index.1.2) := Prod.ext h rfl
        rw [he]; exact hb.2
      omega
  have h := replay_prefix_filter rule boundary _ hinactive (state := initial) (other := initial)
    (fun _ _ => rfl)
  have hfilter : (indices.map (fun index => (index.1.1, (mark sample index.1 index.2).2))).filter
      (fun event => event.1 < boundary) =
      (((chronologicalIndices duration sample boundary slabs).filter
        (fun index => eventTime duration sample index.1 index.2 ≤ time)).map
          (fun index => (index.1.1, (mark sample index.1 index.2).2))) := by
    rw [List.filter_map]
    congr 1
    unfold indices
    rw [List.filter_filter]
    rw [← chronologicalIndices_cut duration sample hno columns slabs boundary hbound]
    rw [List.filter_filter]
    congr 1
    funext index
    exact Bool.and_comm _ _
  rw [hfilter] at h
  exact h

section Measurability

variable [MeasurableSpace Alphabet]

theorem measurable_indexReplay_fixed (rule : RadiusOneRule Alphabet Payload)
    (hupdate : ∀ center, Measurable (fun pair : Payload × Configuration Alphabet =>
      rule.update center pair.1 pair.2)) (indices : List EventIndex) :
    Measurable (fun pair : Sample × Configuration Alphabet => indexReplay rule pair.1 pair.2 indices) := by
  induction indices with
  | nil => exact measurable_snd
  | cons head tail ih =>
    have hmark : Measurable (fun pair : Sample × Configuration Alphabet =>
        (mark pair.1 head.1 head.2).2) := (measurable_mark head.1 head.2).snd.comp measurable_fst
    have hstep := (hupdate head.1.1).comp (hmark.prodMk measurable_snd)
    exact ih.comp (measurable_fst.prodMk hstep)

theorem measurable_timeFilter (duration : ℝ≥0) (time : ℝ) (indices : List EventIndex) :
    Measurable (fun sample => indices.filter
      (fun index => eventTime duration sample index.1 index.2 ≤ time)) := by
  induction indices with
  | nil => exact measurable_const
  | cons head tail ih =>
    simp only [List.filter_cons, decide_eq_true_eq]
    exact Measurable.ite
      (measurableSet_le (measurable_eventTime duration head.1 head.2) measurable_const)
      ((Measurable.of_discrete : Measurable (fun list : List EventIndex => head :: list)).comp ih) ih

theorem measurable_finiteEvaluation (rule : RadiusOneRule Alphabet Payload)
    (hupdate : ∀ center, Measurable (fun pair : Payload × Configuration Alphabet =>
      rule.update center pair.1 pair.2)) (duration : ℝ≥0) (columns slabs : ℕ) (time : ℝ) :
    Measurable (fun pair : Sample × Configuration Alphabet =>
      finiteEvaluation rule duration pair.1 pair.2 columns slabs time) := by
  have hfilter : Measurable (fun pair : Sample × List EventIndex => pair.2.filter
      (fun index => eventTime duration pair.1 index.1 index.2 ≤ time)) :=
    measurable_from_prod_countable_left (fun indices => measurable_timeFilter duration time indices)
  have hindices := hfilter.comp
    (measurable_id.prodMk (measurable_chronologicalIndices duration columns slabs))
  have hreplay : Measurable (fun pair : (Sample × Configuration Alphabet) × List EventIndex =>
      indexReplay rule pair.1.1 pair.1.2 pair.2) :=
    measurable_from_prod_countable_left (fun indices => measurable_indexReplay_fixed rule hupdate indices)
  exact hreplay.comp (measurable_id.prodMk (hindices.comp measurable_fst))

end Measurability

def GoodClocks (duration : ℝ≥0) (sample : Sample) : Prop :=
  (∀ cell rank, (mark sample cell rank).1 ∈ Ioc (0 : ℝ) duration) ∧
  Function.Injective (fun index : EventIndex => eventTime duration sample index.1 index.2) ∧
  ∀ slabs bound : ℕ, ∃ boundary, bound ≤ boundary ∧ BarrierUpTo sample slabs boundary

theorem goodClocks_ae (rate duration : ℝ≥0) (hduration : 0 < duration) :
    ∀ᵐ sample ∂clockMeasure rate duration, GoodClocks duration sample := by
  filter_upwards [reservoir_time_support rate duration hduration,
    markedClock_noTies rate duration hduration, commonBarriers_unbounded_ae rate duration]
    with sample hs hn hb
  refine ⟨hs, ?_, hb⟩
  intro i j heq
  by_contra hne
  exact hn i j hne heq

theorem measurableSet_barrierUpTo (slabs boundary : ℕ) :
    MeasurableSet {sample | BarrierUpTo sample slabs boundary} := by
  simp only [BarrierUpTo, Barrier, Set.setOf_forall, Set.setOf_and]
  exact MeasurableSet.iInter fun slab => MeasurableSet.iInter fun _ =>
    (measurableSet_singleton 0 |>.preimage (measurable_count (boundary, slab))).inter
      (measurableSet_singleton 0 |>.preimage (measurable_count (boundary + 1, slab)))

/-- Explicit null-bad-sample totalization; on good samples only a real barrier can be selected. -/
def boundaryPred (sample : Sample) (slabs bound boundary : ℕ) : Prop :=
  (bound ≤ boundary ∧ BarrierUpTo sample slabs boundary) ∨
    (boundary = 0 ∧ ¬ ∃ b, bound ≤ b ∧ BarrierUpTo sample slabs b)

theorem boundaryExists (sample : Sample) (slabs bound : ℕ) :
    ∃ boundary, boundaryPred sample slabs bound boundary := by
  by_cases h : ∃ b, bound ≤ b ∧ BarrierUpTo sample slabs b
  · obtain ⟨b, hb⟩ := h
    exact ⟨b, Or.inl hb⟩
  · exact ⟨0, Or.inr ⟨rfl, h⟩⟩

def selectedBoundary (sample : Sample) (slabs bound : ℕ) : ℕ :=
  Nat.find (boundaryExists sample slabs bound)

theorem selectedBoundary_spec {duration : ℝ≥0} {sample : Sample}
    (hgood : GoodClocks duration sample) (slabs bound : ℕ) :
    bound ≤ selectedBoundary sample slabs bound ∧
      BarrierUpTo sample slabs (selectedBoundary sample slabs bound) := by
  have h := Nat.find_spec (boundaryExists sample slabs bound)
  rcases h with h | h
  · exact h
  · exact False.elim (h.2 (hgood.2.2 slabs bound))

theorem measurableSet_boundaryPred (slabs bound boundary : ℕ) :
    MeasurableSet {sample | boundaryPred sample slabs bound boundary} := by
  have hex : MeasurableSet {sample | ∃ b, bound ≤ b ∧ BarrierUpTo sample slabs b} := by
    simp only [Set.setOf_exists, Set.setOf_and]
    exact MeasurableSet.iUnion fun b => (MeasurableSet.const _).inter (measurableSet_barrierUpTo slabs b)
  exact ((MeasurableSet.const _).inter (measurableSet_barrierUpTo slabs boundary)).union
    ((MeasurableSet.const _).inter hex.compl)

theorem measurable_selectedBoundary (slabs bound : ℕ) :
    Measurable (fun sample => selectedBoundary sample slabs bound) :=
  measurable_find (fun sample => boundaryExists sample slabs bound)
    (fun boundary => measurableSet_boundaryPred slabs bound boundary)

def horizonSlabs (duration : ℝ≥0) (time : ℝ) : ℕ := ⌈max time 0 / duration⌉₊ + 1

/-- Coordinatewise finite chronological replay at a measurable enclosing cut. -/
def graphicalProcess (rule : RadiusOneRule Alphabet Payload) (duration : ℝ≥0) (sample : Sample)
    (initial : Configuration Alphabet) (time : ℝ) : Configuration Alphabet :=
  fun coordinate =>
    finiteEvaluation rule duration sample initial
      (selectedBoundary sample (horizonSlabs duration time) coordinate)
      (horizonSlabs duration time) time coordinate

theorem measurable_graphicalProcess [MeasurableSpace Alphabet] (rule : RadiusOneRule Alphabet Payload)
    (hupdate : ∀ center, Measurable (fun pair : Payload × Configuration Alphabet =>
      rule.update center pair.1 pair.2)) (duration : ℝ≥0) :
    Measurable (fun pair : Sample × Configuration Alphabet =>
      graphicalProcess rule duration pair.1 pair.2) := by
  apply measurable_pi_lambda
  intro time
  apply measurable_pi_lambda
  intro coordinate
  exact Measurable.find
    (fun boundary => (measurable_pi_apply coordinate).comp
      (measurable_finiteEvaluation rule hupdate duration boundary (horizonSlabs duration time) time))
    (fun boundary => (measurableSet_boundaryPred (horizonSlabs duration time) coordinate boundary).preimage
      measurable_fst)
    (fun pair => boundaryExists pair.1 (horizonSlabs duration time) coordinate)

theorem finiteEvaluation_horizon (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hgood : GoodClocks duration sample) (initial : Configuration Alphabet)
    (columns small large : ℕ) (hslabs : small ≤ large) (time : ℝ)
    (htime : time ≤ (small : ℝ) * duration) :
    finiteEvaluation rule duration sample initial columns large time =
      finiteEvaluation rule duration sample initial columns small time := by
  have hwindow : (finiteWindowIndices sample columns large).filter
        (fun index => eventTime duration sample index.1 index.2 ≤ time) =
      (finiteWindowIndices sample columns small).filter
        (fun index => eventTime duration sample index.1 index.2 ≤ time) := by
    ext index
    simp only [Finset.mem_filter, finiteWindowIndices_mem]
    constructor
    · rintro ⟨⟨hc, hs, hr⟩, ht⟩
      refine ⟨⟨hc, ?_, hr⟩, ht⟩
      by_contra h
      have hn : (small : ℝ) ≤ index.1.2 := by exact_mod_cast (show small ≤ index.1.2 by omega)
      have hpos := (hgood.1 index.1 index.2).1
      have hmul := mul_le_mul_of_nonneg_right hn duration.2
      have hstrict : (small : ℝ) * duration < eventTime duration sample index.1 index.2 :=
        lt_of_le_of_lt hmul (lt_add_of_pos_right _ hpos)
      exact (not_lt_of_ge htime) (hstrict.trans_le ht)
    · rintro ⟨⟨hc, hs, hr⟩, ht⟩
      exact ⟨⟨hc, lt_of_lt_of_le hs hslabs, hr⟩, ht⟩
  unfold finiteEvaluation chronologicalIndices
  rw [sortIndices_filter duration sample hgood.2.1,
    sortIndices_filter duration sample hgood.2.1]
  congr 2
  simpa only [decide_eq_true_eq] using congrArg Finset.toList hwindow

theorem horizonSlabs_cover (duration : ℝ≥0) (hduration : 0 < duration) (time : ℝ) :
    time < (horizonSlabs duration time : ℝ) * duration := by
  have hd : (0 : ℝ) < duration := hduration
  have hceil := Nat.le_ceil (max time 0 / (duration : ℝ))
  have hle : max time 0 ≤ (⌈max time 0 / (duration : ℝ)⌉₊ : ℝ) * duration :=
    (div_le_iff₀ hd).mp hceil
  dsimp [horizonSlabs]
  push_cast
  nlinarith [le_max_left time 0]

theorem finiteEvaluation_two_cuts (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hgood : GoodClocks duration sample) (initial : Configuration Alphabet)
    (left right leftSlabs rightSlabs : ℕ)
    (hleft : BarrierUpTo sample leftSlabs left)
    (hright : BarrierUpTo sample rightSlabs right) (time : ℝ)
    (htleft : time ≤ (leftSlabs : ℝ) * duration)
    (htright : time ≤ (rightSlabs : ℝ) * duration) :
    PrefixAgree (min left right)
      (finiteEvaluation rule duration sample initial left leftSlabs time)
      (finiteEvaluation rule duration sample initial right rightSlabs time) := by
  intro coordinate hcoordinate
  let reference := finiteEvaluation rule duration sample initial
    (max left right) (max leftSlabs rightSlabs) time
  have hl : reference coordinate =
      finiteEvaluation rule duration sample initial left leftSlabs time coordinate := by
    dsimp [reference]
    rw [finiteEvaluation_horizon rule duration hduration sample hgood initial
      (max left right) leftSlabs (max leftSlabs rightSlabs) (le_max_left _ _) time htleft]
    exact finiteEvaluation_barrier rule duration sample hgood.2.1 initial
      (max left right) leftSlabs left (le_max_left _ _) hleft time coordinate (by omega)
  have hr : reference coordinate =
      finiteEvaluation rule duration sample initial right rightSlabs time coordinate := by
    dsimp [reference]
    rw [finiteEvaluation_horizon rule duration hduration sample hgood initial
      (max left right) rightSlabs (max leftSlabs rightSlabs) (le_max_right _ _) time htright]
    exact finiteEvaluation_barrier rule duration sample hgood.2.1 initial
      (max left right) rightSlabs right (le_max_right _ _) hright time coordinate (by omega)
  exact hl.symm.trans hr

theorem graphicalProcess_eq_finite (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hgood : GoodClocks duration sample) (initial : Configuration Alphabet)
    (boundary slabs coordinate : ℕ) (hcoordinate : coordinate ≤ boundary)
    (hbarrier : BarrierUpTo sample slabs boundary) (time : ℝ)
    (htime : time ≤ (slabs : ℝ) * duration) :
    graphicalProcess rule duration sample initial time coordinate =
      finiteEvaluation rule duration sample initial boundary slabs time coordinate := by
  have hs := selectedBoundary_spec hgood (horizonSlabs duration time) coordinate
  exact finiteEvaluation_two_cuts rule duration hduration sample hgood initial
    (selectedBoundary sample (horizonSlabs duration time) coordinate) boundary
    (horizonSlabs duration time) slabs hs.2 hbarrier time
    (le_of_lt (horizonSlabs_cover duration hduration time)) htime coordinate (by omega)

/-- Whole-window agreement on one common clock sample; the cut depends on the
observed spatial window and time horizon, never on the queried time. -/
theorem finiteVolume_eventually_agree (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hgood : GoodClocks duration sample) (initial : Configuration Alphabet)
    (observed : ℕ) (horizon : ℝ) :
    ∃ slabs boundary, observed ≤ boundary ∧
      ∀ columns, boundary ≤ columns → ∀ time, time ≤ horizon →
        PrefixAgree observed (finiteEvaluation rule duration sample initial columns slabs time)
          (graphicalProcess rule duration sample initial time) := by
  let slabs := horizonSlabs duration horizon
  obtain ⟨boundary, hob, hb⟩ := hgood.2.2 slabs observed
  refine ⟨slabs, boundary, hob, ?_⟩
  intro columns hc time ht coordinate hcoord
  have htime : time ≤ (slabs : ℝ) * duration :=
    ht.trans (le_of_lt (horizonSlabs_cover duration hduration horizon))
  exact (finiteEvaluation_barrier rule duration sample hgood.2.1 initial
    columns slabs boundary hc hb time coordinate (by omega)).trans
    (graphicalProcess_eq_finite rule duration hduration sample hgood initial
      boundary slabs coordinate (by omega) hb time htime).symm

theorem measurable_timeFilter_joint (duration : ℝ≥0) (indices : List EventIndex) :
    Measurable (fun pair : Sample × ℝ => indices.filter
      (fun index => eventTime duration pair.1 index.1 index.2 ≤ pair.2)) := by
  induction indices with
  | nil => exact measurable_const
  | cons head tail ih =>
    simp only [List.filter_cons, decide_eq_true_eq]
    exact Measurable.ite
      (measurableSet_le ((measurable_eventTime duration head.1 head.2).comp measurable_fst) measurable_snd)
      ((Measurable.of_discrete : Measurable (fun list : List EventIndex => head :: list)).comp ih) ih

theorem measurable_finiteEvaluation_joint [MeasurableSpace Alphabet]
    (rule : RadiusOneRule Alphabet Payload)
    (hupdate : ∀ center, Measurable (fun pair : Payload × Configuration Alphabet =>
      rule.update center pair.1 pair.2)) (duration : ℝ≥0) (columns slabs : ℕ) :
    Measurable (fun pair : (Sample × Configuration Alphabet) × ℝ =>
      finiteEvaluation rule duration pair.1.1 pair.1.2 columns slabs pair.2) := by
  have hfilter : Measurable (fun pair : (Sample × ℝ) × List EventIndex => pair.2.filter
      (fun index => eventTime duration pair.1.1 index.1 index.2 ≤ pair.1.2)) :=
    measurable_from_prod_countable_left (fun indices => measurable_timeFilter_joint duration indices)
  have hindices : Measurable (fun pair : (Sample × Configuration Alphabet) × ℝ =>
      (chronologicalIndices duration pair.1.1 columns slabs).filter
        (fun index => eventTime duration pair.1.1 index.1 index.2 ≤ pair.2)) :=
    hfilter.comp ((measurable_fst.fst.prodMk measurable_snd).prodMk
      ((measurable_chronologicalIndices duration columns slabs).comp measurable_fst.fst))
  have hreplay : Measurable (fun pair : (Sample × Configuration Alphabet) × List EventIndex =>
      indexReplay rule pair.1.1 pair.1.2 pair.2) :=
    measurable_from_prod_countable_left (fun indices => measurable_indexReplay_fixed rule hupdate indices)
  exact hreplay.comp (measurable_fst.prodMk hindices)

theorem measurable_horizonSlabs (duration : ℝ≥0) : Measurable (horizonSlabs duration) := by
  exact (((measurable_id.max measurable_const).div_const (duration : ℝ)).nat_ceil).add_const 1

theorem measurable_graphicalProcess_joint [MeasurableSpace Alphabet]
    (rule : RadiusOneRule Alphabet Payload)
    (hupdate : ∀ center, Measurable (fun pair : Payload × Configuration Alphabet =>
      rule.update center pair.1 pair.2)) (duration : ℝ≥0) :
    Measurable (fun pair : (Sample × Configuration Alphabet) × ℝ =>
      graphicalProcess rule duration pair.1.1 pair.1.2 pair.2) := by
  apply measurable_pi_lambda
  intro coordinate
  have hboundary : Measurable (fun pair : Sample × ℕ => selectedBoundary pair.1 pair.2 coordinate) :=
    measurable_from_prod_countable_left (fun slabs => measurable_selectedBoundary slabs coordinate)
  have hslabs : Measurable (fun pair : (Sample × Configuration Alphabet) × ℝ =>
      horizonSlabs duration pair.2) := (measurable_horizonSlabs duration).comp measurable_snd
  have hcut := hboundary.comp (measurable_fst.fst.prodMk hslabs)
  have heval : Measurable (fun pair : ((Sample × Configuration Alphabet) × ℝ) × (ℕ × ℕ) =>
      finiteEvaluation rule duration pair.1.1.1 pair.1.1.2 pair.2.1 pair.2.2 pair.1.2 coordinate) :=
    measurable_from_prod_countable_left (fun indices => (measurable_pi_apply coordinate).comp
      (measurable_finiteEvaluation_joint rule hupdate duration indices.1 indices.2))
  exact heval.comp (measurable_id.prodMk (hcut.prodMk hslabs))

theorem timeFilter_right (duration : ℝ≥0) (sample : Sample) (indices : List EventIndex) (time : ℝ) :
    ∀ᶠ other in 𝓝[≥] time, indices.filter
      (fun index => eventTime duration sample index.1 index.2 ≤ other) =
        indices.filter (fun index => eventTime duration sample index.1 index.2 ≤ time) := by
  induction indices with
  | nil => exact Filter.Eventually.of_forall (fun _ => rfl)
  | cons head tail ih =>
    by_cases h : eventTime duration sample head.1 head.2 ≤ time
    · filter_upwards [ih, self_mem_nhdsWithin] with other ho ht
      have hother := h.trans ht
      simp [List.filter_cons, h, hother, ho]
    · filter_upwards [ih, nhdsWithin_le_nhds (Iio_mem_nhds (lt_of_not_ge h))] with other ho ht
      have hother : ¬ eventTime duration sample head.1 head.2 ≤ other := not_le_of_gt ht
      simp [List.filter_cons, h, hother, ho]

theorem timeFilter_left (duration : ℝ≥0) (sample : Sample) (indices : List EventIndex) (time : ℝ) :
    ∀ᶠ other in 𝓝[<] time, indices.filter
      (fun index => eventTime duration sample index.1 index.2 ≤ other) =
        indices.filter (fun index => eventTime duration sample index.1 index.2 < time) := by
  induction indices with
  | nil => exact Filter.Eventually.of_forall (fun _ => rfl)
  | cons head tail ih =>
    by_cases h : eventTime duration sample head.1 head.2 < time
    · filter_upwards [ih, nhdsWithin_le_nhds (Ioi_mem_nhds h)] with other ho ht
      have hother : eventTime duration sample head.1 head.2 ≤ other := le_of_lt ht
      simp [List.filter_cons, h, hother, ho]
    · filter_upwards [ih, self_mem_nhdsWithin] with other ho ht
      have hother : ¬ eventTime duration sample head.1 head.2 ≤ other := by
        exact not_le_of_gt (lt_of_lt_of_le ht (le_of_not_gt h))
      simp [List.filter_cons, h, hother, ho]

/-- The product topology is used: every coordinate has right continuity and
one coherent product-valued left limit, without any global event enumeration. -/
def Cadlag [TopologicalSpace Alphabet] (path : ℝ → Configuration Alphabet) : Prop :=
  (∀ time, Tendsto path (𝓝[≥] time) (𝓝 (path time))) ∧
    ∀ time, ∃ leftState, Tendsto path (𝓝[<] time) (𝓝 leftState)

theorem graphicalProcess_cadlag [TopologicalSpace Alphabet]
    (rule : RadiusOneRule Alphabet Payload) (duration : ℝ≥0) (hduration : 0 < duration)
    (sample : Sample) (hgood : GoodClocks duration sample) (initial : Configuration Alphabet) :
    Cadlag (graphicalProcess rule duration sample initial) := by
  constructor
  · intro time
    apply tendsto_pi_nhds.mpr
    intro coordinate
    let slabs := horizonSlabs duration time
    let boundary := selectedBoundary sample slabs coordinate
    have hb := selectedBoundary_spec hgood slabs coordinate
    have hcover := horizonSlabs_cover duration hduration time
    have heq : ∀ᶠ other in 𝓝[≥] time,
        graphicalProcess rule duration sample initial other coordinate =
          graphicalProcess rule duration sample initial time coordinate := by
      filter_upwards [timeFilter_right duration sample (chronologicalIndices duration sample boundary slabs) time,
        nhdsWithin_le_nhds (Iio_mem_nhds hcover)] with other hfilter htime
      rw [graphicalProcess_eq_finite rule duration hduration sample hgood initial boundary slabs coordinate
        hb.1 hb.2 other (le_of_lt htime),
        graphicalProcess_eq_finite rule duration hduration sample hgood initial boundary slabs coordinate
        hb.1 hb.2 time (le_of_lt hcover)]
      unfold finiteEvaluation
      rw [hfilter]
    apply tendsto_const_nhds.congr'
    filter_upwards [heq] with other h
    exact h.symm
  · intro time
    let slabs := horizonSlabs duration time
    let leftState : Configuration Alphabet := fun coordinate =>
      let boundary := selectedBoundary sample slabs coordinate
      indexReplay rule sample initial ((chronologicalIndices duration sample boundary slabs).filter
        (fun index => eventTime duration sample index.1 index.2 < time)) coordinate
    refine ⟨leftState, tendsto_pi_nhds.mpr ?_⟩
    intro coordinate
    let boundary := selectedBoundary sample slabs coordinate
    have hb := selectedBoundary_spec hgood slabs coordinate
    have hcover := horizonSlabs_cover duration hduration time
    have heq : ∀ᶠ other in 𝓝[<] time,
        graphicalProcess rule duration sample initial other coordinate = leftState coordinate := by
      filter_upwards [timeFilter_left duration sample (chronologicalIndices duration sample boundary slabs) time,
        nhdsWithin_le_nhds (Iio_mem_nhds hcover)] with other hfilter htime
      rw [graphicalProcess_eq_finite rule duration hduration sample hgood initial boundary slabs coordinate
        hb.1 hb.2 other (le_of_lt htime)]
      unfold finiteEvaluation
      rw [hfilter]
    apply tendsto_const_nhds.congr'
    filter_upwards [heq] with other h
    exact h.symm

theorem graphicalProcess_measurable_cadlag [MeasurableSpace Alphabet] [TopologicalSpace Alphabet]
    (rule : RadiusOneRule Alphabet Payload)
    (hupdate : ∀ center, Measurable (fun pair : Payload × Configuration Alphabet =>
      rule.update center pair.1 pair.2)) (rate duration : ℝ≥0) (hduration : 0 < duration) :
    Measurable (fun pair : (Sample × Configuration Alphabet) × ℝ =>
      graphicalProcess rule duration pair.1.1 pair.1.2 pair.2) ∧
    ∀ᵐ sample ∂clockMeasure rate duration, ∀ initial,
      Cadlag (graphicalProcess rule duration sample initial) := by
  refine ⟨measurable_graphicalProcess_joint rule hupdate duration, ?_⟩
  filter_upwards [goodClocks_ae rate duration hduration] with sample hs
  exact fun initial => graphicalProcess_cadlag rule duration hduration sample hs initial

def ringTime (duration : ℝ≥0) (sample : Sample) (index : EventIndex) : ℝ :=
  eventTime duration sample index.1 index.2

def RingActive (sample : Sample) (index : EventIndex) : Prop :=
  index.2 < count sample index.1

def QuietCoordinate (duration : ℝ≥0) (sample : Sample)
    (coordinate : ℕ) (s t : ℝ) : Prop :=
  ∀ index, RingActive sample index → InFootprint index.1.1 coordinate →
    ¬ (s < ringTime duration sample index ∧ ringTime duration sample index ≤ t)

def QuietBeforeFootprint (duration : ℝ≥0) (sample : Sample)
    (center : ℕ) (s t : ℝ) : Prop :=
  ∀ coordinate, InFootprint center coordinate →
    ∀ index, RingActive sample index → InFootprint index.1.1 coordinate →
      ¬ (s < ringTime duration sample index ∧ ringTime duration sample index < t)

/-- Intrinsic clock equations, including the absence of spontaneous changes.
No equality with a constructed replay or assumed influence bound is a premise. -/
structure LocalClockSolution (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (sample : Sample) (initial : Configuration Alphabet)
    (path : ℝ → Configuration Alphabet) : Prop where
  initial : path 0 = initial
  noSpontaneous : ∀ coordinate s t, s ≤ t →
    QuietCoordinate duration sample coordinate s t → path t coordinate = path s coordinate
  atRing : ∀ index, RingActive sample index → ∀ s, s < ringTime duration sample index →
    QuietBeforeFootprint duration sample index.1.1 s (ringTime duration sample index) →
    ∀ coordinate, InFootprint index.1.1 coordinate →
      path (ringTime duration sample index) coordinate =
        rule.update index.1.1 (mark sample index.1 index.2).2 (path s) coordinate

lemma LocalClockSolution.oneRing_prefix
    {rule : RadiusOneRule Alphabet Payload} {duration : ℝ≥0} {sample : Sample}
    {initial : Configuration Alphabet} {path : ℝ → Configuration Alphabet}
    (hsol : LocalClockSolution rule duration sample initial path)
    (boundary : ℕ) (index : EventIndex) (hactive : RingActive sample index)
    (hcenter : index.1.1 < boundary) (s : ℝ)
    (hst : s < ringTime duration sample index)
    (hisolated : ∀ other, RingActive sample other →
      (∃ coordinate, coordinate ≤ boundary ∧ InFootprint other.1.1 coordinate) →
      s < ringTime duration sample other →
      ringTime duration sample other ≤ ringTime duration sample index → other = index) :
    PrefixAgree boundary (path (ringTime duration sample index))
      (rule.update index.1.1 (mark sample index.1 index.2).2 (path s)) := by
  have hquiet : QuietBeforeFootprint duration sample index.1.1 s
      (ringTime duration sample index) := by
    intro coordinate hfoot other ho hother htime
    have hc : coordinate ≤ boundary := by
      rcases hfoot with ⟨hc, _⟩
      omega
    have heq := hisolated other ho ⟨coordinate, hc, hother⟩ htime.1 htime.2.le
    subst other
    exact (lt_irrefl _) htime.2
  intro coordinate hc
  by_cases hfoot : InFootprint index.1.1 coordinate
  · exact hsol.atRing index hactive s hst hquiet coordinate hfoot
  · rw [rule.unchanged index.1.1 (mark sample index.1 index.2).2 (path s) coordinate hfoot]
    apply hsol.noSpontaneous coordinate s (ringTime duration sample index) hst.le
    intro other ho hother htime
    have heq := hisolated other ho ⟨coordinate, hc, hother⟩ htime.1 htime.2
    subst other
    exact hfoot hother

lemma LocalClockSolution.replay_of_complete_word
    {rule : RadiusOneRule Alphabet Payload} {duration : ℝ≥0} {sample : Sample}
    {initial : Configuration Alphabet} {path : ℝ → Configuration Alphabet}
    (hsol : LocalClockSolution rule duration sample initial path)
    (boundary : ℕ) (events : List EventIndex) (s T : ℝ)
    (state : Configuration Alphabet) (hst : s ≤ T)
    (horder : events.Pairwise (fun i j =>
      ringTime duration sample i < ringTime duration sample j))
    (hword : ∀ i ∈ events, RingActive sample i ∧ i.1.1 < boundary ∧
      s < ringTime duration sample i ∧ ringTime duration sample i ≤ T)
    (hcomplete : ∀ i, RingActive sample i →
      (∃ q, q ≤ boundary ∧ InFootprint i.1.1 q) →
      s < ringTime duration sample i → ringTime duration sample i ≤ T → i ∈ events)
    (hagree : PrefixAgree boundary (path s) state) :
    PrefixAgree boundary (path T) (indexReplay rule sample state events) := by
  induction events generalizing s state with
  | nil =>
      intro coordinate hc
      change path T coordinate = state coordinate
      calc
        path T coordinate = path s coordinate := by
          apply hsol.noSpontaneous coordinate s T hst
          intro index hactive hfoot htime
          have hmem := hcomplete index hactive ⟨coordinate, hc, hfoot⟩ htime.1 htime.2
          simpa using hmem
        _ = state coordinate := hagree coordinate hc
  | cons head tail ih =>
      have hh := hword head (by simp)
      have hstrict (index : EventIndex) (hi : index ∈ tail) :
          ringTime duration sample head < ringTime duration sample index :=
        (List.pairwise_cons.mp horder).1 index hi
      have hisolated : ∀ other, RingActive sample other →
          (∃ coordinate, coordinate ≤ boundary ∧ InFootprint other.1.1 coordinate) →
          s < ringTime duration sample other →
          ringTime duration sample other ≤ ringTime duration sample head → other = head := by
        intro other ho htouch hsother htother
        have hi := hcomplete other ho htouch hsother (htother.trans hh.2.2.2)
        rcases List.mem_cons.mp hi with heq | htail
        · exact heq
        · exact False.elim ((not_lt_of_ge htother) (hstrict other htail))
      have hstep := hsol.oneRing_prefix boundary head hh.1 hh.2.1 s hh.2.2.1 hisolated
      have hagree' : PrefixAgree boundary (path (ringTime duration sample head))
          (rule.update head.1.1 (mark sample head.1 head.2).2 state) := by
        intro coordinate hc
        exact (hstep coordinate hc).trans
          (update_prefix_local rule hh.2.1 (mark sample head.1 head.2).2
            hagree coordinate hc)
      have htailword : ∀ index ∈ tail, RingActive sample index ∧ index.1.1 < boundary ∧
          ringTime duration sample head < ringTime duration sample index ∧
          ringTime duration sample index ≤ T := by
        intro index hi
        have hh' := hword index (List.mem_cons_of_mem head hi)
        exact ⟨hh'.1, hh'.2.1, hstrict index hi, hh'.2.2.2⟩
      have htailcomplete : ∀ index, RingActive sample index →
          (∃ q, q ≤ boundary ∧ InFootprint index.1.1 q) →
          ringTime duration sample head < ringTime duration sample index →
          ringTime duration sample index ≤ T → index ∈ tail := by
        intro index hi htouch hafter ht
        have hw := hcomplete index hi htouch (hh.2.2.1.trans hafter) ht
        rcases List.mem_cons.mp hw with heq | htail
        · subst index
          exact False.elim ((lt_irrefl _) hafter)
        · exact htail
      change PrefixAgree boundary (path T)
        (indexReplay rule sample
          (rule.update head.1.1 (mark sample head.1 head.2).2 state) tail)
      exact ih (ringTime duration sample head)
        (rule.update head.1.1 (mark sample head.1 head.2).2 state)
        hh.2.2.2 (List.pairwise_cons.mp horder).2 htailword htailcomplete hagree'

lemma filter_ordered_split (τ : EventIndex → ℝ) (s : ℝ)
    (keep : EventIndex → Prop) (hkeep : ∀ index, τ index ≤ s → keep index)
    (indices : List EventIndex)
    (horder : indices.Pairwise (fun i j => τ i ≤ τ j)) :
    indices.filter (fun i => keep i) =
      indices.filter (fun i => τ i ≤ s) ++
        indices.filter (fun i => s < τ i ∧ keep i) := by
  classical
  induction indices with
  | nil => rfl
  | cons head tail ih =>
      have ih' := ih (List.pairwise_cons.mp horder).2
      by_cases hs : τ head ≤ s
      · have hk := hkeep head hs
        have hn : ¬ s < τ head := not_lt_of_ge hs
        simp [List.filter_cons, hs, hk, hn, ih']
      · have hlt : s < τ head := lt_of_not_ge hs
        have hnil : tail.filter (fun i => τ i ≤ s) = [] := by
          apply List.filter_eq_nil_iff.mpr
          intro index hi
          have ho := (List.pairwise_cons.mp horder).1 index hi
          simpa only [decide_eq_true_eq] using (not_le_of_gt (hlt.trans_le ho))
        by_cases hk : keep head
        · simp [List.filter_cons, hs, hk, hlt, ih', hnil]
        · simp [List.filter_cons, hs, hk, hlt, ih']

lemma filter_ordered_at_ring (τ : EventIndex → ℝ) (index : EventIndex)
    (indices : List EventIndex)
    (horder : indices.Pairwise (fun i j => τ i < τ j)) (hindex : index ∈ indices) :
    indices.filter (fun i => τ i ≤ τ index) =
      indices.filter (fun i => τ i < τ index) ++ [index] := by
  classical
  induction indices with
  | nil => simp at hindex
  | cons head tail ih =>
      rcases List.mem_cons.mp hindex with heq | htail
      · subst index
        have hle : tail.filter (fun i => τ i ≤ τ head) = [] := by
          apply List.filter_eq_nil_iff.mpr
          intro i hi
          simpa only [decide_eq_true_eq] using
            (not_le_of_gt ((List.pairwise_cons.mp horder).1 i hi))
        have hlt : tail.filter (fun i => τ i < τ head) = [] := by
          apply List.filter_eq_nil_iff.mpr
          intro i hi
          simpa only [decide_eq_true_eq] using
            (not_lt_of_ge ((List.pairwise_cons.mp horder).1 i hi).le)
        simp [List.filter_cons, hle, hlt]
      · have hlt := (List.pairwise_cons.mp horder).1 index htail
        have heq := ih (List.pairwise_cons.mp horder).2 htail
        simp [List.filter_cons, hlt, hlt.le, heq]

lemma indexReplay_append (rule : RadiusOneRule Alphabet Payload) (sample : Sample)
    (initial : Configuration Alphabet) (left right : List EventIndex) :
    indexReplay rule sample initial (left ++ right) =
      indexReplay rule sample (indexReplay rule sample initial left) right := by
  simp only [indexReplay, replay, List.map_append, List.foldl_append]

lemma indexReplay_unchanged (rule : RadiusOneRule Alphabet Payload) (sample : Sample)
    (indices : List EventIndex) (coordinate : ℕ) (state : Configuration Alphabet)
    (houtside : ∀ index ∈ indices, ¬ InFootprint index.1.1 coordinate) :
    indexReplay rule sample state indices coordinate = state coordinate := by
  induction indices generalizing state with
  | nil => rfl
  | cons head tail ih =>
      change indexReplay rule sample
        (rule.update head.1.1 (mark sample head.1 head.2).2 state) tail coordinate = state coordinate
      rw [ih _ (fun index hi => houtside index (List.mem_cons_of_mem head hi))]
      exact rule.unchanged head.1.1 (mark sample head.1 head.2).2 state coordinate
        (houtside head (by simp))

lemma indexReplay_timeFilter_quiet (rule : RadiusOneRule Alphabet Payload)
    (sample : Sample) (initial : Configuration Alphabet) (indices : List EventIndex)
    (τ : EventIndex → ℝ) (horder : indices.Pairwise (fun i j => τ i ≤ τ j))
    (coordinate : ℕ) (s t : ℝ) (hst : s ≤ t)
    (hquiet : ∀ index ∈ indices, s < τ index → τ index ≤ t →
      ¬ InFootprint index.1.1 coordinate) :
    indexReplay rule sample initial (indices.filter (fun i => τ i ≤ t)) coordinate =
      indexReplay rule sample initial (indices.filter (fun i => τ i ≤ s)) coordinate := by
  rw [filter_ordered_split τ s (fun i => τ i ≤ t)
    (fun _ hi => hi.trans hst) indices horder, indexReplay_append]
  apply indexReplay_unchanged
  intro index hi
  have hm := List.mem_filter.mp hi
  have ht : s < τ index ∧ τ index ≤ t := by
    simpa only [decide_eq_true_eq] using hm.2
  exact hquiet index hm.1 ht.1 ht.2

lemma indexReplay_timeFilter_atRing (rule : RadiusOneRule Alphabet Payload)
    (sample : Sample) (initial : Configuration Alphabet) (indices : List EventIndex)
    (τ : EventIndex → ℝ) (horder : indices.Pairwise (fun i j => τ i < τ j))
    (index : EventIndex) (hindex : index ∈ indices) (s : ℝ) (hst : s < τ index)
    (hquiet : ∀ coordinate, InFootprint index.1.1 coordinate →
      ∀ other ∈ indices, s < τ other → τ other < τ index →
        ¬ InFootprint other.1.1 coordinate)
    (coordinate : ℕ) (hcoordinate : InFootprint index.1.1 coordinate) :
    indexReplay rule sample initial (indices.filter (fun i => τ i ≤ τ index)) coordinate =
      rule.update index.1.1 (mark sample index.1 index.2).2
        (indexReplay rule sample initial (indices.filter (fun i => τ i ≤ s))) coordinate := by
  rw [filter_ordered_at_ring τ index indices horder hindex, indexReplay_append]
  change rule.update index.1.1 (mark sample index.1 index.2).2
    (indexReplay rule sample initial (indices.filter (fun i => τ i < τ index))) coordinate = _
  apply rule.reads
  · intro q hq
    rw [filter_ordered_split τ s (fun i => τ i < τ index)
      (fun _ hi => lt_of_le_of_lt hi hst) indices (horder.imp (fun h => h.le)),
      indexReplay_append]
    apply indexReplay_unchanged
    intro other hi
    have hm := List.mem_filter.mp hi
    have ht : s < τ other ∧ τ other < τ index := by
      simpa only [decide_eq_true_eq] using hm.2
    exact hquiet q hq other hm.1 ht.1 ht.2
  · exact hcoordinate

lemma ringTime_pos_of_good (duration : ℝ≥0) (sample : Sample)
    (hgood : GoodClocks duration sample) (index : EventIndex) :
    0 < ringTime duration sample index := by
  dsimp only [ringTime, eventTime]
  exact add_pos_of_nonneg_of_pos
    (mul_nonneg (Nat.cast_nonneg _) duration.2) (hgood.1 index.1 index.2).1

lemma ringTime_slab_lt (duration : ℝ≥0) (sample : Sample)
    (hgood : GoodClocks duration sample) (slabs : ℕ) (index : EventIndex)
    (htime : ringTime duration sample index ≤ (slabs : ℝ) * duration) :
    index.1.2 < slabs := by
  by_contra hn
  have hs : (slabs : ℝ) ≤ index.1.2 := by
    exact_mod_cast (show slabs ≤ index.1.2 by omega)
  have hmul := mul_le_mul_of_nonneg_right hs duration.2
  have hstrict : (slabs : ℝ) * duration < ringTime duration sample index :=
    lt_of_le_of_lt hmul (lt_add_of_pos_right _ (hgood.1 index.1 index.2).1)
  exact (not_lt_of_ge htime) hstrict

lemma chronologicalIndices_strict (duration : ℝ≥0) (sample : Sample)
    (hgood : GoodClocks duration sample) (columns slabs : ℕ) :
    (chronologicalIndices duration sample columns slabs).Pairwise
      (fun i j => ringTime duration sample i < ringTime duration sample j) := by
  have hle : (chronologicalIndices duration sample columns slabs).Pairwise
      (fun i j => ringTime duration sample i ≤ ringTime duration sample j) := by
    change List.Pairwise (timeLE duration sample)
      ((finiteWindowIndices sample columns slabs).toList.insertionSort (timeLE duration sample))
    exact List.pairwise_insertionSort (timeLE duration sample)
      (finiteWindowIndices sample columns slabs).toList
  have hnd : (chronologicalIndices duration sample columns slabs).Nodup :=
    (List.perm_insertionSort (timeLE duration sample)
      (finiteWindowIndices sample columns slabs).toList).symm.nodup (Finset.nodup_toList _)
  exact List.Pairwise.imp₂
    (fun i j hij hne => lt_of_le_of_ne hij (fun heq => hne (hgood.2.1 heq))) hle hnd

lemma active_mem_chronological_of_touches_prefix
    (duration : ℝ≥0) (sample : Sample) (hgood : GoodClocks duration sample)
    (boundary slabs : ℕ) (hbarrier : BarrierUpTo sample slabs boundary)
    (index : EventIndex) (hactive : RingActive sample index)
    (htouch : ∃ q, q ≤ boundary ∧ InFootprint index.1.1 q)
    (htime : ringTime duration sample index ≤ (slabs : ℝ) * duration) :
    index ∈ chronologicalIndices duration sample boundary slabs := by
  have hslab := ringTime_slab_lt duration sample hgood slabs index htime
  have hb := hbarrier index.1.2 hslab
  have hne : index.1.1 ≠ boundary := by
    intro heq
    have hcell : index.1 = (boundary, index.1.2) := Prod.ext heq rfl
    have hz : count sample index.1 = 0 := by rw [hcell]; exact hb.1
    change index.2 < count sample index.1 at hactive
    omega
  have hne' : index.1.1 ≠ boundary + 1 := by
    intro heq
    have hcell : index.1 = (boundary + 1, index.1.2) := Prod.ext heq rfl
    have hz : count sample index.1 = 0 := by rw [hcell]; exact hb.2
    change index.2 < count sample index.1 at hactive
    omega
  have hcenter : index.1.1 < boundary := by
    obtain ⟨q, hq, hfoot⟩ := htouch
    rcases hfoot with ⟨_, hi⟩
    omega
  exact (chronologicalIndices_mem duration sample boundary slabs index).mpr
    ⟨hcenter, hslab, hactive⟩

lemma LocalClockSolution.eq_finiteEvaluation
    {rule : RadiusOneRule Alphabet Payload} {duration : ℝ≥0} {sample : Sample}
    {initial : Configuration Alphabet} {path : ℝ → Configuration Alphabet}
    (hsol : LocalClockSolution rule duration sample initial path)
    (hgood : GoodClocks duration sample) (boundary slabs : ℕ)
    (hbarrier : BarrierUpTo sample slabs boundary) (time : ℝ) (hzero : 0 ≤ time)
    (htime : time ≤ (slabs : ℝ) * duration) :
    PrefixAgree boundary (path time)
      (finiteEvaluation rule duration sample initial boundary slabs time) := by
  let events := (chronologicalIndices duration sample boundary slabs).filter
    (fun i => ringTime duration sample i ≤ time)
  change PrefixAgree boundary (path time) (indexReplay rule sample initial events)
  refine hsol.replay_of_complete_word boundary events 0 time initial hzero ?_ ?_ ?_ ?_
  · exact (chronologicalIndices_strict duration sample hgood boundary slabs).filter _
  · intro index hi
    have hm := List.mem_filter.mp hi
    have hw := (chronologicalIndices_mem duration sample boundary slabs index).mp hm.1
    refine ⟨hw.2.2, hw.1, ringTime_pos_of_good duration sample hgood index, ?_⟩
    simpa only [decide_eq_true_eq] using hm.2
  · intro index hactive htouch _ hindexTime
    apply List.mem_filter.mpr
    refine ⟨active_mem_chronological_of_touches_prefix duration sample hgood
      boundary slabs hbarrier index hactive htouch (hindexTime.trans htime), ?_⟩
    simpa only [decide_eq_true_eq] using hindexTime
  · intro coordinate _
    exact congrFun hsol.initial coordinate

lemma finiteEvaluation_of_nonpos (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (sample : Sample) (hgood : GoodClocks duration sample)
    (initial : Configuration Alphabet) (columns slabs : ℕ) (time : ℝ) (htime : time ≤ 0) :
    finiteEvaluation rule duration sample initial columns slabs time = initial := by
  have hfilter : (chronologicalIndices duration sample columns slabs).filter
      (fun index => eventTime duration sample index.1 index.2 ≤ time) = [] := by
    apply List.filter_eq_nil_iff.mpr
    intro index _
    simpa only [decide_eq_true_eq, ringTime] using
      (not_le_of_gt (lt_of_le_of_lt htime (ringTime_pos_of_good duration sample hgood index)))
  unfold finiteEvaluation
  rw [hfilter]
  rfl

lemma graphicalProcess_of_nonpos (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (sample : Sample) (hgood : GoodClocks duration sample)
    (initial : Configuration Alphabet) (time : ℝ) (htime : time ≤ 0) :
    graphicalProcess rule duration sample initial time = initial := by
  funext coordinate
  exact congrFun (finiteEvaluation_of_nonpos rule duration sample hgood initial
    (selectedBoundary sample (horizonSlabs duration time) coordinate)
    (horizonSlabs duration time) time htime) coordinate

lemma graphicalProcess_isLocalClockSolution (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hgood : GoodClocks duration sample) (initial : Configuration Alphabet) :
    LocalClockSolution rule duration sample initial
      (graphicalProcess rule duration sample initial) := by
  refine ⟨?_, ?_, ?_⟩
  · exact graphicalProcess_of_nonpos rule duration sample hgood initial 0 le_rfl
  · intro coordinate s t hst hquiet
    let slabs := horizonSlabs duration t
    have ht : t ≤ (slabs : ℝ) * duration :=
      le_of_lt (horizonSlabs_cover duration hduration t)
    obtain ⟨boundary, hboundary, hbarrier⟩ := hgood.2.2 slabs coordinate
    rw [graphicalProcess_eq_finite rule duration hduration sample hgood initial
      boundary slabs coordinate hboundary hbarrier t ht,
      graphicalProcess_eq_finite rule duration hduration sample hgood initial
      boundary slabs coordinate hboundary hbarrier s (hst.trans ht)]
    refine indexReplay_timeFilter_quiet rule sample initial
      (chronologicalIndices duration sample boundary slabs) (ringTime duration sample)
      ((chronologicalIndices_strict duration sample hgood boundary slabs).imp (fun h => h.le))
      coordinate s t hst ?_
    intro index hi hs hiTime hfoot
    have hactive : RingActive sample index :=
      ((chronologicalIndices_mem duration sample boundary slabs index).mp hi).2.2
    exact hquiet index hactive hfoot ⟨hs, hiTime⟩
  · intro index hactive s hst hquiet coordinate hcoordinate
    let t := ringTime duration sample index
    let slabs := horizonSlabs duration t
    have ht : t ≤ (slabs : ℝ) * duration :=
      le_of_lt (horizonSlabs_cover duration hduration t)
    obtain ⟨boundary, hboundary, hbarrier⟩ := hgood.2.2 slabs (index.1.1 + 1)
    have hc : index.1.1 < boundary := by omega
    have hcoord : coordinate ≤ boundary := by
      rcases hcoordinate with ⟨hcoord, _⟩
      omega
    have hmem : index ∈ chronologicalIndices duration sample boundary slabs :=
      (chronologicalIndices_mem duration sample boundary slabs index).mpr
        ⟨hc, ringTime_slab_lt duration sample hgood slabs index ht, hactive⟩
    rw [graphicalProcess_eq_finite rule duration hduration sample hgood initial
      boundary slabs coordinate hcoord hbarrier t ht]
    calc
      finiteEvaluation rule duration sample initial boundary slabs t coordinate =
          rule.update index.1.1 (mark sample index.1 index.2).2
            (finiteEvaluation rule duration sample initial boundary slabs s) coordinate := by
        refine indexReplay_timeFilter_atRing rule sample initial
          (chronologicalIndices duration sample boundary slabs) (ringTime duration sample)
          (chronologicalIndices_strict duration sample hgood boundary slabs)
          index hmem s hst ?_ coordinate hcoordinate
        intro q hq other ho hs hoTime hfoot
        have hoActive : RingActive sample other :=
          ((chronologicalIndices_mem duration sample boundary slabs other).mp ho).2.2
        exact hquiet q hq other hoActive hfoot ⟨hs, hoTime⟩
      _ = rule.update index.1.1 (mark sample index.1 index.2).2
          (graphicalProcess rule duration sample initial s) coordinate := by
        apply rule.reads
        · intro q hq
          have hqb : q ≤ boundary := by
            rcases hq with ⟨hqb, _⟩
            omega
          exact (graphicalProcess_eq_finite rule duration hduration sample hgood initial
            boundary slabs q hqb hbarrier s (hst.le.trans ht)).symm
        · exact hcoordinate

lemma LocalClockSolution.of_nonpos
    {rule : RadiusOneRule Alphabet Payload} {duration : ℝ≥0} {sample : Sample}
    {initial : Configuration Alphabet} {path : ℝ → Configuration Alphabet}
    (hsol : LocalClockSolution rule duration sample initial path)
    (hgood : GoodClocks duration sample) (time : ℝ) (htime : time ≤ 0) :
    path time = initial := by
  funext coordinate
  have hconst : path 0 coordinate = path time coordinate := by
    apply hsol.noSpontaneous coordinate time 0 htime
    intro index _ _ hindexTime
    exact (not_le_of_gt (ringTime_pos_of_good duration sample hgood index)) hindexTime.2
  exact hconst.symm.trans (congrFun hsol.initial coordinate)

theorem graphicalProcess_local_unique (rule : RadiusOneRule Alphabet Payload)
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hgood : GoodClocks duration sample) (initial : Configuration Alphabet)
    (path : ℝ → Configuration Alphabet)
    (hsol : LocalClockSolution rule duration sample initial path) :
    path = graphicalProcess rule duration sample initial := by
  funext time coordinate
  by_cases hzero : 0 ≤ time
  · let slabs := horizonSlabs duration time
    have ht : time ≤ (slabs : ℝ) * duration :=
      le_of_lt (horizonSlabs_cover duration hduration time)
    obtain ⟨boundary, hboundary, hbarrier⟩ := hgood.2.2 slabs coordinate
    exact (hsol.eq_finiteEvaluation hgood boundary slabs hbarrier time hzero ht
      coordinate hboundary).trans
      (graphicalProcess_eq_finite rule duration hduration sample hgood initial
        boundary slabs coordinate hboundary hbarrier time ht).symm
  · have ht : time ≤ 0 := (lt_of_not_ge hzero).le
    exact (congrFun (hsol.of_nonpos hgood time ht) coordinate).trans
      (congrFun (graphicalProcess_of_nonpos rule duration sample hgood initial time ht)
        coordinate).symm

open TimedFiniteWordLaw
def indexedMarkedEvent (δ : ℝ≥0) (sample : Sample) (i : EventIndex) : ℝ × (ℕ × Payload) :=
  (eventTime δ sample i.1 i.2,(i.1.1,(mark sample i.1 i.2).2))
lemma measurable_indexedMarkedEvent (δ : ℝ≥0) (i : EventIndex) :
    Measurable (fun sample => indexedMarkedEvent δ sample i) :=
  (measurable_eventTime δ i.1 i.2).prodMk (measurable_const.prodMk (measurable_mark i.1 i.2).snd)
def indicesMarkedWord (δ : ℝ≥0) (sample : Sample) (indices : List EventIndex) : WordSigma (ℝ × (ℕ × Payload)) :=
  ⟨indices.length,fun i => indexedMarkedEvent δ sample (indices.get i)⟩
lemma measurable_indicesMarkedWord (δ : ℝ≥0) (indices : List EventIndex) :
    Measurable (fun sample => indicesMarkedWord δ sample indices) :=
  (measurable_wordMk indices.length).comp (measurable_pi_lambda _ fun i =>
    measurable_indexedMarkedEvent δ (indices.get i))
lemma indicesMarkedWord_list (δ : ℝ≥0) (sample : Sample) (indices : List EventIndex) :
    List.ofFn (indicesMarkedWord δ sample indices).2 = indices.map (indexedMarkedEvent δ sample) := by
  change List.ofFn ((indexedMarkedEvent δ sample) ∘ indices.get) = _
  rw [← List.map_ofFn,List.ofFn_get]
def finiteClockMarkedWord (δ : ℝ≥0) (sample : Sample) (columns slabs : ℕ) : WordSigma (ℝ × (ℕ × Payload)) :=
  indicesMarkedWord δ sample (chronologicalIndices δ sample columns slabs)
lemma measurable_finiteClockMarkedWord (δ : ℝ≥0) (columns slabs : ℕ) :
    Measurable (fun sample => finiteClockMarkedWord δ sample columns slabs) := by
  have h : Measurable (fun z : Sample × List EventIndex => indicesMarkedWord δ z.1 z.2) :=
    measurable_from_prod_countable_left (measurable_indicesMarkedWord δ)
  exact h.comp (measurable_id.prodMk (measurable_chronologicalIndices δ columns slabs))
lemma timedWordFold_indicesMarkedWord {S : Type*} [MeasurableSpace S]
    (step : S → (ℕ × Payload) → S) (initial : S) (δ : ℝ≥0)
    (sample : Sample) (indices : List EventIndex) (time : ℝ) :
    timedWordFold step initial time (indicesMarkedWord δ sample indices) =
      ((indices.filter (fun i => eventTime δ sample i.1 i.2 ≤ time)).map
        (fun i => (i.1.1,(mark sample i.1 i.2).2))).foldl step initial := by
  rw [timedWordFold_eq_filter,indicesMarkedWord_list,List.filter_map,List.map_map]
  rfl
def cellIndexList (sample : Sample) {N : ℕ} (address : Fin N → Cell) : List (Cell × ℕ) :=
  (List.ofFn (fun j => List.ofFn (fun r : Fin (count sample (address j)) => (address j,r.val)))).flatten
lemma cellIndexList_mem (sample : Sample) {N : ℕ} (address : Fin N → Cell) (i : Cell × ℕ) :
    i ∈ cellIndexList sample address ↔ ∃ j,address j=i.1 ∧ i.2<count sample (address j) := by
  constructor
  · intro hi
    obtain ⟨l,hl,hi⟩ := List.mem_flatten.mp hi
    obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hl
    obtain ⟨r,hr⟩ := List.mem_ofFn.mp hi
    refine ⟨j,congrArg Prod.fst hr,?_⟩
    have hval : r.val=i.2 := congrArg Prod.snd hr
    exact hval ▸ r.isLt
  · rintro ⟨j,hj,hr⟩
    apply List.mem_flatten.mpr
    refine ⟨_,List.mem_ofFn.mpr ⟨j,rfl⟩,?_⟩
    exact List.mem_ofFn.mpr ⟨⟨i.2,hr⟩,Prod.ext hj rfl⟩
lemma cellIndexList_nodup (sample : Sample) {N : ℕ} (address : Fin N → Cell)
    (hi : Function.Injective address) : (cellIndexList sample address).Nodup := by
  apply List.nodup_flatten.mpr
  constructor
  · intro l hl
    obtain ⟨j,rfl⟩ := List.mem_ofFn.mp hl
    apply List.nodup_ofFn.mpr
    intro r s hrs
    exact Fin.ext (congrArg Prod.snd hrs)
  · apply List.pairwise_ofFn.mpr
    intro j k hjk
    apply List.disjoint_left.mpr
    intro i hij hik
    obtain ⟨r,hr⟩ := List.mem_ofFn.mp hij
    obtain ⟨s,hs⟩ := List.mem_ofFn.mp hik
    exact (ne_of_lt hjk) (hi (congrArg Prod.fst (hr.trans hs.symm)))
lemma cellIndexList_perm_window (sample : Sample) {N : ℕ} (address : Fin N → Cell)
    (hi : Function.Injective address) (C S : ℕ)
    (hcover : ∀ c : Cell,(∃ j,address j=c) ↔ c.1<C ∧ c.2<S) :
    (cellIndexList sample address).Perm (finiteWindowIndices sample C S).toList := by
  apply (List.perm_ext_iff_of_nodup (cellIndexList_nodup sample address hi) (Finset.nodup_toList _)).mpr
  intro i
  rw [cellIndexList_mem]
  simp only [Finset.mem_toList,finiteWindowIndices_mem]
  constructor
  · rintro ⟨j,hj,hr⟩
    have hc := (hcover i.1).mp ⟨j,hj⟩
    exact ⟨hc.1,hc.2,hj ▸ hr⟩
  · rintro ⟨hc,hs,hr⟩
    obtain ⟨j,hj⟩ := (hcover i.1).mpr ⟨hc,hs⟩
    exact ⟨j,hj,hj.symm ▸ hr⟩
lemma flatten_familyFromTuple {M : Type*} (n : ℕ) (v : Fin (n+1) → WordSigma M) :
    flattenWordFamily n (familyFromTuple n v) = (List.ofFn (fun j => List.ofFn (v j).2)).flatten := by
  induction n with
  | zero => simp [flattenWordFamily,familyFromTuple,List.ofFn_succ]
  | succ n ih => simp only [flattenWordFamily,familyFromTuple,List.ofFn_succ,List.flatten_cons,ih]
lemma actualCellFamily_merged_list (δ : ℝ≥0) (n : ℕ) (address : Fin (n+1) → Cell) (sample : Sample) :
    List.ofFn (mapWord (decorateCellMark δ address) (mergeWordFamily n (actualCellFamily n address sample))).2 =
      (cellIndexList sample address).map (indexedMarkedEvent δ sample) := by
  change List.ofFn ((decorateCellMark δ address) ∘ (mergeWordFamily n (actualCellFamily n address sample)).2) = _
  rw [← List.map_ofFn,mergeWordFamily_list]
  unfold actualCellFamily
  rw [flatten_familyFromTuple]
  simp only [cellIndexList,List.map_flatten,List.map_ofFn,Function.comp_def,mapWord,takeWord,iidPrefix,
    decorateCellMark,indexedMarkedEvent,eventTime,mark,CountableMarkedLocalClocks.count] <;> rfl
lemma actualCellFamily_chronological_eq (δ : ℝ≥0) (n : ℕ) (address : Fin (n+1) → Cell)
    (hi : Function.Injective address) (C S : ℕ)
    (hcover : ∀ c : Cell,(∃ j,address j=c) ↔ c.1<C ∧ c.2<S) (sample : Sample)
    (hno : Function.Injective (fun i : EventIndex => eventTime δ sample i.1 i.2)) :
    finiteClockMarkedWord δ sample C S =
      sortedPairedWord (mapWord (decorateCellMark δ address) (mergeWordFamily n (actualCellFamily n address sample))) := by
  let indices := (finiteWindowIndices sample C S).toList
  let encode := indexedMarkedEvent δ sample
  let u := mapWord (decorateCellMark δ address) (mergeWordFamily n (actualCellFamily n address sample))
  have hup : (List.ofFn u.2).Perm (indices.map encode) := by
    rw [show List.ofFn u.2=(cellIndexList sample address).map encode from actualCellFamily_merged_list δ n address sample]
    exact (cellIndexList_perm_window sample address hi C S hcover).map encode
  have hkey : Set.InjOn Prod.fst {x | x ∈ indices.map encode} := by
    intro a ha b hb he
    obtain ⟨i,_,rfl⟩ := List.mem_map.mp ha
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp hb
    exact congrArg encode (hno he)
  apply (List.equivSigmaTuple (α := ℝ × (ℕ × Payload))).symm.injective
  change List.ofFn (indicesMarkedWord δ sample (chronologicalIndices δ sample C S)).2 =
    List.ofFn (sortedPairedWord u).2
  rw [indicesMarkedWord_list]
  change (indices.insertionSort (timeLE δ sample)).map encode = List.ofFn (sortedPairedWord u).2
  exact chronologicalLists_eq Prod.fst (indices.map encode) _ _ hkey
    ((List.perm_insertionSort (timeLE δ sample) indices).map encode)
    ((sortedPairedWord_list_perm u).trans hup)
    ((List.pairwise_insertionSort (timeLE δ sample) indices).map encode (fun _ _ h => h))
    (sortedPairedWord_list_pairwise u)
lemma finiteClockMarkedWord_law (κ δ : ℝ≥0) (hκ : 0 < κ) (hδ : 0 < δ)
    (C S : ℕ) [NeZero C] [NeZero S] :
    (clockMeasure κ δ).map (fun sample => finiteClockMarkedWord δ sample C S) =
      (poissonWordLaw (((C : ℝ≥0)*κ)*((S : ℝ≥0)*δ))
        ((intervalTimeLaw ((S : ℝ≥0)*δ)).prod (columnPayloadLaw C))).map sortedPairedWord := by
  calc
    _ = (clockMeasure κ δ).map (actualClockWindowWord δ C S) := by
      apply Measure.map_congr
      filter_upwards [markedClock_noTies κ δ hδ] with sample hn
      exact actualCellFamily_chronological_eq δ (C*S-1)
        (rectangularCellAddress C S (Nat.pos_of_ne_zero (NeZero.ne C)) (Nat.pos_of_ne_zero (NeZero.ne S)))
        (rectangularCellAddress_injective C S _ _) C S (rectangularCellAddress_cover C S _ _) sample
        (fun i j he => by by_contra hij; exact hn i j hij he)
    _ = _ := actualClockWindowWord_law κ δ hκ hδ C S

theorem chronologicalIndices_filter_horizon (duration : ℝ≥0) (hduration : 0<duration) (sample : Sample)
    (hgood : GoodClocks duration sample) (columns small large : ℕ) (hslabs : small≤large)
    (time : ℝ) (htime : time≤(small : ℝ)*duration) :
    (chronologicalIndices duration sample columns large).filter (fun index => eventTime duration sample index.1 index.2≤time)=
      (chronologicalIndices duration sample columns small).filter (fun index => eventTime duration sample index.1 index.2≤time) := by
  have hwindow : (finiteWindowIndices sample columns large).filter (fun index => eventTime duration sample index.1 index.2≤time)=
      (finiteWindowIndices sample columns small).filter (fun index => eventTime duration sample index.1 index.2≤time) := by
    ext index
    simp only [Finset.mem_filter,finiteWindowIndices_mem]
    constructor
    · rintro ⟨⟨hc,hs,hr⟩,ht⟩
      refine ⟨⟨hc,?_,hr⟩,ht⟩
      by_contra h
      have hn : (small : ℝ) ≤ index.1.2 := by exact_mod_cast (show small ≤ index.1.2 by omega)
      have hpos := (hgood.1 index.1 index.2).1
      have hmul := mul_le_mul_of_nonneg_right hn duration.2
      have hstrict : (small : ℝ)*duration<eventTime duration sample index.1 index.2 :=
        lt_of_le_of_lt hmul (lt_add_of_pos_right _ hpos)
      exact (not_lt_of_ge htime) (hstrict.trans_le ht)
    · rintro ⟨⟨hc,hs,hr⟩,ht⟩
      exact ⟨⟨hc,lt_of_lt_of_le hs hslabs,hr⟩,ht⟩
  unfold chronologicalIndices
  rw [sortIndices_filter duration sample hgood.2.1,sortIndices_filter duration sample hgood.2.1]
  simpa only [decide_eq_true_eq] using congrArg
    (fun indices : Finset EventIndex => indices.toList.insertionSort (timeLE duration sample)) hwindow

end
end FiniteRangeLineGraphicalProcess
end Foundation.Rung0

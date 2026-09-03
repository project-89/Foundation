/-
Phase51: deterministic finite-range replay infrastructure. Probability-one
barrier existence and the all-time construction are separate obligations.
-/
import Foundation.Rung0_Substrate.CountableMarkedLocalClocks

namespace Foundation.Rung0
namespace FiniteRangeLineGraphicalProcess

open MeasureTheory ProbabilityTheory Filter Set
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

end
end FiniteRangeLineGraphicalProcess
end Foundation.Rung0

/-
Rung 0 -- marked raw-edge bookkeeping for a finite jump skeleton.

This file keeps the full source and destination state on every observed edge.
A mark is only a predicate on that full raw edge; it does not manufacture a
projected kernel or a new Markov chain.  The rank-indexed search below observes
`X (n + 1)` at raw index `n`, so it is deliberately described as anticipative
relative to the state filtration and no stopping-time theorem is asserted.

Literal `tsum` is intentional here: occupation may be infinite.  Bounds at the
end are conditional comparisons and do not assert finiteness or positivity.
-/
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock
import Mathlib.MeasureTheory.Integral.Lebesgue.Add
import Mathlib.Probability.Process.HittingTime

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal

namespace FiniteMarkedJumpCensor

open FiniteBlockAbsorption
open FinitePushedRateJumpProcess
open FinitePushedRateJumpProcessClock

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## Full-state raw transition laws -/

/-- A mark on a full source/destination edge. -/
abbrev TransitionMark (State : Type*) := State → State → Prop

/-- The joint law of the source state and one sampled successor. -/
noncomputable def rawTransitionPMF (row : State → PMF State)
    (distribution : PMF State) : PMF (State × State) :=
  distribution.bind fun source ↦ (row source).map (Prod.mk source)

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
theorem rawTransitionPMF_apply (row : State → PMF State)
    (distribution : PMF State) (source next : State) :
    rawTransitionPMF row distribution (source, next) =
      distribution source * row source next := by
  classical
  simp only [rawTransitionPMF, PMF.bind_apply, PMF.map_apply, tsum_fintype]
  rw [Finset.sum_eq_single source]
  · simp
  · intro other _ hother
    simp [Ne.symm hother]
  · simp

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem rawTransitionPMF_map_fst (row : State → PMF State)
    (distribution : PMF State) :
    (rawTransitionPMF row distribution).map Prod.fst = distribution := by
  unfold rawTransitionPMF
  rw [PMF.map_bind]
  have hrows :
      (fun source ↦ ((row source).map (Prod.mk source)).map Prod.fst) =
        PMF.pure := by
    funext source
    rw [PMF.map_comp]
    change (row source).map (Function.const State source) = PMF.pure source
    exact PMF.map_const (row source) source
  rw [hrows, PMF.bind_pure]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem rawTransitionPMF_map_snd (row : State → PMF State)
    (distribution : PMF State) :
    (rawTransitionPMF row distribution).map Prod.snd =
      distribution.bind row := by
  unfold rawTransitionPMF
  rw [PMF.map_bind]
  apply congrArg (PMF.bind distribution)
  funext source
  rw [PMF.map_comp]
  change (row source).map id = row source
  exact PMF.map_id (row source)

/-- Marked mass in the row leaving one source state. -/
noncomputable def markedRowMass (mark : TransitionMark State)
    (row : State → PMF State) (source : State) : ℝ≥0∞ :=
  predicateMass (mark source) (row source)

/-- Marked mass in the full raw source/destination law. -/
noncomputable def markedFlow (mark : TransitionMark State)
    (row : State → PMF State) (distribution : PMF State) : ℝ≥0∞ :=
  predicateMass (fun edge : State × State ↦ mark edge.1 edge.2)
    (rawTransitionPMF row distribution)

omit [Nonempty State] in
theorem markedFlow_eq_sum (mark : TransitionMark State)
    (row : State → PMF State) (distribution : PMF State) :
    markedFlow mark row distribution =
      ∑ source : State, distribution source * markedRowMass mark row source := by
  classical
  unfold markedFlow markedRowMass predicateMass
  simp only [PMF.toMeasure_apply_fintype]
  rw [Fintype.sum_prod_type]
  apply Finset.sum_congr rfl
  intro source _
  calc
    ∑ next : State,
        {edge : State × State | mark edge.1 edge.2}.indicator
          (rawTransitionPMF row distribution) (source, next) =
        ∑ next : State, distribution source *
          {next : State | mark source next}.indicator (row source) next := by
      apply Finset.sum_congr rfl
      intro next _
      by_cases hmark : mark source next
      · simp only [Set.indicator_apply]
        simp [hmark, rawTransitionPMF_apply]
      · simp only [Set.indicator_apply]
        simp [hmark]
    _ = distribution source *
        ∑ next : State,
          {next : State | mark source next}.indicator (row source) next := by
      rw [Finset.mul_sum]

omit [Nonempty State] [DecidableEq State] in
theorem markedRowMass_eq_zero_of_no_marked_next
    {mark : TransitionMark State} {row : State → PMF State} {source : State}
    (hno : ∀ next, ¬ mark source next) :
    markedRowMass mark row source = 0 := by
  classical
  unfold markedRowMass predicateMass
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq]
  apply Finset.sum_eq_zero
  intro next _
  simp [hno next]

omit [Nonempty State] in
theorem markedFlow_eq_zero_of_no_marked_next
    {mark : TransitionMark State} {row : State → PMF State}
    {distribution : PMF State}
    (hno : ∀ source next, ¬ mark source next) :
    markedFlow mark row distribution = 0 := by
  rw [markedFlow_eq_sum]
  apply Finset.sum_eq_zero
  intro source _
  rw [markedRowMass_eq_zero_of_no_marked_next (hno source), mul_zero]

omit [Nonempty State] [DecidableEq State] in
/-- A row's marked and unmarked masses partition its full probability mass. -/
theorem markedRowMass_add_complement (mark : TransitionMark State)
    (row : State → PMF State) (source : State) :
    markedRowMass mark row source +
        markedRowMass (fun current next ↦ ¬ mark current next) row source = 1 := by
  exact predicateMass_add_compl (mark source) (row source)

omit [Nonempty State] [DecidableEq State] in
/-- Marked and unmarked full-edge flows partition the joint transition law. -/
theorem markedFlow_add_complement (mark : TransitionMark State)
    (row : State → PMF State) (distribution : PMF State) :
    markedFlow mark row distribution +
        markedFlow (fun source next ↦ ¬ mark source next) row distribution = 1 := by
  exact predicateMass_add_compl
    (fun edge : State × State ↦ mark edge.1 edge.2)
    (rawTransitionPMF row distribution)

omit [Nonempty State] [DecidableEq State] in
/-- If every marked atom has zero row mass, the whole marked row mass is zero. -/
theorem markedRowMass_eq_zero_of_marked_atom_zero
    {mark : TransitionMark State} {row : State → PMF State} {source : State}
    (hzero : ∀ next, mark source next → row source next = 0) :
    markedRowMass mark row source = 0 := by
  classical
  unfold markedRowMass predicateMass
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq]
  apply Finset.sum_eq_zero
  intro next _
  by_cases hmark : mark source next
  · simp [hmark, hzero next hmark]
  · simp [hmark]

omit [Nonempty State] in
/-- Statewise zero mass on marked atoms implies zero marked full-edge flow. -/
theorem markedFlow_eq_zero_of_marked_atom_zero
    {mark : TransitionMark State} {row : State → PMF State}
    {distribution : PMF State}
    (hzero : ∀ source next, mark source next → row source next = 0) :
    markedFlow mark row distribution = 0 := by
  rw [markedFlow_eq_sum]
  apply Finset.sum_eq_zero
  intro source _
  rw [markedRowMass_eq_zero_of_marked_atom_zero (hzero source), mul_zero]

/-! ## Raw-edge indicators and finite prefixes -/

/-- The full raw edge at index `n`. -/
def rawTransition (n : ℕ) (path : ℕ → State) : State × State :=
  (path n, path (n + 1))

/-- Whether raw edge `n` carries the supplied mark. -/
def RawMarked (mark : TransitionMark State) (n : ℕ)
    (path : ℕ → State) : Prop :=
  mark (path n) (path (n + 1))

/-- The `ENNReal` indicator of one marked raw edge. -/
noncomputable def markedIndicator (mark : TransitionMark State) (n : ℕ)
    (path : ℕ → State) : ℝ≥0∞ :=
  @ite ℝ≥0∞ (RawMarked mark n path) (Classical.propDecidable _) 1 0

/-- The natural-valued indicator used by the prefix count. -/
noncomputable def markedNatIndicator (mark : TransitionMark State) (n : ℕ)
    (path : ℕ → State) : ℕ :=
  @ite ℕ (RawMarked mark n path) (Classical.propDecidable _) 1 0

/-- Number of marked edges with raw index strictly below `horizon`. -/
noncomputable def markedPrefixCount (mark : TransitionMark State) (horizon : ℕ)
    (path : ℕ → State) : ℕ :=
  @Nat.count (fun n ↦ RawMarked mark n path)
    (fun _ ↦ Classical.propDecidable _) horizon

/-- Number of unmarked edges with raw index strictly below `horizon`. -/
noncomputable def unmarkedPrefixCount (mark : TransitionMark State)
    (horizon : ℕ) (path : ℕ → State) : ℕ :=
  horizon - markedPrefixCount mark horizon path

/-- `ENNReal` occupation of marked edges before a finite horizon. -/
noncomputable def markedPrefixOccupation (mark : TransitionMark State) (horizon : ℕ)
    (path : ℕ → State) : ℝ≥0∞ :=
  ∑ n ∈ Finset.range horizon, markedIndicator mark n path

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem markedPrefixCount_zero (mark : TransitionMark State)
    (path : ℕ → State) : markedPrefixCount mark 0 path = 0 := by
  simp [markedPrefixCount]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem markedPrefixCount_succ (mark : TransitionMark State) (horizon : ℕ)
    (path : ℕ → State) :
    markedPrefixCount mark (horizon + 1) path =
      markedPrefixCount mark horizon path +
        markedNatIndicator mark horizon path := by
  classical
  simpa [markedPrefixCount, markedNatIndicator] using
    (@Nat.count_succ (fun n ↦ RawMarked mark n path)
      (fun n ↦ Classical.propDecidable _) horizon)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem markedPrefixCount_mono (mark : TransitionMark State)
    (path : ℕ → State) : Monotone (fun n ↦ markedPrefixCount mark n path) := by
  classical
  exact @Nat.count_monotone (fun n ↦ RawMarked mark n path)
    (fun n ↦ Classical.propDecidable _)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem markedPrefixCount_le (mark : TransitionMark State) (horizon : ℕ)
    (path : ℕ → State) : markedPrefixCount mark horizon path ≤ horizon := by
  classical
  exact @Nat.count_le (fun n ↦ RawMarked mark n path)
    (fun n ↦ Classical.propDecidable _) horizon

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem markedPrefixOccupation_zero (mark : TransitionMark State)
    (path : ℕ → State) : markedPrefixOccupation mark 0 path = 0 := by
  simp [markedPrefixOccupation]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem markedPrefixOccupation_succ (mark : TransitionMark State)
    (horizon : ℕ) (path : ℕ → State) :
    markedPrefixOccupation mark (horizon + 1) path =
      markedPrefixOccupation mark horizon path + markedIndicator mark horizon path := by
  simp [markedPrefixOccupation, Finset.sum_range_succ]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem markedPrefixOccupation_eq_count (mark : TransitionMark State)
    (horizon : ℕ) (path : ℕ → State) :
    markedPrefixOccupation mark horizon path =
      (markedPrefixCount mark horizon path : ℝ≥0∞) := by
  induction horizon with
  | zero => simp
  | succ horizon ih =>
      rw [markedPrefixOccupation_succ, markedPrefixCount_succ, Nat.cast_add]
      rw [ih]
      unfold markedIndicator markedNatIndicator
      split_ifs <;> simp

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem markedPrefixCount_add_complement (mark : TransitionMark State)
    (horizon : ℕ) (path : ℕ → State) :
    markedPrefixCount mark horizon path +
        unmarkedPrefixCount mark horizon path = horizon := by
  unfold unmarkedPrefixCount
  exact Nat.add_sub_of_le (markedPrefixCount_le mark horizon path)

/-! ## Measurability of the raw observables -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem measurable_rawTransition (n : ℕ) : Measurable
    (rawTransition n : (ℕ → State) → State × State) := by
  exact (measurable_pi_apply n).prodMk (measurable_pi_apply (n + 1))

omit [Nonempty State] [DecidableEq State] in
theorem measurableSet_rawMarked (mark : TransitionMark State) (n : ℕ) :
    MeasurableSet {path : ℕ → State | RawMarked mark n path} := by
  have hedge : MeasurableSet
      {edge : State × State | mark edge.1 edge.2} := MeasurableSet.of_discrete
  simpa [RawMarked, rawTransition] using
    hedge.preimage (measurable_rawTransition n)

omit [Nonempty State] [DecidableEq State] in
theorem measurable_markedIndicator (mark : TransitionMark State) (n : ℕ) :
    Measurable (markedIndicator mark n : (ℕ → State) → ℝ≥0∞) := by
  classical
  unfold markedIndicator
  exact Measurable.ite (measurableSet_rawMarked mark n)
    measurable_const measurable_const

omit [Nonempty State] [DecidableEq State] in
theorem measurable_markedNatIndicator (mark : TransitionMark State) (n : ℕ) :
    Measurable (markedNatIndicator mark n : (ℕ → State) → ℕ) := by
  classical
  unfold markedNatIndicator
  exact Measurable.ite (measurableSet_rawMarked mark n)
    measurable_const measurable_const

omit [Nonempty State] [DecidableEq State] in
theorem measurable_markedPrefixCount (mark : TransitionMark State) : ∀ horizon,
    Measurable (markedPrefixCount mark horizon : (ℕ → State) → ℕ)
  | 0 => by
      change Measurable (fun _ : ℕ → State ↦ (0 : ℕ))
      exact measurable_const
  | horizon + 1 => by
      rw [show markedPrefixCount mark (horizon + 1) =
          fun path ↦ markedPrefixCount mark horizon path +
            markedNatIndicator mark horizon path by
        funext path
        exact markedPrefixCount_succ mark horizon path]
      exact (measurable_markedPrefixCount mark horizon).add
        (measurable_markedNatIndicator mark horizon)

omit [Nonempty State] [DecidableEq State] in
theorem measurable_markedPrefixOccupation (mark : TransitionMark State)
    (horizon : ℕ) : Measurable
    (markedPrefixOccupation mark horizon : (ℕ → State) → ℝ≥0∞) := by
  unfold markedPrefixOccupation
  exact Finset.measurable_sum (Finset.range horizon) fun n _ ↦
    measurable_markedIndicator mark n

/-! ## Rank-indexed marked-edge search -/

/-- The observation searched by `markedRawIndex`: the number of earlier
marked edges and the current full raw edge. -/
def markedObservation (mark : TransitionMark State) (n : ℕ)
    (path : ℕ → State) : ℕ × (State × State) :=
  (markedPrefixCount mark n path, rawTransition n path)

/-- Observation set selecting the edge with a specified zero-based marked
rank. -/
def markedObservationTarget (mark : TransitionMark State) (rank : ℕ) :
    Set (ℕ × (State × State)) :=
  {observation | observation.1 = rank ∧
    mark observation.2.1 observation.2.2}

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem markedObservation_mem_target_iff (mark : TransitionMark State)
    (rank n : ℕ) (path : ℕ → State) :
    markedObservation mark n path ∈ markedObservationTarget mark rank ↔
      markedPrefixCount mark n path = rank ∧ RawMarked mark n path := by
  rfl

omit [Nonempty State] [DecidableEq State] in
theorem measurable_markedObservation (mark : TransitionMark State) (n : ℕ) :
    Measurable (markedObservation mark n :
      (ℕ → State) → ℕ × (State × State)) := by
  exact (measurable_markedPrefixCount mark n).prodMk
    (measurable_rawTransition n)

/-- Fail-closed location of the edge carrying zero-based marked rank `rank`.
The value is `⊤` when that marked edge never occurs.  Because the observation
at `n` reads the destination `X (n+1)`, this is not exposed as a stopping time
for the state filtration. -/
noncomputable def markedRawIndex (mark : TransitionMark State) (rank : ℕ)
    (path : ℕ → State) : ℕ∞ :=
  hittingAfter (markedObservation mark)
    (markedObservationTarget mark rank) 0 path

omit [Nonempty State] [DecidableEq State] in
/-- The rank search is a measurable extended-natural random variable.  The
constant filtration used in this proof contains all path information; it does
not turn the anticipative search into a stopping time for the state filtration. -/
theorem measurable_markedRawIndex (mark : TransitionMark State) (rank : ℕ) :
    Measurable (markedRawIndex mark rank : (ℕ → State) → ℕ∞) := by
  let filtration : Filtration ℕ
      (inferInstance : MeasurableSpace (ℕ → State)) :=
    Filtration.const ℕ (inferInstance : MeasurableSpace (ℕ → State)) le_rfl
  have hadapted : Adapted filtration (markedObservation mark) := by
    intro n
    exact measurable_markedObservation mark n
  have htarget : MeasurableSet (markedObservationTarget mark rank) :=
    MeasurableSet.of_discrete
  have hstopping := hadapted.isStoppingTime_hittingAfter (n := 0) htarget
  rw [ENat.measurable_iff]
  intro n
  change MeasurableSet
    {path : ℕ → State | markedRawIndex mark rank path = (n : ℕ∞)}
  have heq := hstopping.measurableSet_eq n
  have hambient := filtration.le n _ heq
  convert hambient using 1

/-! ## Exact finite specifications of the fail-closed search -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
private theorem exists_rank_edge_of_lt_prefixCount
    (mark : TransitionMark State) (path : ℕ → State) (rank : ℕ) :
    ∀ horizon, rank < markedPrefixCount mark (horizon + 1) path →
      ∃ n ≤ horizon,
        markedPrefixCount mark n path = rank ∧ RawMarked mark n path
  | 0, hlt => by
      rw [markedPrefixCount_succ, markedPrefixCount_zero] at hlt
      by_cases hmark : RawMarked mark 0 path
      · have hrank : rank = 0 := by
          simp [markedNatIndicator, hmark] at hlt
          omega
        refine ⟨0, le_rfl, ?_, hmark⟩
        simp [hrank]
      · simp [markedNatIndicator, hmark] at hlt
  | horizon + 1, hlt => by
      rw [markedPrefixCount_succ] at hlt
      by_cases hmark : RawMarked mark (horizon + 1) path
      · simp only [markedNatIndicator, if_pos hmark] at hlt
        by_cases hearlier : rank < markedPrefixCount mark (horizon + 1) path
        · obtain ⟨n, hn, hcount, hnmark⟩ :=
            exists_rank_edge_of_lt_prefixCount mark path rank horizon hearlier
          exact ⟨n, hn.trans (Nat.le_succ _), hcount, hnmark⟩
        · have heq : rank = markedPrefixCount mark (horizon + 1) path := by omega
          exact ⟨horizon + 1, le_rfl, heq.symm, hmark⟩
      · simp only [markedNatIndicator, if_neg hmark, add_zero] at hlt
        obtain ⟨n, hn, hcount, hnmark⟩ :=
          exists_rank_edge_of_lt_prefixCount mark path rank horizon hlt
        exact ⟨n, hn.trans (Nat.le_succ _), hcount, hnmark⟩

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
private theorem rank_lt_prefixCount_of_rank_edge
    (mark : TransitionMark State) (path : ℕ → State)
    {rank n horizon : ℕ} (hn : n ≤ horizon)
    (hcount : markedPrefixCount mark n path = rank)
    (hmark : RawMarked mark n path) :
    rank < markedPrefixCount mark (horizon + 1) path := by
  have hsucc : markedPrefixCount mark (n + 1) path = rank + 1 := by
    rw [markedPrefixCount_succ, hcount]
    simp [markedNatIndicator, hmark]
  have hmono := markedPrefixCount_mono mark path (Nat.succ_le_succ hn)
  calc
    rank < rank + 1 := Nat.lt_succ_self rank
    _ = markedPrefixCount mark (n + 1) path := hsucc.symm
    _ ≤ markedPrefixCount mark (horizon + 1) path := hmono

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The rank index lies at or before `horizon` exactly when the first
`horizon+1` raw edges contain more than `rank` marks. -/
theorem markedRawIndex_le_iff (mark : TransitionMark State) (rank horizon : ℕ)
    (path : ℕ → State) :
    markedRawIndex mark rank path ≤ (horizon : ℕ∞) ↔
      rank < markedPrefixCount mark (horizon + 1) path := by
  change (hittingAfter (markedObservation mark)
      (markedObservationTarget mark rank) 0 path : WithTop ℕ) ≤
      (horizon : WithTop ℕ) ↔
    rank < markedPrefixCount mark (horizon + 1) path
  have hsearch := hittingAfter_le_iff
    (u := markedObservation mark) (s := markedObservationTarget mark rank)
    (n := 0) (i := horizon) (ω := path)
  constructor
  · intro hle
    obtain ⟨n, ⟨_, hn⟩, htarget⟩ := hsearch.1 hle
    rw [markedObservation_mem_target_iff] at htarget
    exact rank_lt_prefixCount_of_rank_edge mark path hn htarget.1 htarget.2
  · intro hlt
    obtain ⟨n, hn, hcount, hmark⟩ :=
      exists_rank_edge_of_lt_prefixCount mark path rank horizon hlt
    exact hsearch.2 ⟨n, ⟨Nat.zero_le n, hn⟩,
      (markedObservation_mem_target_iff mark rank n path).2 ⟨hcount, hmark⟩⟩

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Finite-value specification: raw index `n` carries rank `rank` exactly when
there were `rank` earlier marks and edge `n` is marked. -/
theorem markedRawIndex_eq_coe_iff (mark : TransitionMark State) (rank n : ℕ)
    (path : ℕ → State) :
    markedRawIndex mark rank path = (n : ℕ∞) ↔
      markedPrefixCount mark n path = rank ∧ RawMarked mark n path := by
  constructor
  · intro heq
    change hittingAfter (markedObservation mark)
      (markedObservationTarget mark rank) 0 path = (n : WithTop ℕ) at heq
    have hsearch := hittingAfter_le_iff
      (u := markedObservation mark) (s := markedObservationTarget mark rank)
      (n := 0) (i := n) (ω := path)
    have hle : hittingAfter (markedObservation mark)
        (markedObservationTarget mark rank) 0 path ≤ (n : WithTop ℕ) :=
      heq.le
    obtain ⟨j, hj, hjmem⟩ := hsearch.1 hle
    have hmin : hittingAfter (markedObservation mark)
        (markedObservationTarget mark rank) 0 path ≤ (j : WithTop ℕ) :=
      hittingAfter_le_of_mem hj.1 hjmem
    have hnj : n ≤ j := by
      rw [heq] at hmin
      exact_mod_cast hmin
    have hjeq : j = n := le_antisymm hj.2 hnj
    subst j
    exact (markedObservation_mem_target_iff mark rank n path).1 hjmem
  · rintro ⟨hcount, hmark⟩
    apply le_antisymm
    · exact (markedRawIndex_le_iff mark rank n path).2
        (rank_lt_prefixCount_of_rank_edge mark path le_rfl hcount hmark)
    · by_contra hnot
      have hlt : markedRawIndex mark rank path < (n : ℕ∞) :=
        lt_of_not_ge hnot
      change hittingAfter (markedObservation mark)
        (markedObservationTarget mark rank) 0 path < (n : WithTop ℕ) at hlt
      have hsearch := hittingAfter_lt_iff
        (u := markedObservation mark) (s := markedObservationTarget mark rank)
        (n := 0) (i := n) (ω := path)
      obtain ⟨j, ⟨_, hjn⟩, hjtarget⟩ := hsearch.1 hlt
      rw [markedObservation_mem_target_iff] at hjtarget
      have hstrict := markedPrefixCount_mono mark path
      have hcountlt : markedPrefixCount mark j path <
          markedPrefixCount mark n path := by
        rw [markedPrefixCount, markedPrefixCount]
        classical
        exact Nat.count_strict_mono hjtarget.2 hjn
      omega

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The fail-closed search is monotone in marked rank. -/
theorem markedRawIndex_mono (mark : TransitionMark State) (path : ℕ → State) :
    Monotone (fun rank ↦ markedRawIndex mark rank path) := by
  intro first second hle
  change markedRawIndex mark first path ≤ markedRawIndex mark second path
  by_cases htop : markedRawIndex mark second path = ⊤
  · rw [htop]
    exact le_top
  · obtain ⟨n, hn⟩ := ENat.ne_top_iff_exists.mp htop
    have hsecond := (markedRawIndex_eq_coe_iff mark second n path).1 hn.symm
    rw [← hn]
    exact (markedRawIndex_le_iff mark first n path).2
      (lt_of_le_of_lt hle
        (rank_lt_prefixCount_of_rank_edge mark path le_rfl hsecond.1 hsecond.2))

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Distinct ranks have strictly ordered indices whenever the later rank is
finite.  No global strict-monotonicity claim is possible because exhausted
ranks all fail closed to `⊤`. -/
theorem markedRawIndex_strict_of_lt_of_ne_top (mark : TransitionMark State)
    (path : ℕ → State) {first second : ℕ} (hlt : first < second)
    (hfinite : markedRawIndex mark second path ≠ ⊤) :
    markedRawIndex mark first path < markedRawIndex mark second path := by
  obtain ⟨n, hn⟩ := ENat.ne_top_iff_exists.mp hfinite
  have hsecond := (markedRawIndex_eq_coe_iff mark second n path).1 hn.symm
  have hnpos : 0 < n := by
    by_contra hnot
    have hnzero : n = 0 := Nat.eq_zero_of_not_pos hnot
    subst n
    have hsecondzero : second = 0 := by simpa using hsecond.1.symm
    omega
  have hbefore : first < markedPrefixCount mark n path := by omega
  have hle : markedRawIndex mark first path ≤ ((n - 1 : ℕ) : ℕ∞) := by
    apply (markedRawIndex_le_iff mark first (n - 1) path).2
    rw [Nat.sub_add_cancel hnpos]
    exact hbefore
  calc
    markedRawIndex mark first path ≤ ((n - 1 : ℕ) : ℕ∞) := hle
    _ < (n : ℕ∞) := by exact_mod_cast Nat.sub_lt hnpos zero_lt_one
    _ = markedRawIndex mark second path := hn

/-! ## The exact raw-edge law of the direct skeleton -/

/-- The adjacent full-state edge at raw index `n` has the source marginal at
`n`, followed by the actual direct jump row selected by that source. -/
theorem skeletonMeasure_map_rawTransition (system : RateSystem State)
    (initial : State) (n : ℕ) :
    Measure.map (rawTransition n) (skeletonMeasure system initial) =
      (rawTransitionPMF system.jumpRow
        (iteratePMF system.jumpRow initial n)).toMeasure := by
  apply Measure.ext_of_singleton
  rintro ⟨source, next⟩
  let lastIndex : Finset.Iic n := ⟨n, Finset.mem_Iic.mpr le_rfl⟩
  let prefixSource : Set ((i : Finset.Iic n) → State) :=
    {history | history lastIndex = source}
  let nextSingleton : Set State := {next}
  let joint : (ℕ → State) → ((i : Finset.Iic n) → State) × State :=
    fun path ↦ (Preorder.frestrictLe n path, path (n + 1))
  have hprefix : MeasurableSet prefixSource := MeasurableSet.of_discrete
  have hnext : MeasurableSet nextSingleton := measurableSet_singleton next
  have hjoint : Measurable joint :=
    (Preorder.measurable_frestrictLe n).prodMk (measurable_pi_apply (n + 1))
  have hfactor := congrArg
    (fun measure : Measure (((i : Finset.Iic n) → State) × State) ↦
      measure (prefixSource ×ˢ nextSingleton))
    (skeleton_prefix_next_factorization system initial n)
  rw [Measure.compProd_apply_prod hprefix hnext] at hfactor
  rw [Measure.map_apply hjoint (hprefix.prod hnext)] at hfactor
  have hpreimage : joint ⁻¹' (prefixSource ×ˢ nextSingleton) =
      {path : ℕ → State | rawTransition n path = (source, next)} := by
    ext path
    simp [joint, prefixSource, nextSingleton, lastIndex, rawTransition]
  rw [hpreimage] at hfactor
  have hkernel :
      (∫⁻ history in prefixSource,
        prefixJumpKernel system n history nextSingleton
          ∂((skeletonMeasure system initial).map
            (Preorder.frestrictLe n))) =
        system.jumpRow source next *
          (skeletonMeasure system initial).map
            (Preorder.frestrictLe n) prefixSource := by
    calc
      (∫⁻ history in prefixSource,
          prefixJumpKernel system n history nextSingleton
            ∂((skeletonMeasure system initial).map
              (Preorder.frestrictLe n))) =
          ∫⁻ _history in prefixSource, system.jumpRow source next
            ∂((skeletonMeasure system initial).map
              (Preorder.frestrictLe n)) := by
        apply setLIntegral_congr_fun hprefix
        intro history hhistory
        change prefixJumpKernel system n history {next} =
          system.jumpRow source next
        rw [prefixJumpKernel_apply,
          (system.jumpRow (history lastIndex)).toMeasure_apply_singleton next
            (measurableSet_singleton next)]
        rw [show history lastIndex = source by exact hhistory]
      _ = system.jumpRow source next *
          (skeletonMeasure system initial).map
            (Preorder.frestrictLe n) prefixSource :=
        setLIntegral_const prefixSource _
  have hprefixMass :
      (skeletonMeasure system initial).map
          (Preorder.frestrictLe n) prefixSource =
        iteratePMF system.jumpRow initial n source := by
    calc
      (skeletonMeasure system initial).map
          (Preorder.frestrictLe n) prefixSource =
          skeletonMeasure system initial
            ((Preorder.frestrictLe n) ⁻¹' prefixSource) := by
        rw [Measure.map_apply (Preorder.measurable_frestrictLe n) hprefix]
      _ = skeletonMeasure system initial
          {path : ℕ → State | path n = source} := by
        rfl
      _ = Measure.map (fun path : ℕ → State ↦ path n)
          (skeletonMeasure system initial) {source} := by
        rw [Measure.map_apply (measurable_pi_apply n)
          (measurableSet_singleton source)]
        rfl
      _ = (iteratePMF system.jumpRow initial n).toMeasure {source} := by
        rw [skeletonMeasure_map_coordinate]
      _ = iteratePMF system.jumpRow initial n source := by
        rw [(iteratePMF system.jumpRow initial n).toMeasure_apply_singleton source
          (measurableSet_singleton source)]
  rw [Measure.map_apply (measurable_rawTransition n)
    (measurableSet_singleton (source, next))]
  rw [(rawTransitionPMF system.jumpRow
      (iteratePMF system.jumpRow initial n)).toMeasure_apply_singleton (source, next)
    (measurableSet_singleton (source, next)), rawTransitionPMF_apply]
  calc
    skeletonMeasure system initial
        {path : ℕ → State | rawTransition n path = (source, next)} =
        ∫⁻ history in prefixSource,
          prefixJumpKernel system n history nextSingleton
            ∂((skeletonMeasure system initial).map
              (Preorder.frestrictLe n)) := hfactor.symm
    _ = system.jumpRow source next *
        (skeletonMeasure system initial).map
          (Preorder.frestrictLe n) prefixSource := hkernel
    _ = system.jumpRow source next *
        iteratePMF system.jumpRow initial n source := by rw [hprefixMass]
    _ = iteratePMF system.jumpRow initial n source *
        system.jumpRow source next := mul_comm _ _

/-- Exact probability of a marked full-state raw edge at index `n`. -/
theorem skeletonMeasure_rawMarked_exact (system : RateSystem State)
    (initial : State) (mark : TransitionMark State) (n : ℕ) :
    skeletonMeasure system initial
        {path : ℕ → State | RawMarked mark n path} =
      markedFlow mark system.jumpRow
        (iteratePMF system.jumpRow initial n) := by
  have hmap := skeletonMeasure_map_rawTransition system initial n
  have hedge : MeasurableSet
      {edge : State × State | mark edge.1 edge.2} := MeasurableSet.of_discrete
  have hmass := congrArg
    (fun measure : Measure (State × State) ↦
      measure {edge | mark edge.1 edge.2}) hmap
  rw [Measure.map_apply (measurable_rawTransition n) hedge] at hmass
  simpa only [RawMarked, rawTransition, markedFlow, predicateMass,
    Set.preimage_setOf_eq] using hmass

/-- Every sampled full raw edge uses a positive atom of its actual source row,
at each fixed index almost surely. -/
theorem skeleton_jumpRow_positive_ae (system : RateSystem State)
    (initial : State) (n : ℕ) :
    ∀ᵐ path ∂(skeletonMeasure system initial),
      0 < system.jumpRow (path n) (path (n + 1)) := by
  rw [ae_iff]
  have hzero := skeletonMeasure_rawMarked_exact system initial
    (fun source next ↦ system.jumpRow source next = 0) n
  rw [markedFlow_eq_zero_of_marked_atom_zero
    (fun _source _next h ↦ h)] at hzero
  simpa [RawMarked, not_lt] using hzero

/-- Positive actual-row support holds at every raw index simultaneously almost
surely. -/
theorem skeleton_jumpRow_positive_all_ae (system : RateSystem State)
    (initial : State) :
    ∀ᵐ path ∂(skeletonMeasure system initial), ∀ n : ℕ,
      0 < system.jumpRow (path n) (path (n + 1)) := by
  apply ae_all_iff.mpr
  intro n
  exact skeleton_jumpRow_positive_ae system initial n

/-! ## Finite and infinite marked occupation -/

/-- The expectation of one marked indicator is the exact marked full-edge
flow at that raw index. -/
theorem markedIndicator_lintegral (system : RateSystem State) (initial : State)
    (mark : TransitionMark State) (n : ℕ) :
    ∫⁻ path, markedIndicator mark n path ∂(skeletonMeasure system initial) =
      markedFlow mark system.jumpRow
        (iteratePMF system.jumpRow initial n) := by
  have hfun : markedIndicator mark n =
      {path : ℕ → State | RawMarked mark n path}.indicator
        (1 : (ℕ → State) → ℝ≥0∞) := by
    funext path
    by_cases hmark : RawMarked mark n path <;>
      simp [markedIndicator, Set.indicator, hmark]
  rw [hfun, lintegral_indicator_one (measurableSet_rawMarked mark n),
    skeletonMeasure_rawMarked_exact]

/-- Exact finite-horizon Tonelli identity for marked raw edges. -/
theorem markedPrefixOccupation_lintegral (system : RateSystem State)
    (initial : State) (mark : TransitionMark State) (horizon : ℕ) :
    ∫⁻ path, markedPrefixOccupation mark horizon path
        ∂(skeletonMeasure system initial) =
      ∑ n ∈ Finset.range horizon,
        markedFlow mark system.jumpRow
          (iteratePMF system.jumpRow initial n) := by
  unfold markedPrefixOccupation
  rw [lintegral_finsetSum (Finset.range horizon)
    (fun n _ ↦ measurable_markedIndicator mark n)]
  apply Finset.sum_congr rfl
  intro n _
  exact markedIndicator_lintegral system initial mark n

/-- Total marked occupation of the all-time discrete raw skeleton.  The value
may be infinite. -/
noncomputable def markedOccupation (mark : TransitionMark State)
    (path : ℕ → State) : ℝ≥0∞ :=
  ∑' n : ℕ, markedIndicator mark n path

/-- Sum of exact marked flows over all raw skeleton indices.  The value may be
infinite. -/
noncomputable def expectedMarkedOccupation (mark : TransitionMark State)
    (row : State → PMF State) (initial : State) : ℝ≥0∞ :=
  ∑' n : ℕ, markedFlow mark row (iteratePMF row initial n)

omit [Nonempty State] [DecidableEq State] in
theorem measurable_markedOccupation (mark : TransitionMark State) :
    Measurable (markedOccupation mark : (ℕ → State) → ℝ≥0∞) := by
  unfold markedOccupation
  exact Measurable.tsum fun n ↦ measurable_markedIndicator mark n

/-- Exact nonnegative Tonelli identity for total marked occupation; both sides
are allowed to equal `∞`. -/
theorem markedOccupation_lintegral (system : RateSystem State) (initial : State)
    (mark : TransitionMark State) :
    ∫⁻ path, markedOccupation mark path ∂(skeletonMeasure system initial) =
      expectedMarkedOccupation mark system.jumpRow initial := by
  unfold markedOccupation expectedMarkedOccupation
  rw [lintegral_tsum fun n ↦ (measurable_markedIndicator mark n).aemeasurable]
  apply tsum_congr
  intro n
  exact markedIndicator_lintegral system initial mark n

/-! ## The first stopped index and active occupation -/

/-- A stopped source followed by a different destination.  The direct jump row
makes this event null. -/
def stoppedMismatch (system : RateSystem State) : TransitionMark State :=
  fun source next ↦ system.stopped source ∧ next ≠ source

/-- A stopped direct jump row has zero mismatch mass. -/
theorem stoppedMismatch_markedRowMass_zero (system : RateSystem State)
    (source : State) :
    markedRowMass (stoppedMismatch system) system.jumpRow source = 0 := by
  by_cases hstopped : system.stopped source
  · rw [markedRowMass, system.jumpRow_stopped hstopped]
    exact predicateMass_pure_of_not (by simp [stoppedMismatch])
  · apply markedRowMass_eq_zero_of_no_marked_next
    intro next hmismatch
    exact hstopped hmismatch.1

/-- The full raw mismatch flow from stopped sources is zero. -/
theorem stoppedMismatch_markedFlow_zero (system : RateSystem State)
    (distribution : PMF State) :
    markedFlow (stoppedMismatch system) system.jumpRow distribution = 0 := by
  rw [markedFlow_eq_sum]
  apply Finset.sum_eq_zero
  intro source _
  rw [stoppedMismatch_markedRowMass_zero, mul_zero]

/-- At each fixed raw index, a stopped source is followed by that same state
almost surely. -/
theorem skeleton_stopped_step_eq_ae (system : RateSystem State)
    (initial : State) (n : ℕ) :
    ∀ᵐ path ∂(skeletonMeasure system initial),
      system.stopped (path n) → path (n + 1) = path n := by
  rw [ae_iff]
  have hzero := skeletonMeasure_rawMarked_exact system initial
    (stoppedMismatch system) n
  rw [stoppedMismatch_markedFlow_zero] at hzero
  simpa [RawMarked, stoppedMismatch] using hzero

/-- All stopped one-step identities hold simultaneously almost surely. -/
theorem skeleton_stopped_step_eq_all_ae (system : RateSystem State)
    (initial : State) :
    ∀ᵐ path ∂(skeletonMeasure system initial), ∀ n,
      system.stopped (path n) → path (n + 1) = path n := by
  apply ae_all_iff.mpr
  intro n
  exact skeleton_stopped_step_eq_ae system initial n

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
/-- Pointwise induction: adjacent stopped-state equality freezes every later
coordinate at the first stopped state. -/
theorem stopped_freezes_of_step_eq (system : RateSystem State)
    {path : ℕ → State}
    (hstep : ∀ n, system.stopped (path n) → path (n + 1) = path n)
    {first later : ℕ} (hle : first ≤ later)
    (hfirst : system.stopped (path first)) : path later = path first := by
  induction later, hle using Nat.le_induction with
  | base => rfl
  | succ later hfirstLater ih =>
      have hstoppedLater : system.stopped (path later) := by simpa [ih]
      calc
        path (later + 1) = path later := hstep later hstoppedLater
        _ = path first := ih

/-- Once a direct skeleton coordinate is stopped, every later coordinate is
literally the same state, almost surely. -/
theorem skeleton_stopped_freezes_ae (system : RateSystem State)
    (initial : State) :
    ∀ᵐ path ∂(skeletonMeasure system initial), ∀ {first later : ℕ},
      first ≤ later → system.stopped (path first) → path later = path first := by
  filter_upwards [skeleton_stopped_step_eq_all_ae system initial] with path hstep
  intro first later hle hfirst
  exact stopped_freezes_of_step_eq system hstep hle hfirst

/-- True first index whose full skeleton state is stopped. -/
noncomputable def firstStoppedIndex (system : RateSystem State)
    (path : ℕ → State) : ℕ∞ :=
  hittingAfter (fun n path ↦ path n) {state | system.stopped state} 0 path

omit [Nonempty State] in
/-- The first stopped index is a measurable extended-natural random variable. -/
theorem measurable_firstStoppedIndex (system : RateSystem State) : Measurable
    (firstStoppedIndex system : (ℕ → State) → ℕ∞) := by
  let filtration : Filtration ℕ
      (inferInstance : MeasurableSpace (ℕ → State)) :=
    Filtration.const ℕ (inferInstance : MeasurableSpace (ℕ → State)) le_rfl
  have hadapted : Adapted filtration
      (fun n (path : ℕ → State) ↦ path n) := by
    intro n
    exact measurable_pi_apply n
  have hstopped : MeasurableSet {state : State | system.stopped state} :=
    MeasurableSet.of_discrete
  have hstopping := hadapted.isStoppingTime_hittingAfter (n := 0) hstopped
  rw [ENat.measurable_iff]
  intro n
  change MeasurableSet
    {path : ℕ → State | firstStoppedIndex system path = (n : ℕ∞)}
  have heq := hstopping.measurableSet_eq n
  have hambient := filtration.le n _ heq
  convert hambient using 1

omit [Nonempty State] in
/-- Coercing the first stopped index to `ENNReal` preserves measurability. -/
theorem measurable_firstStoppedIndex_toENNReal (system : RateSystem State) :
    Measurable (fun path : ℕ → State ↦
      (firstStoppedIndex system path : ℝ≥0∞)) :=
  (Measurable.of_discrete : Measurable (fun clock : ℕ∞ ↦ (clock : ℝ≥0∞))).comp
    (measurable_firstStoppedIndex system)

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
/-- Before the first stopped index, the named coordinate is active. -/
theorem lt_firstStoppedIndex_implies_active (system : RateSystem State)
    (path : ℕ → State) (n : ℕ)
    (hlt : (n : ℕ∞) < firstStoppedIndex system path) :
    ¬ system.stopped (path n) := by
  exact notMem_of_lt_hittingAfter hlt (Nat.zero_le n)

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
/-- On a path whose stopped states freeze, activity at `n` is equivalent to
being strictly before the first stopped index. -/
theorem lt_firstStoppedIndex_iff_active_of_freezes (system : RateSystem State)
    {path : ℕ → State}
    (hfreeze : ∀ {first later : ℕ}, first ≤ later →
      system.stopped (path first) → path later = path first)
    (n : ℕ) :
    (n : ℕ∞) < firstStoppedIndex system path ↔
      ¬ system.stopped (path n) := by
  constructor
  · exact lt_firstStoppedIndex_implies_active system path n
  · intro hactive
    by_contra hnot
    have hle : firstStoppedIndex system path ≤ (n : ℕ∞) :=
      not_lt.mp hnot
    change hittingAfter (fun n path ↦ path n)
      {state : State | system.stopped state} 0 path ≤ (n : WithTop ℕ) at hle
    have hsearch := hittingAfter_le_iff
      (u := fun n (path : ℕ → State) ↦ path n)
      (s := {state : State | system.stopped state})
      (n := 0) (i := n) (ω := path)
    obtain ⟨first, hfirst, hstopped⟩ := hsearch.1 hle
    have heq := hfreeze hfirst.2 hstopped
    exact hactive (by simpa [heq] using hstopped)

/-- Activity and strict pre-stop time agree simultaneously at every natural
coordinate almost surely. -/
theorem lt_firstStoppedIndex_iff_active_ae (system : RateSystem State)
    (initial : State) :
    ∀ᵐ path ∂(skeletonMeasure system initial), ∀ n : ℕ,
      ((n : ℕ∞) < firstStoppedIndex system path ↔
        ¬ system.stopped (path n)) := by
  filter_upwards [skeleton_stopped_freezes_ae system initial] with path hfreeze
  intro n
  exact lt_firstStoppedIndex_iff_active_of_freezes system hfreeze n

/-! ## Exact first-stop layer cake -/

/-- One unit of strict pre-stop occupation. -/
noncomputable def firstStoppedIndicator (system : RateSystem State) (n : ℕ)
    (path : ℕ → State) : ℝ≥0∞ :=
  if (n : ℕ∞) < firstStoppedIndex system path then 1 else 0

omit [Nonempty State] in
/-- Each strict pre-stop indicator is measurable. -/
theorem measurable_firstStoppedIndicator (system : RateSystem State) (n : ℕ) :
    Measurable (firstStoppedIndicator system n : (ℕ → State) → ℝ≥0∞) := by
  classical
  unfold firstStoppedIndicator
  have hevent : MeasurableSet
      {path : ℕ → State | (n : ℕ∞) < firstStoppedIndex system path} :=
    (MeasurableSet.of_discrete : MeasurableSet
      {clock : ℕ∞ | (n : ℕ∞) < clock}).preimage
        (measurable_firstStoppedIndex system)
  exact Measurable.ite hevent measurable_const measurable_const

/-- Every extended natural is the number of natural indices strictly below
it, with both sides equal to `∞` in the infinite case. -/
theorem enat_toENNReal_eq_tsum_lt (clock : ℕ∞) :
    (clock : ℝ≥0∞) =
      ∑' n : ℕ, if (n : ℕ∞) < clock then 1 else 0 := by
  classical
  by_cases htop : clock = ⊤
  · rw [htop, ENat.toENNReal_top]
    have hfunction :
        (fun n : ℕ ↦
          if (n : ℕ∞) < (⊤ : ℕ∞) then (1 : ℝ≥0∞) else 0) =
          fun _ : ℕ ↦ (1 : ℝ≥0∞) := by
      funext n
      simp
    rw [hfunction, ENNReal.tsum_const_eq_top_of_ne_zero one_ne_zero]
  · obtain ⟨finiteClock, hfiniteClock⟩ := ENat.ne_top_iff_exists.mp htop
    rw [← hfiniteClock, ENat.toENNReal_coe]
    have houtside : ∀ n ∉ Finset.range finiteClock,
        (if (n : ℕ∞) < (finiteClock : ℕ∞)
          then (1 : ℝ≥0∞) else 0) = 0 := by
      intro n hn
      have hle : finiteClock ≤ n := by
        simpa [Finset.mem_range, not_lt] using hn
      have hnot : ¬ (n : ℕ∞) < (finiteClock : ℕ∞) := by
        exact_mod_cast (not_lt.mpr hle)
      simp [hnot]
    calc
      (finiteClock : ℝ≥0∞) =
          ∑ _n ∈ Finset.range finiteClock, (1 : ℝ≥0∞) := by simp
      _ = ∑ n ∈ Finset.range finiteClock,
          if (n : ℕ∞) < (finiteClock : ℕ∞) then 1 else 0 := by
        apply Finset.sum_congr rfl
        intro n hn
        have hlt : (n : ℕ∞) < (finiteClock : ℕ∞) := by
          exact_mod_cast Finset.mem_range.mp hn
        rw [if_pos hlt]
      _ = ∑' n : ℕ,
          if (n : ℕ∞) < (finiteClock : ℕ∞) then 1 else 0 :=
        (tsum_eq_sum (s := Finset.range finiteClock) houtside).symm

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
/-- Pointwise strict-pre-stop tail sum. -/
theorem firstStoppedIndex_toENNReal_eq_tsum (system : RateSystem State)
    (path : ℕ → State) :
    (firstStoppedIndex system path : ℝ≥0∞) =
      ∑' n : ℕ, firstStoppedIndicator system n path := by
  simpa [firstStoppedIndicator] using
    enat_toENNReal_eq_tsum_lt (firstStoppedIndex system path)

/-- Exact layer-cake representation of the first stopped index. -/
theorem firstStoppedIndex_lintegral_eq_tailSum (system : RateSystem State)
    (initial : State) :
    (∫⁻ path, (firstStoppedIndex system path : ℝ≥0∞)
        ∂(skeletonMeasure system initial)) =
      ∑' n : ℕ, skeletonMeasure system initial
        {path | (n : ℕ∞) < firstStoppedIndex system path} := by
  classical
  calc
    (∫⁻ path, (firstStoppedIndex system path : ℝ≥0∞)
        ∂(skeletonMeasure system initial)) =
        ∫⁻ path, ∑' n : ℕ, firstStoppedIndicator system n path
          ∂(skeletonMeasure system initial) := by
      apply lintegral_congr
      intro path
      exact firstStoppedIndex_toENNReal_eq_tsum system path
    _ = ∑' n : ℕ,
        ∫⁻ path, firstStoppedIndicator system n path
          ∂(skeletonMeasure system initial) :=
      lintegral_tsum fun n ↦
        (measurable_firstStoppedIndicator system n).aemeasurable
    _ = ∑' n : ℕ, skeletonMeasure system initial
        {path | (n : ℕ∞) < firstStoppedIndex system path} := by
      apply tsum_congr
      intro n
      have hset : MeasurableSet
          {path : ℕ → State | (n : ℕ∞) < firstStoppedIndex system path} :=
        (MeasurableSet.of_discrete : MeasurableSet
          {clock : ℕ∞ | (n : ℕ∞) < clock}).preimage
            (measurable_firstStoppedIndex system)
      have hindicator : firstStoppedIndicator system n =
          {path : ℕ → State |
            (n : ℕ∞) < firstStoppedIndex system path}.indicator 1 := by
        funext path
        by_cases hlt : (n : ℕ∞) < firstStoppedIndex system path <;>
          simp [firstStoppedIndicator, hlt]
      rw [hindicator, lintegral_indicator_one hset]

/-- Expected full-state active occupation under independent iteration of the
actual direct jump row.  The value may be infinite. -/
noncomputable def expectedActiveOccupation (system : RateSystem State)
    (initial : State) : ℝ≥0∞ :=
  ∑' n : ℕ, predicateMass (fun state ↦ ¬ system.stopped state)
    (iteratePMF system.jumpRow initial n)

/-- Exact first-stop occupation identity.  It is an equality in `ENNReal`, so
neither side is presumed finite. -/
theorem firstStoppedIndex_lintegral_eq_expectedActiveOccupation
    (system : RateSystem State) (initial : State) :
    (∫⁻ path, (firstStoppedIndex system path : ℝ≥0∞)
        ∂(skeletonMeasure system initial)) =
      expectedActiveOccupation system initial := by
  rw [firstStoppedIndex_lintegral_eq_tailSum]
  unfold expectedActiveOccupation
  apply tsum_congr
  intro n
  calc
    skeletonMeasure system initial
        {path | (n : ℕ∞) < firstStoppedIndex system path} =
        skeletonMeasure system initial
          {path | ¬ system.stopped (path n)} := by
      apply measure_congr
      filter_upwards [lt_firstStoppedIndex_iff_active_ae system initial] with
        path hpath
      exact propext (hpath n)
    _ = predicateMass (fun state ↦ ¬ system.stopped state)
        (iteratePMF system.jumpRow initial n) :=
      skeleton_nonstopped_coordinate_exact system initial n

/-! ## Conditional comparisons with active occupation -/

/-- A statewise lower bound on marked row mass yields a marked-flow lower
bound.  The stopped-row zero premise is explicit so the same hypotheses can be
used symmetrically for both sides of the comparison. -/
theorem markedFlow_lower (system : RateSystem State) (mark : TransitionMark State)
    (distribution : PMF State) (lower : ℝ≥0∞)
    (hstopped : ∀ source, system.stopped source →
      markedRowMass mark system.jumpRow source = 0)
    (hlower : ∀ source, ¬ system.stopped source →
      lower ≤ markedRowMass mark system.jumpRow source) :
    lower * predicateMass (fun source ↦ ¬ system.stopped source) distribution ≤
      markedFlow mark system.jumpRow distribution := by
  rw [markedFlow_eq_sum]
  unfold predicateMass
  simp only [PMF.toMeasure_apply_fintype]
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro source _
  by_cases hsource : system.stopped source
  · simp [hsource, hstopped source hsource]
  · have hmem : source ∈ {state | ¬ system.stopped state} := hsource
    rw [Set.indicator_of_mem hmem]
    simpa [mul_comm] using
      (mul_le_mul_right (hlower source hsource) (distribution source))

/-- A statewise active upper bound plus zero stopped-row mass yields a
marked-flow upper bound. -/
theorem markedFlow_upper (system : RateSystem State) (mark : TransitionMark State)
    (distribution : PMF State) (upper : ℝ≥0∞)
    (hstopped : ∀ source, system.stopped source →
      markedRowMass mark system.jumpRow source = 0)
    (hupper : ∀ source, ¬ system.stopped source →
      markedRowMass mark system.jumpRow source ≤ upper) :
    markedFlow mark system.jumpRow distribution ≤
      upper * predicateMass (fun source ↦ ¬ system.stopped source) distribution := by
  rw [markedFlow_eq_sum]
  unfold predicateMass
  simp only [PMF.toMeasure_apply_fintype]
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro source _
  by_cases hsource : system.stopped source
  · simp [hsource, hstopped source hsource]
  · have hmem : source ∈ {state | ¬ system.stopped state} := hsource
    rw [Set.indicator_of_mem hmem]
    simpa [mul_comm] using
      (mul_le_mul_right (hupper source hsource) (distribution source))

/-- Conditional lower and upper bounds on total expected marked occupation.
No premise here asserts that any of the three `ENNReal` quantities is finite. -/
theorem expectedMarkedOccupation_bounds (system : RateSystem State)
    (initial : State) (mark : TransitionMark State) (lower upper : ℝ≥0∞)
    (hstopped : ∀ source, system.stopped source →
      markedRowMass mark system.jumpRow source = 0)
    (hlower : ∀ source, ¬ system.stopped source →
      lower ≤ markedRowMass mark system.jumpRow source)
    (hupper : ∀ source, ¬ system.stopped source →
      markedRowMass mark system.jumpRow source ≤ upper) :
    lower * expectedActiveOccupation system initial ≤
        expectedMarkedOccupation mark system.jumpRow initial ∧
      expectedMarkedOccupation mark system.jumpRow initial ≤
        upper * expectedActiveOccupation system initial := by
  unfold expectedActiveOccupation expectedMarkedOccupation
  constructor
  · rw [← ENNReal.tsum_mul_left]
    exact ENNReal.tsum_le_tsum fun n ↦
      markedFlow_lower system mark
        (iteratePMF system.jumpRow initial n) lower hstopped hlower
  · rw [← ENNReal.tsum_mul_left]
    exact ENNReal.tsum_le_tsum fun n ↦
      markedFlow_upper system mark
        (iteratePMF system.jumpRow initial n) upper hstopped hupper

/-- Observable form of the conditional comparison: total marked occupation is
sandwiched by multiples of the true first stopped-index occupation.  This is
only a comparison; it does not manufacture finite expectations or positive
constants. -/
theorem markedOccupation_lintegral_bounds_firstStopped
    (system : RateSystem State) (initial : State) (mark : TransitionMark State)
    (lower upper : ℝ≥0∞)
    (hstopped : ∀ source, system.stopped source →
      markedRowMass mark system.jumpRow source = 0)
    (hlower : ∀ source, ¬ system.stopped source →
      lower ≤ markedRowMass mark system.jumpRow source)
    (hupper : ∀ source, ¬ system.stopped source →
      markedRowMass mark system.jumpRow source ≤ upper) :
    lower *
        (∫⁻ path, (firstStoppedIndex system path : ℝ≥0∞)
          ∂(skeletonMeasure system initial)) ≤
        ∫⁻ path, markedOccupation mark path
          ∂(skeletonMeasure system initial) ∧
      (∫⁻ path, markedOccupation mark path
          ∂(skeletonMeasure system initial)) ≤
        upper *
          (∫⁻ path, (firstStoppedIndex system path : ℝ≥0∞)
            ∂(skeletonMeasure system initial)) := by
  rw [markedOccupation_lintegral,
    firstStoppedIndex_lintegral_eq_expectedActiveOccupation]
  exact expectedMarkedOccupation_bounds system initial mark lower upper
    hstopped hlower hupper

/-- Scientific scope of this generic module. -/
def finiteMarkedJumpCensorScope : String :=
  "finite full-state raw-edge laws and fail-closed marked-rank indices; exact direct-skeleton edge and mark marginals; finite and infinite nonnegative occupation/Tonelli identities; almost-sure stopped-row freezing; exact first-stopped-index active occupation; conditional marked-mass comparisons only; literal tsum and infinity permitted; no projected or censored kernel, homogeneous marked chain, iid/geometric/renewal gaps, strong Markov property, continuous time, asymptotic or Theta claim, infinite volume, NodeMeta, runtime, device, or controller claim"

end

end FiniteMarkedJumpCensor

end Foundation.Rung0

/- IL-01 bounded authoring: unchanged-law prescribed-curriculum liveness.
   Only completed kernel proofs below are assertions; the frozen contract
   remains the separate, authoritative completion test. -/
import Foundation.Rung0_Substrate.SquareChainInfiniteVolume
import Mathlib.Algebra.BigOperators.Intervals

namespace Foundation.Rung0.SquareChainLearningLiveness

open MeasureTheory ProbabilityTheory Set Filter
open SquareChainLocalLearning SquareChainInfiniteVolume
open CountableMarkedLocalClocks FiniteRangeLineGraphicalProcess
open SizeParametricStarChainCLRWitness
open scoped BigOperators ENNReal NNReal Topology

noncomputable section

abbrev μ := clockMeasure columnClockRate clockSlabWidth
abbrev Δ : ℝ := clockSlabWidth
abbrev P := infinitePhysicalProcess

def Reached (n : ℕ) (state : PhysicalState) : Prop :=
  match n with
  | 0 => True
  | k + 1 => physicalField state (3*k+1) = taskBaseNat (k+1)

def forcingAddress (k r : ℕ) : ℕ × Fin 4 :=
  if r % 21 = 20 then (k+1, 1)
  else if (r % 21) % 5 = 4 then (k, 3)
  else (k, 1)

def forcingWord (k : ℕ) : List (ℕ × Fin 4) :=
  List.ofFn (fun r : Fin 84 => forcingAddress k r.val)

def wordState (k steps : ℕ) (state : PhysicalState) : PhysicalState :=
  (forcingWord k).take steps |>.foldl
    (fun s address => actualPhysicalUpdate address.1
      (labelSide address.2) (labelForward address.2) s) state

def trialStart (j : ℕ) : ℝ := ((84*j : ℕ) : ℝ)*Δ
def trialEnd (j : ℕ) : ℝ := ((84*(j+1) : ℕ) : ℝ)*Δ
def trialCells (k j : ℕ) : Finset Cell :=
  (Finset.range (k+4)).product (Finset.Ico (84*j) (84*(j+1)))

def trialRegion (k j : ℕ) (cell : Cell) : Set CellSample :=
  let address := forcingAddress k (cell.2 - 84*j)
  if cell.1 = address.1 then
    firstMarkCell (Ioc 0 Δ) address.2 witnessAcceptance
  else zeroMarkCell

def forcingEvent (k j : ℕ) : Set Sample :=
  Set.pi (trialCells k j : Set Cell) (trialRegion k j)

def trialEvents (k j : ℕ) : List EventIndex :=
  List.ofFn (fun r : Fin 84 => (( (forcingAddress k r.val).1, 84*j+r.val), 0))

def quietEvent (K : ℕ) : Set Sample :=
  Set.pi (((Finset.range 4).product (Finset.range K) : Finset Cell) : Set Cell)
    (fun _ => zeroMarkCell)

theorem trial_address_bound (k r : ℕ) : (forcingAddress k r).1 ≤ k+1 := by
  unfold forcingAddress
  split_ifs <;> simp <;> omega

theorem trial_cell_mem (k j c b : ℕ) :
    (c,b) ∈ trialCells k j ↔ c < k+4 ∧ 84*j ≤ b ∧ b < 84*(j+1) := by
  simp [trialCells]

theorem trial_designated_data (k j r : ℕ) (hr : r < 84) (ω : Sample)
    (hω : ω ∈ forcingEvent k j) :
    count ω ((forcingAddress k r).1,84*j+r) = 1 ∧
    (mark ω ((forcingAddress k r).1,84*j+r) 0).1 ∈ Ioc (0 : ℝ) Δ ∧
    (mark ω ((forcingAddress k r).1,84*j+r) 0).2.1 = (forcingAddress k r).2 ∧
    (mark ω ((forcingAddress k r).1,84*j+r) 0).2.2 ≤ witnessAcceptance := by
  have hb := trial_address_bound k r
  have hm : ((forcingAddress k r).1,84*j+r) ∈ trialCells k j :=
    (trial_cell_mem _ _ _ _).mpr ⟨by omega, by omega, by omega⟩
  have hd := hω _ hm
  simpa [trialRegion, firstMarkCell, count, mark] using hd

theorem trial_other_zero (k j c b : ℕ) (ω : Sample)
    (hω : ω ∈ forcingEvent k j) (hm : (c,b) ∈ trialCells k j)
    (hne : c ≠ (forcingAddress k (b-84*j)).1) : count ω (c,b) = 0 := by
  have hd := hω _ hm
  simpa [trialRegion, hne, zeroMarkCell, count] using hd

theorem trial_time_bounds (j r : ℕ) (hr : r < 84) (c : ℕ) (ω : Sample)
    (hc : GoodClocks clockSlabWidth ω) :
    trialStart j < ringTime clockSlabWidth ω ((c,84*j+r),0) ∧
    ringTime clockSlabWidth ω ((c,84*j+r),0) ≤ trialEnd j := by
  have hd : (0 : ℝ) < Δ := by exact_mod_cast clockSlabWidth_positive
  have ht := hc.1 (c,84*j+r) 0
  have hr' : (r : ℝ) + 1 ≤ 84 := by exact_mod_cast (show r+1 ≤ 84 by omega)
  have hr0 : (0 : ℝ) ≤ r := Nat.cast_nonneg r
  dsimp [trialStart, trialEnd, ringTime, eventTime]
  push_cast
  constructor <;> nlinarith [ht.1, ht.2]

theorem trial_events_ordered (k j : ℕ) (ω : Sample)
    (hc : GoodClocks clockSlabWidth ω) :
    (trialEvents k j).Pairwise (fun i i' =>
      ringTime clockSlabWidth ω i < ringTime clockSlabWidth ω i') := by
  rw [trialEvents, List.pairwise_ofFn]
  intro r s hrs
  have hr := hc.1 ((forcingAddress k r.val).1,84*j+r.val) 0
  have hs := hc.1 ((forcingAddress k s.val).1,84*j+s.val) 0
  have hstep : (r.val : ℝ)+1 ≤ s.val := by
    exact_mod_cast (show r.val+1 ≤ s.val from hrs)
  have hd : (0 : ℝ) < Δ := by exact_mod_cast clockSlabWidth_positive
  dsimp [ringTime, eventTime]
  push_cast
  nlinarith [hr.2, hs.1]

theorem trial_events_active (k j : ℕ) (ω : Sample)
    (hc : GoodClocks clockSlabWidth ω) (hω : ω ∈ forcingEvent k j) :
    ∀ i ∈ trialEvents k j, RingActive ω i ∧ i.1.1 < k+2 ∧
      trialStart j < ringTime clockSlabWidth ω i ∧
      ringTime clockSlabWidth ω i ≤ trialEnd j := by
  intro i hi
  obtain ⟨r, rfl⟩ := List.mem_ofFn.mp hi
  have hd := trial_designated_data k j r.val r.isLt ω hω
  have hb := trial_address_bound k r.val
  exact ⟨by
    change 0 < count ω ((forcingAddress k r.val).1,84*j+r.val)
    rw [hd.1]
    decide, by dsimp; omega,
    trial_time_bounds j r.val r.isLt _ ω hc⟩

lemma measurableSet_zeroMarkCell : MeasurableSet zeroMarkCell :=
  (measurableSet_singleton 0).prod MeasurableSet.univ

lemma measurableSet_trialRegion (k j : ℕ) (cell : Cell) :
    MeasurableSet (trialRegion k j cell) := by
  dsimp only [trialRegion]
  split_ifs
  · exact measurableSet_firstMarkCell _ measurableSet_Ioc _ _
  · exact measurableSet_zeroMarkCell

lemma measurableSet_forcingEvent (k j : ℕ) : MeasurableSet (forcingEvent k j) := by
  exact MeasurableSet.pi (Finset.countable_toSet _) (fun cell _ =>
    measurableSet_trialRegion k j cell)

lemma zeroMarkCell_positive :
    0 < cellMeasure columnClockRate clockSlabWidth zeroMarkCell := by
  simp only [zeroMarkCell, cellMeasure, Measure.prod_prod, measure_univ, mul_one]
  rw [poissonMeasure_singleton]
  positivity

lemma firstMarkCell_full_positive (label : Fin 4) :
    0 < cellMeasure columnClockRate clockSlabWidth
      (firstMarkCell (Ioc 0 Δ) label witnessAcceptance) := by
  have hp : 0 < poissonMeasure (columnClockRate*clockSlabWidth) {1} := by
    rw [poissonMeasure_singleton]
    have hκ := columnClockRate_positive
    have hδ := clockSlabWidth_positive
    positivity
  have hα : 0 < ENNReal.ofReal witnessAcceptance :=
    ENNReal.ofReal_pos.mpr witnessAcceptance_bounds.1
  rw [firstMarkCell_mass columnClockRate clockSlabWidth _ measurableSet_Ioc
    label witnessAcceptance witnessAcceptance_bounds.1.le witnessAcceptance_bounds.2,
    TimedFiniteWordLaw.intervalTimeLaw_apply_Ioc _ clockSlabWidth_positive, one_mul]
  exact ENNReal.mul_pos_iff.mpr ⟨hp, ENNReal.mul_pos_iff.mpr
    ⟨ENNReal.inv_pos.mpr (by norm_num), hα⟩⟩

lemma trialRegion_positive (k j : ℕ) (cell : Cell) :
    0 < cellMeasure columnClockRate clockSlabWidth (trialRegion k j cell) := by
  dsimp only [trialRegion]
  split_ifs
  · exact firstMarkCell_full_positive _
  · exact zeroMarkCell_positive

lemma forcingEvent_mass_product (k j : ℕ) :
    μ (forcingEvent k j) = ∏ cell ∈ trialCells k j,
      cellMeasure columnClockRate clockSlabWidth (trialRegion k j cell) := by
  exact Measure.infinitePi_pi _ (fun cell _ => measurableSet_trialRegion k j cell)

lemma forcingEvent_positive (k j : ℕ) : 0 < μ (forcingEvent k j) := by
  rw [forcingEvent_mass_product]
  exact pos_iff_ne_zero.mpr (Finset.prod_ne_zero_iff.mpr
    (fun cell _ => (trialRegion_positive k j cell).ne'))

lemma trialCells_disjoint (k i j : ℕ) (hij : i ≠ j) :
    Disjoint (trialCells k i) (trialCells k j) := by
  apply Finset.disjoint_left.mpr
  intro cell hi hj
  have hi' := Finset.mem_Ico.mp (Finset.mem_product.mp hi).2
  have hj' := Finset.mem_Ico.mp (Finset.mem_product.mp hj).2
  omega

lemma quietEvent_measurable_positive (K : ℕ) :
    MeasurableSet (quietEvent K) ∧ 0 < μ (quietEvent K) := by
  constructor
  · exact MeasurableSet.pi (Finset.countable_toSet _)
      (fun _ _ => measurableSet_zeroMarkCell)
  · change 0 < Measure.infinitePi (fun _ : Cell =>
      cellMeasure columnClockRate clockSlabWidth)
      (Set.pi (((Finset.range 4).product (Finset.range K) : Finset Cell) : Set Cell)
        (fun _ => zeroMarkCell))
    rw [Measure.infinitePi_pi _ (fun _ _ => measurableSet_zeroMarkCell)]
    exact pos_iff_ne_zero.mpr (Finset.prod_ne_zero_iff.mpr
      (fun _ _ => zeroMarkCell_positive.ne'))

theorem reached_good_iff (m n : ℕ) (s : PhysicalState) (hs : GoodAt m s) :
    Reached n s ↔ n ≤ m := by
  cases n with
  | zero => simp [Reached]
  | succ k =>
    change physicalField s (3*k+1) = taskBaseNat (k+1) ↔ k+1 ≤ m
    rw [hs.1]
    have hr := comparisonField_rail m k false
    simp only [Bool.false_eq_true, ↓reduceIte] at hr
    rw [hr]
    by_cases hk : k < m
    · simp [hk, show k+1 ≤ m by omega]
    · simp [hk, taskBaseNat_ne_succ k, show ¬ k+1 ≤ m by omega]

theorem goodAt_unique (m n : ℕ) (s : PhysicalState)
    (hm : GoodAt m s) (hn : GoodAt n s) : m = n := by
  exact goodAt_front_eq_of_prefix hm hn le_rfl (fun _ _ => rfl)

theorem reached_prefix_iff (m n : ℕ) (s : PhysicalState) (hs : GoodAt m s) :
    Reached n s ↔ ∀ i < n, physicalField s (3*i+1) = taskBaseNat (i+1) := by
  constructor
  · intro hn i hi
    exact (reached_good_iff m (i+1) s hs).mpr (by
      have := (reached_good_iff m n s hs).mp hn
      omega)
  · intro h
    cases n with
    | zero => trivial
    | succ n => exact h n (by omega)

theorem measurableSet_reached (n : ℕ) :
    MeasurableSet {s : PhysicalState | Reached n s} := by
  cases n with
  | zero => simp [Reached]
  | succ n =>
    exact measurableSet_eq_fun (measurable_physicalField_coordinate (3*n+1)) measurable_const

theorem measurable_reached_path (s0 : PhysicalState) (t : ℝ) :
    Measurable (fun ω : Sample => P ω s0 t) := by
  exact infinitePhysicalProcess_measurable.comp
    ((measurable_id.prodMk measurable_const).prodMk measurable_const)

theorem measurableSet_reached_slab (s0 : PhysicalState) (n k : ℕ) :
    MeasurableSet {ω : Sample | Reached n (P ω s0 ((k : ℝ)*Δ))} :=
  (measurableSet_reached n).preimage (measurable_reached_path s0 _)

theorem measurableSet_arrival (s0 : PhysicalState) (n : ℕ) :
    MeasurableSet {ω : Sample | ∃ k : ℕ, Reached n (P ω s0 ((k : ℝ)*Δ))} := by
  simp only [Set.setOf_exists]
  exact MeasurableSet.iUnion (measurableSet_reached_slab s0 n)

theorem measurableSet_all_arrivals (s0 : PhysicalState) :
    MeasurableSet {ω : Sample | ∀ n : ℕ, ∃ k : ℕ, Reached n (P ω s0 ((k : ℝ)*Δ))} := by
  simp only [Set.setOf_forall]
  exact MeasurableSet.iInter (measurableSet_arrival s0)

theorem reached_iff_front :
    (∀ (m n : ℕ) (s : PhysicalState), GoodAt m s → (Reached n s ↔ n ≤ m)) ∧
    (∀ (m n : ℕ) (s : PhysicalState), GoodAt m s → GoodAt n s → m = n) ∧
    (∀ (m n : ℕ) (s : PhysicalState), GoodAt m s → (Reached n s ↔
      ∀ i < n, physicalField s (3*i+1) = taskBaseNat (i+1))) ∧
    (∀ n : ℕ, MeasurableSet {s : PhysicalState | Reached n s}) ∧
    (∀ (s0 : PhysicalState) (n k : ℕ),
      MeasurableSet {ω : Sample | Reached n (P ω s0 ((k : ℝ)*Δ))}) ∧
    (∀ (s0 : PhysicalState) (n : ℕ),
      MeasurableSet {ω : Sample | ∃ k : ℕ, Reached n (P ω s0 ((k : ℝ)*Δ))}) ∧
    (∀ s0 : PhysicalState,
      MeasurableSet {ω : Sample | ∀ n : ℕ, ∃ k : ℕ, Reached n (P ω s0 ((k : ℝ)*Δ))}) :=
  ⟨reached_good_iff, goodAt_unique, reached_prefix_iff, measurableSet_reached,
    measurableSet_reached_slab, measurableSet_arrival, measurableSet_all_arrivals⟩

theorem actual_fold_goodAt (events : List (ℕ × Fin 4)) (state : PhysicalState)
    (front : ℕ) (hgood : GoodAt front state) :
    ∃ next, GoodAt next (events.foldl (fun s e => actualPhysicalUpdate e.1
      (labelSide e.2) (labelForward e.2) s) state) ∧ front ≤ next := by
  induction events generalizing state front with
  | nil => exact ⟨front, hgood, le_rfl⟩
  | cons event tail ih =>
    obtain ⟨next, hnext, hle, _, _⟩ := actualPhysicalUpdate_goodAt event.1 front
      (labelSide event.2) (labelForward event.2) state hgood
    obtain ⟨last, hlast, hlastle⟩ := ih _ _ hnext
    exact ⟨last, by simpa only [List.foldl_cons] using hlast, hle.trans hlastle⟩

theorem indexReplay_goodAt (sample : Sample) (indices : List EventIndex)
    (state : PhysicalState) (front : ℕ) (hgood : GoodAt front state) :
    ∃ next, GoodAt next (indexReplay squareLocalRule sample state indices) ∧ front ≤ next := by
  induction indices generalizing state front with
  | nil => exact ⟨front, hgood, le_rfl⟩
  | cons index tail ih =>
    obtain ⟨next, hnext, hle, _, _⟩ := markedPhysicalUpdate_goodAt index.1.1 front
      (mark sample index.1 index.2).2 state hgood
    obtain ⟨last, hlast, hlastle⟩ := ih _ _ hnext
    exact ⟨last, hlast, hle.trans hlastle⟩

theorem finiteEvaluation_reached_mono (duration : ℝ≥0) (sample : Sample)
    (initial : PhysicalState) (hgood : GoodAt 0 initial) (columns slabs : ℕ)
    (s t : ℝ) (hst : s ≤ t) (n : ℕ)
    (hreached : Reached n (finiteEvaluation squareLocalRule duration sample initial columns slabs s)) :
    Reached n (finiteEvaluation squareLocalRule duration sample initial columns slabs t) := by
  let indices := chronologicalIndices duration sample columns slabs
  let tail := indices.filter (fun i => s < eventTime duration sample i.1 i.2 ∧
    eventTime duration sample i.1 i.2 ≤ t)
  have horder : indices.Pairwise (fun i j => eventTime duration sample i.1 i.2 ≤
      eventTime duration sample j.1 j.2) := by
    exact List.pairwise_insertionSort _ _
  have hsplit := filter_ordered_split (fun i : EventIndex => eventTime duration sample i.1 i.2)
    s (fun i => eventTime duration sample i.1 i.2 ≤ t) (fun _ hi => hi.trans hst) indices horder
  have hrepr : finiteEvaluation squareLocalRule duration sample initial columns slabs t =
      indexReplay squareLocalRule sample
        (finiteEvaluation squareLocalRule duration sample initial columns slabs s) tail := by
    unfold finiteEvaluation
    rw [hsplit, indexReplay_append]
  obtain ⟨m, hm, _⟩ := indexReplay_goodAt sample
    (indices.filter (fun i => eventTime duration sample i.1 i.2 ≤ s)) initial 0 hgood
  obtain ⟨next, hnext, hle⟩ := indexReplay_goodAt sample tail
    (finiteEvaluation squareLocalRule duration sample initial columns slabs s) m hm
  have hn := (reached_good_iff m n _ hm).mp hreached
  rw [hrepr]
  exact (reached_good_iff next n _ hnext).mpr (hn.trans hle)

theorem reached_path_monotone (s0 : PhysicalState) (hs0 : GoodAt 0 s0)
    (ω : Sample) (hc : GoodClocks clockSlabWidth ω)
    (s t : ℝ) (_hs : 0 ≤ s) (hst : s ≤ t) (n : ℕ)
    (hn : Reached n (P ω s0 s)) : Reached n (P ω s0 t) := by
  obtain ⟨boundary, slabs, hb, hT, hbarrier, _⟩ := graphicalProcess_front_bounded
    clockSlabWidth clockSlabWidth_positive ω hc s0 0 hs0 t
  have hanchor (u : ℝ) (hu : u ≤ t) :
      physicalField (P ω s0 u) = physicalField
        (finiteEvaluation squareLocalRule clockSlabWidth ω s0 boundary slabs u) :=
    graphicalProcess_field_eq_anchor clockSlabWidth clockSlabWidth_positive ω hc
      s0 0 boundary slabs hs0 hb hbarrier u (hu.trans hT)
  cases n with
  | zero => trivial
  | succ n =>
    change physicalField (P ω s0 t) (3*n+1) = taskBaseNat (n+1)
    rw [hanchor t le_rfl]
    apply finiteEvaluation_reached_mono clockSlabWidth ω s0 hs0 boundary slabs s t hst (n+1)
    change physicalField (finiteEvaluation squareLocalRule clockSlabWidth ω s0 boundary slabs s)
      (3*n+1) = taskBaseNat (n+1)
    rw [← hanchor s hst]
    exact hn

theorem reached_path_monotone_ae (s0 : PhysicalState) (hs0 : GoodAt 0 s0) :
    ∀ᵐ ω ∂μ, ∀ s t : ℝ, 0 ≤ s → s ≤ t → ∀ n : ℕ,
      Reached n (P ω s0 s) → Reached n (P ω s0 t) := by
  filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive] with ω hc
  exact reached_path_monotone s0 hs0 ω hc

theorem actual_field_eq (center : ℕ) (side forward : Bool) (state : PhysicalState) :
    physicalField (actualPhysicalUpdate center side forward state) =
      (match localSelected center (physicalPhase state)
          (changedPhase center side forward (physicalPhase state)) (physicalField state) with
       | none => physicalField state
       | some k => observedMaskEuler k (changedPhase center side forward (physicalPhase state))
           (physicalField state)) := by
  exact congrArg Prod.snd (actualPhysicalUpdate_intertwines center side forward state)

theorem actual_reached_iff_selected (m center : ℕ) (side forward : Bool)
    (state : PhysicalState) (hgood : GoodAt m state) :
    Reached (m+1) (actualPhysicalUpdate center side forward state) ↔
      localSelected center (physicalPhase state)
        (changedPhase center side forward (physicalPhase state)) (physicalField state) = some m := by
  let after := changedPhase center side forward (physicalPhase state)
  have hf := actual_field_eq center side forward state
  change physicalField (actualPhysicalUpdate center side forward state) =
    (match localSelected center (physicalPhase state) after (physicalField state) with
      | none => physicalField state
      | some k => observedMaskEuler k after (physicalField state)) at hf
  cases hsel : localSelected center (physicalPhase state) after (physicalField state) with
  | none =>
    have he : physicalField (actualPhysicalUpdate center side forward state) = physicalField state := by
      simpa only [hsel] using hf
    have hnot : ¬ Reached (m+1) state := by
      rw [reached_good_iff m (m+1) state hgood]
      omega
    constructor
    · intro h
      exfalso
      apply hnot
      simpa only [Reached, he] using h
    · intro h
      cases h
  | some k =>
    have hsc : localSelected center (physicalPhase state) after (comparisonField m) = some k := by
      simpa only [hgood.1] using hsel
    obtain ⟨hk, _, ha⟩ := (localSelected_comparison_some center m k (physicalPhase state) after).mp hsc
    subst k
    have he : physicalField (actualPhysicalUpdate center side forward state) = comparisonField (m+1) := by
      simpa only [hgood.1, hsc, observedMaskEuler_comparison m after ha] using hf
    constructor
    · intro _
      rfl
    · intro _
      change physicalField (actualPhysicalUpdate center side forward state) (3*m+1) = taskBaseNat (m+1)
      rw [he]
      simpa using comparisonField_rail (m+1) m false

theorem marked_progress_exact (m center : ℕ) (z : Fin 4 × ℝ)
    (state : PhysicalState) (hgood : GoodAt m state) :
    let after := changedPhase center (labelSide z.1) (labelForward z.1) (physicalPhase state)
    (Reached (m+1) (markedPhysicalUpdate center z state) ↔
      z.2 ≤ localAddressRate center (labelSide z.1) (labelForward z.1) state / rateUpper ∧
      localSelected center (physicalPhase state) after (physicalField state) = some m) ∧
    (Reached (m+1) (markedPhysicalUpdate center z state) →
      physicalField (markedPhysicalUpdate center z state) =
        observedMaskEuler m after (physicalField state)) := by
  dsimp only
  by_cases ha : z.2 ≤ localAddressRate center (labelSide z.1) (labelForward z.1) state / rateUpper
  · simp only [markedPhysicalUpdate, ha, if_true, true_and]
    have hi := actual_reached_iff_selected m center (labelSide z.1) (labelForward z.1) state hgood
    refine ⟨hi, ?_⟩
    intro h
    rw [actual_field_eq, hi.mp h]
  · have hn : ¬ Reached (m+1) state := by
      rw [reached_good_iff m (m+1) state hgood]
      omega
    simp [markedPhysicalUpdate, ha, hn]

theorem actual_progress_monotone :
    (∀ s0 : PhysicalState, GoodAt 0 s0 →
      ∀ᵐ ω ∂μ, ∀ s t : ℝ, 0 ≤ s → s ≤ t → ∀ n : ℕ,
        Reached n (P ω s0 s) → Reached n (P ω s0 t)) ∧
    (∀ (m center : ℕ) (z : Fin 4 × ℝ) (state : PhysicalState), GoodAt m state →
      let after := changedPhase center (labelSide z.1) (labelForward z.1) (physicalPhase state)
      (Reached (m+1) (markedPhysicalUpdate center z state) ↔
        z.2 ≤ localAddressRate center (labelSide z.1) (labelForward z.1) state / rateUpper ∧
        localSelected center (physicalPhase state) after (physicalField state) = some m) ∧
      (Reached (m+1) (markedPhysicalUpdate center z state) →
        physicalField (markedPhysicalUpdate center z state) =
          observedMaskEuler m after (physicalField state))) :=
  ⟨reached_path_monotone_ae, marked_progress_exact⟩

def trialCellAddress (k : ℕ) (index : ℕ × (Fin (k+4) × Fin 84)) : Cell :=
  (index.2.1.val, 84*index.1 + index.2.2.val)

lemma trialCellAddress_injective (k : ℕ) : Function.Injective (trialCellAddress k) := by
  rintro ⟨i,c,r⟩ ⟨j,d,s⟩ h
  have hc := congrArg Prod.fst h
  have ht := congrArg Prod.snd h
  dsimp [trialCellAddress] at hc ht
  have hr := r.isLt
  have hs := s.isLt
  have hij : i = j := by omega
  have hrs : r.val = s.val := by omega
  exact Prod.ext hij (Prod.ext (Fin.ext hc) (Fin.ext hrs))

lemma forcingEvent_iff_cells (k j : ℕ) (sample : Sample) :
    sample ∈ forcingEvent k j ↔
      ∀ coord : Fin (k+4) × Fin 84,
        sample (trialCellAddress k (j,coord)) ∈
          trialRegion k 0 (coord.1.val,coord.2.val) := by
  constructor
  · intro h coord
    have hc : trialCellAddress k (j,coord) ∈ trialCells k j := by
      change (coord.1.val,84*j+coord.2.val) ∈ trialCells k j
      apply (trial_cell_mem k j _ _).mpr
      have hr := coord.2.isLt
      exact ⟨coord.1.isLt, by omega, by omega⟩
    have hh := h _ hc
    simpa [trialCellAddress, trialRegion] using hh
  · intro h cell hc
    have hc' : cell ∈ trialCells k j := hc
    have hh : cell.1 < k+4 ∧ 84*j ≤ cell.2 ∧ cell.2 < 84*(j+1) := by
      exact (trial_cell_mem k j cell.1 cell.2).mp hc'
    let coord : Fin (k+4) × Fin 84 :=
      (⟨cell.1,hh.1⟩,⟨cell.2-84*j,by omega⟩)
    have ht : 84*j+(cell.2-84*j)=cell.2 := by omega
    simpa [coord, trialCellAddress, trialRegion, ht] using h coord

lemma forcingEvent_inter_mass (k : ℕ) (trials : Finset ℕ) :
    μ (⋂ j ∈ trials, forcingEvent k j) =
      ∏ _j ∈ trials, ∏ coord : Fin (k+4) × Fin 84,
        cellMeasure columnClockRate clockSlabWidth
          (trialRegion k 0 (coord.1.val,coord.2.val)) := by
  classical
  have hi := (clock_cells_independent columnClockRate clockSlabWidth).precomp
    (trialCellAddress_injective k)
  have h := hi.measure_inter_preimage_eq_mul (trials ×ˢ Finset.univ)
    (sets := fun index => trialRegion k 0 (index.2.1.val,index.2.2.val))
    (fun index _ => measurableSet_trialRegion k 0 _)
  have hset : (⋂ index ∈ trials ×ˢ (Finset.univ : Finset (Fin (k+4) × Fin 84)),
      (fun sample : Sample => sample (trialCellAddress k index)) ⁻¹'
        trialRegion k 0 (index.2.1.val,index.2.2.val)) =
      ⋂ j ∈ trials, forcingEvent k j := by
    ext sample
    simp only [Set.mem_iInter, Finset.mem_product, Finset.mem_univ, and_true,
      Set.mem_preimage]
    constructor
    · intro hall j hj
      apply (forcingEvent_iff_cells k j sample).mpr
      intro coord
      exact hall (j,coord) hj
    · intro hall index hi
      exact (forcingEvent_iff_cells k index.1 sample).mp (hall index.1 hi) index.2
  have hcell (index : ℕ × (Fin (k+4) × Fin 84)) :
      μ ((fun sample : Sample => sample (trialCellAddress k index)) ⁻¹'
        trialRegion k 0 (index.2.1.val,index.2.2.val)) =
      cellMeasure columnClockRate clockSlabWidth
        (trialRegion k 0 (index.2.1.val,index.2.2.val)) := by
    rw [← Measure.map_apply (μ := μ) (measurable_pi_apply (trialCellAddress k index))
      (measurableSet_trialRegion k 0 _), clockMeasure_map_cell]
  rw [hset] at h
  simpa only [hcell, Finset.prod_product] using h

lemma forcingEvent_mass_block (k j : ℕ) :
    μ (forcingEvent k j) = ∏ coord : Fin (k+4) × Fin 84,
      cellMeasure columnClockRate clockSlabWidth
        (trialRegion k 0 (coord.1.val,coord.2.val)) := by
  simpa using forcingEvent_inter_mass k {j}

lemma forcingEvent_mass_eq (k j : ℕ) :
    μ (forcingEvent k j) = μ (forcingEvent k 0) := by
  rw [forcingEvent_mass_block, forcingEvent_mass_block]

lemma forcingEvents_independent (k : ℕ) : iIndepSet (forcingEvent k) μ := by
  apply (iIndepSet_iff_meas_biInter (measurableSet_forcingEvent k)).mpr
  intro trials
  simp_rw [forcingEvent_mass_block]
  exact forcingEvent_inter_mass k trials

theorem forcing_events_recur_ae :
    (∀ k j : ℕ, MeasurableSet (forcingEvent k j)) ∧
    (∀ k j : ℕ, 0 < μ (forcingEvent k j)) ∧
    (∀ k j : ℕ, μ (forcingEvent k j) = μ (forcingEvent k 0)) ∧
    (∀ k i j : ℕ, i ≠ j → Disjoint (trialCells k i) (trialCells k j)) ∧
    (∀ k : ℕ, iIndepSet (forcingEvent k) μ) ∧
    (∀ᵐ sample ∂μ, ∀ k J : ℕ,
      ∃ j : ℕ, J ≤ j ∧ sample ∈ forcingEvent k j) := by
  refine ⟨measurableSet_forcingEvent, forcingEvent_positive, forcingEvent_mass_eq,
    trialCells_disjoint, forcingEvents_independent, ?_⟩
  rw [ae_all_iff]
  intro k
  have hsum : (∑' j, μ (forcingEvent k j)) = ∞ := by
    simp_rw [forcingEvent_mass_eq]
    exact ENNReal.tsum_const_eq_top_of_ne_zero (forcingEvent_positive k 0).ne'
  have hm := measure_limsup_eq_one (measurableSet_forcingEvent k)
    (forcingEvents_independent k) hsum
  have hae : ∀ᵐ sample ∂μ, sample ∈ atTop.limsup (forcingEvent k) :=
    (mem_ae_iff_prob_eq_one (MeasurableSet.measurableSet_limsup
      (measurableSet_forcingEvent k))).mpr hm
  filter_upwards [hae] with sample hs
  simpa only [mem_limsup_iff_frequently_mem, Filter.frequently_atTop] using hs

open FinitePhaseGridGeneratorConsistency
abbrev ForcingPhase := SizeParametricStarChainJointAdaptiveProcess.Phase

def forcing_letter (r : ℕ) : Fin 3 :=
  if r % 21 = 20 then 2 else if (r % 21) % 5 = 4 then 1 else 0

def forcing_letters : List (Fin 3) := List.ofFn (fun r : Fin 84 => forcing_letter r.val)

def forcing_address (k : ℕ) (i : Fin 3) : ℕ × Fin 4 :=
  if i = 2 then (k+1, 1) else if i = 1 then (k, 3) else (k, 1)

theorem forcing_length (k : ℕ) : (forcingWord k).length = 84 := by
  simp [forcingWord]

theorem forcing_word_map (k : ℕ) :
    forcingWord k = forcing_letters.map (forcing_address k) := by
  unfold forcingWord forcing_letters
  rw [List.map_ofFn]
  congr 1
  funext r
  by_cases h : r.val % 21 = 20
  · simp [forcingAddress, forcing_letter, forcing_address, h]
  · by_cases hh : (r.val % 21) % 5 = 4
    · simp [forcingAddress, forcing_letter, forcing_address, h, hh]
    · simp [forcingAddress, forcing_letter, forcing_address, h, hh]

def forcing_step (k : ℕ) (s : PhysicalState) (i : Fin 3) : PhysicalState :=
  let a := forcing_address k i
  actualPhysicalUpdate a.1 (labelSide a.2) (labelForward a.2) s

def forcing_projection (k : ℕ) (s : PhysicalState) : Fin 3 → ForcingPhase :=
  fun i => physicalPhase s (2*k+i.val)

def forcing_profileStep (p : Fin 3 → ForcingPhase) (i : Fin 3) : Fin 3 → ForcingPhase :=
  Function.update p i (p i + 1)

def forcing_profile (n : ℕ) (p : Fin 3 → ForcingPhase) : Fin 3 → ForcingPhase :=
  (forcing_letters.take n).foldl forcing_profileStep p

theorem forcing_succ_eq_add (p : ForcingPhase) :
    cyclicSucc (dyadicResolution_positive 0) p = p + 1 := by
  apply Fin.ext
  rfl

theorem forcing_actual_phase (c : ℕ) (side forward : Bool) (s : PhysicalState) :
    physicalPhase (actualPhysicalUpdate c side forward s) =
      changedPhase c side forward (physicalPhase s) :=
  congrArg Prod.fst (actualPhysicalUpdate_intertwines c side forward s)

theorem forcing_step_projection (k : ℕ) (s : PhysicalState) (i : Fin 3) :
    forcing_projection k (forcing_step k s i) =
      forcing_profileStep (forcing_projection k s) i := by
  funext j
  change physicalPhase (forcing_step k s i) (2*k+j.val) = _
  dsimp only [forcing_step]
  rw [forcing_actual_phase]
  fin_cases i <;> fin_cases j <;>
    simp (disch := omega) [forcing_address, forcing_projection, forcing_profileStep,
      changedPhase, labelSide, labelForward, forcing_succ_eq_add, Nat.mul_add, Nat.add_assoc]

theorem forcing_step_held (k : ℕ) (s : PhysicalState) (i : Fin 3) :
    physicalPhase (forcing_step k s i) (2*k+3) = physicalPhase s (2*k+3) := by
  dsimp only [forcing_step]
  rw [forcing_actual_phase]
  fin_cases i <;>
    simp (disch := omega) [forcing_address, changedPhase, labelSide, labelForward,
      Nat.mul_add, Nat.add_assoc]

theorem forcing_wordState_fold (k n : ℕ) (s : PhysicalState) :
    wordState k n s = (forcing_letters.take n).foldl (forcing_step k) s := by
  unfold wordState
  rw [forcing_word_map, ← List.map_take, List.foldl_map]
  rfl

theorem forcing_fold_projection (k : ℕ) (l : List (Fin 3)) (s : PhysicalState) :
    forcing_projection k (l.foldl (forcing_step k) s) =
      l.foldl forcing_profileStep (forcing_projection k s) := by
  exact (List.foldl_hom (forcing_projection k)
    (fun state i => (forcing_step_projection k state i).symm)).symm

theorem forcing_fold_held (k : ℕ) (l : List (Fin 3)) (s : PhysicalState) :
    physicalPhase (l.foldl (forcing_step k) s) (2*k+3) = physicalPhase s (2*k+3) := by
  induction l generalizing s with
  | nil => rfl
  | cons i l ih =>
    simpa only [List.foldl_cons, ih] using forcing_step_held k s i

theorem forcing_profileStep_add (p q : Fin 3 → ForcingPhase) (i : Fin 3) :
    forcing_profileStep (fun j => p j + q j) i =
      fun j => p j + forcing_profileStep q i j := by
  funext j
  by_cases h : j = i
  · subst j; simp [forcing_profileStep, add_assoc]
  · simp [forcing_profileStep, Function.update_of_ne h, h]

theorem forcing_profile_add (n : ℕ) (p q : Fin 3 → ForcingPhase) :
    forcing_profile n (fun j => p j + q j) =
      fun j => p j + forcing_profile n q j := by
  unfold forcing_profile
  exact List.foldl_hom (fun q : Fin 3 → ForcingPhase => fun j => p j + q j)
    (fun q i => forcing_profileStep_add p q i)

set_option maxRecDepth 100000 in
set_option maxHeartbeats 0 in
theorem forcing_zero_formula : ∀ a b c : ForcingPhase,
    (forcing_profile (21*c.val+5*b.val+a.val) (fun _ => 0) 0 = a) ∧
    (forcing_profile (21*c.val+5*b.val+a.val) (fun _ => 0) 1 = b) ∧
    (forcing_profile (21*c.val+5*b.val+a.val) (fun _ => 0) 2 = c) := by
  decide

theorem forcing_zero_coverage (q : Fin 3 → ForcingPhase) :
    ∃ r : Fin 85, forcing_profile r.val (fun _ => 0) = q := by
  have h0 := (q 0).isLt
  have h1 := (q 1).isLt
  have h2 := (q 2).isLt
  change (q 0).val < 4 at h0
  change (q 1).val < 4 at h1
  change (q 2).val < 4 at h2
  refine ⟨⟨21*(q 2).val+5*(q 1).val+(q 0).val, by omega⟩, ?_⟩
  obtain ⟨ha, hb, hc⟩ := forcing_zero_formula (q 0) (q 1) (q 2)
  funext i
  fin_cases i
  · exact ha
  · exact hb
  · exact hc

theorem forcing_coverage (k : ℕ) (s : PhysicalState) (target : Fin 3 → ForcingPhase) :
    ∃ r : ℕ, r ≤ 84 ∧
      (∀ i : Fin 3, physicalPhase (wordState k r s) (2*k+i.val) = target i) ∧
      physicalPhase (wordState k r s) (2*k+3) = physicalPhase s (2*k+3) := by
  let p := forcing_projection k s
  obtain ⟨r, hr⟩ := forcing_zero_coverage (fun i => target i - p i)
  refine ⟨r.val, by omega, ?_, ?_⟩
  · have he : forcing_projection k (wordState k r.val s) = target := by
      rw [forcing_wordState_fold, forcing_fold_projection]
      change forcing_profile r.val p = target
      have hadd := forcing_profile_add r.val p (fun _ => 0)
      simp only [add_zero] at hadd
      rw [hadd, hr]
      funext i
      rw [add_comm, sub_add_cancel]
    intro i
    exact congrFun he i
  · rw [forcing_wordState_fold]
    exact forcing_fold_held k _ s

theorem forcing_aligned (k : ℕ) (phase : InfinitePhase) (anchor : ForcingPhase)
    (h0 : phase (2*k) = anchor)
    (h1 : phase (2*k+1) = if taskEven k then anchor else anchor+1)
    (h2 : phase (2*k+2) = if taskEven k then anchor else anchor+1)
    (h3 : phase (2*k+3) = anchor) : infiniteAligned k phase := by
  have hz : Real.cos (cyclicPhaseValue (dyadicResolution 0) anchor -
      cyclicPhaseValue (dyadicResolution 0) (anchor+1)) = 0 := by
    apply SizeParametricStarChainJointAdaptiveProcess.phaseAlphabet_adj_cos_zero
    exact Or.inl (forcing_succ_eq_add anchor).symm
  have hzr : Real.cos (cyclicPhaseValue (dyadicResolution 0) (anchor+1) -
      cyclicPhaseValue (dyadicResolution 0) anchor) = 0 := by
    apply SizeParametricStarChainJointAdaptiveProcess.phaseAlphabet_adj_cos_zero
    exact Or.inr (forcing_succ_eq_add anchor).symm
  have hd1 : (3*k+1)/3 = k := by omega
  have hd2 : (3*k+2)/3 = k := by omega
  have hd3 : (3*k+3)/3 = k+1 := by omega
  by_cases heven : taskEven k
  all_goals
    intro role
    fin_cases role <;>
      simp [leftNat, rightNat, Nat.add_mod, hd1, hd2, hd3,
        Nat.mul_add, Nat.add_assoc, h0, h1, h2, h3, taskAlignmentNat,
        heven, hz, hzr]

theorem forcing_progress (k : ℕ) (state : PhysicalState) (hgood : GoodAt k state) :
    Reached (k+1) (wordState k 84 state) := by
  let anchor := physicalPhase state (2*k+3)
  let target : Fin 3 → ForcingPhase := fun i =>
    if i = 0 then anchor else if taskEven k then anchor else anchor+1
  obtain ⟨r, hr, hp, hh⟩ := forcing_coverage k state target
  obtain ⟨m, hm, hkm⟩ := actual_fold_goodAt ((forcingWord k).take r) state k hgood
  change GoodAt m (wordState k r state) at hm
  have hprogress : k+1 ≤ m := by
    by_contra hn
    have hmk : m = k := by omega
    subst m
    apply hm.2
    apply forcing_aligned k (physicalPhase (wordState k r state)) anchor
    · simpa [target] using hp (0 : Fin 3)
    · simpa [target] using hp (1 : Fin 3)
    · simpa [target] using hp (2 : Fin 3)
    · exact hh
  obtain ⟨last, hlast, hmlast⟩ := actual_fold_goodAt ((forcingWord k).drop r)
    (wordState k r state) m hm
  have he : ((forcingWord k).drop r).foldl
      (fun s e => actualPhysicalUpdate e.1 (labelSide e.2) (labelForward e.2) s)
      (wordState k r state) = wordState k 84 state := by
    unfold wordState
    rw [show (forcingWord k).take 84 = forcingWord k from
      List.take_of_length_le (by simp [forcingWord])]
    rw [← List.foldl_append, List.take_append_drop]
  rw [he] at hlast
  exact (reached_good_iff last (k+1) _ hlast).mpr (le_trans hprogress hmlast)

theorem frozen_no_reached_one (s0 : PhysicalState) (path : ℝ → PhysicalState)
    (hs0 : GoodAt 0 s0) (hf : CouplingFrozenAt s0 path) (t : ℝ) :
    ¬ Reached 1 (path t) := by
  intro h
  have h0 : Reached 1 s0 := by
    change physicalField s0 (3*0+1) = taskBaseNat (0+1)
    change physicalField (path t) (3*0+1) = taskBaseNat (0+1) at h
    rw [hf t] at h
    exact h
  have hbad := (reached_good_iff 0 1 s0 hs0).mp h0
  omega

theorem native_count_bounded (m : ℕ) (hm : 0 < m) (raw : RawState m)
    (ω : Sample) (t : ℝ) :
    (finiteRawClockProcess m hm ω raw t).history.count ≤ m :=
  FiniteRecordBudgetAdaptiveProcess.ExactHistory.count_le_budget _

theorem quietEvent_count_zero (ω : Sample) (K : ℕ) (hquiet : ω ∈ quietEvent K)
    (center slab : ℕ) (hc : center < 4) (hs : slab < K) :
    count ω (center, slab) = 0 := by
  have hmem : (center, slab) ∈ (Finset.range 4).product (Finset.range K) :=
    Finset.mem_product.mpr ⟨Finset.mem_range.mpr hc, Finset.mem_range.mpr hs⟩
  have hx : ω (center, slab) ∈ zeroMarkCell := hquiet (center, slab) hmem
  simpa [zeroMarkCell, count] using hx

theorem quietEvent_barrier (ω : Sample) (K : ℕ) (hquiet : ω ∈ quietEvent K) :
    BarrierUpTo ω K 0 := by
  intro slab hs
  exact ⟨quietEvent_count_zero ω K hquiet 0 slab (by omega) hs,
    quietEvent_count_zero ω K hquiet 1 slab (by omega) hs⟩

theorem quiet_no_reached_one (s0 : PhysicalState) (ω : Sample) (K : ℕ)
    (hs0 : GoodAt 0 s0) (hc : GoodClocks clockSlabWidth ω)
    (hquiet : ω ∈ quietEvent K) (t : ℝ) (_ht0 : 0 ≤ t)
    (ht : t ≤ (K : ℝ)*Δ) : ¬ Reached 1 (P ω s0 t) := by
  have hb := quietEvent_barrier ω K hquiet
  obtain ⟨front, hfront, _, hupp⟩ := finiteEvaluation_goodAt clockSlabWidth ω s0
    0 K 0 0 hb hs0 le_rfl t
  have hfront0 : front = 0 := by omega
  subst front
  have hg : GoodAt 0 (P ω s0 t) := graphicalProcess_goodAt_anchor clockSlabWidth
    clockSlabWidth_positive ω hc s0 0 0 K hs0 le_rfl hb t ht 0 hfront
  rw [reached_good_iff 0 1 _ hg]
  omega

theorem liveness_boundary_controls :
    (∀ (s0 : PhysicalState) (path : ℝ → PhysicalState), GoodAt 0 s0 → CouplingFrozenAt s0 path →
      ∀ t : ℝ, ¬ Reached 1 (path t)) ∧
    (∀ (m : ℕ) (hm : 0 < m) (raw : RawState m) (ω : Sample) (t : ℝ),
      (finiteRawClockProcess m hm ω raw t).history.count ≤ m) ∧
    (∀ K : ℕ, MeasurableSet (quietEvent K) ∧ 0 < μ (quietEvent K)) ∧
    (∀ (s0 : PhysicalState) (ω : Sample) (K : ℕ), GoodAt 0 s0 → GoodClocks clockSlabWidth ω →
      ω ∈ quietEvent K → ∀ t : ℝ, 0 ≤ t → t ≤ (K : ℝ)*Δ → ¬ Reached 1 (P ω s0 t)) ∧
    AmbientDistantControl ∧ AmbientOutsideSupportControl :=
  ⟨frozen_no_reached_one, native_count_bounded, quietEvent_measurable_positive,
    quiet_no_reached_one, ambient_locality_controls.1, ambient_locality_controls.2⟩

theorem trial_events_complete (k j : ℕ) (ω : Sample)
    (hc : GoodClocks clockSlabWidth ω) (hω : ω ∈ forcingEvent k j) :
    ∀ i, RingActive ω i →
      (∃ q, q ≤ k+2 ∧ InFootprint i.1.1 q) →
      trialStart j < ringTime clockSlabWidth ω i →
      ringTime clockSlabWidth ω i ≤ trialEnd j → i ∈ trialEvents k j := by
  intro i hi htouch hs ht
  obtain ⟨q, hq, hfoot⟩ := htouch
  have hcb : i.1.1 < k+4 := by dsimp [InFootprint] at hfoot; omega
  have hu : i.1.2 < 84*(j+1) := ringTime_slab_lt clockSlabWidth ω hc _ i ht
  have hl : 84*j ≤ i.1.2 := by
    by_contra hn
    have hle : (i.1.2 : ℝ) + 1 ≤ ((84*j : ℕ) : ℝ) := by
      exact_mod_cast (show i.1.2+1 ≤ 84*j by omega)
    have hm := (hc.1 i.1 i.2).2
    have hd : (0 : ℝ) < Δ := by exact_mod_cast clockSlabWidth_positive
    dsimp [trialStart, ringTime, eventTime] at hs
    nlinarith
  let r : Fin 84 := ⟨i.1.2-84*j, by omega⟩
  have hslab : 84*j+r.val = i.1.2 := by dsimp [r]; omega
  have hmem : (i.1.1,i.1.2) ∈ trialCells k j :=
    (trial_cell_mem k j _ _).mpr ⟨hcb,hl,hu⟩
  have hcenter : i.1.1 = (forcingAddress k r.val).1 := by
    by_contra hne
    have hz := trial_other_zero k j i.1.1 i.1.2 ω hω hmem hne
    dsimp [RingActive] at hi
    rw [hz] at hi
    omega
  have hd := trial_designated_data k j r.val r.isLt ω hω
  have hcount : count ω i.1 = 1 := by
    simpa only [hslab, ← hcenter] using hd.1
  have hrank : i.2 = 0 := by dsimp [RingActive] at hi; omega
  apply List.mem_ofFn.mpr
  refine ⟨r, ?_⟩
  exact Prod.ext (Prod.ext hcenter.symm hslab) hrank.symm

theorem trial_replay_eq_word (k j : ℕ) (ω : Sample)
    (hω : ω ∈ forcingEvent k j) (state : PhysicalState) :
    indexReplay squareLocalRule ω state (trialEvents k j) = wordState k 84 state := by
  unfold wordState forcingWord
  rw [List.take_of_length_le (by simp)]
  unfold indexReplay replay trialEvents
  rw [List.ofFn_comp' (fun r : Fin 84 => r)
      (fun r => (((forcingAddress k r.val).1,84*j+r.val),0)),
    List.ofFn_comp' (fun r : Fin 84 => r) (fun r => forcingAddress k r.val)]
  simp only [List.map_map, List.foldl_map, Function.comp_apply]
  apply congrArg (fun step : PhysicalState → Fin 84 → PhysicalState =>
    (List.ofFn (fun r : Fin 84 => r)).foldl step state)
  funext current r
  change markedPhysicalUpdate (forcingAddress k r.val).1
      (mark ω ((forcingAddress k r.val).1,84*j+r.val) 0).2 current =
    actualPhysicalUpdate (forcingAddress k r.val).1
      (labelSide (forcingAddress k r.val).2) (labelForward (forcingAddress k r.val).2) current
  have hd := trial_designated_data k j r.val r.isLt ω hω
  have hz : (mark ω ((forcingAddress k r.val).1,84*j+r.val) 0).2 =
      ((forcingAddress k r.val).2,
        (mark ω ((forcingAddress k r.val).1,84*j+r.val) 0).2.2) :=
    Prod.ext hd.2.2.1 rfl
  rw [hz]
  exact markedPhysicalUpdate_low _ _ _ _ hd.2.2.2

theorem trial_replay_prefix (s0 : PhysicalState) (ω : Sample) (k j : ℕ)
    (hc : GoodClocks clockSlabWidth ω) (hω : ω ∈ forcingEvent k j) :
    PrefixAgree (k+2) (P ω s0 (trialEnd j))
      (wordState k 84 (P ω s0 (trialStart j))) := by
  have hsol := graphicalProcess_isLocalClockSolution squareLocalRule clockSlabWidth
    clockSlabWidth_positive ω hc s0
  have hst : trialStart j ≤ trialEnd j := by
    have hd : (0 : ℝ) < Δ := by exact_mod_cast clockSlabWidth_positive
    dsimp [trialStart, trialEnd]
    push_cast
    nlinarith
  have hp := hsol.replay_of_complete_word (k+2) (trialEvents k j)
    (trialStart j) (trialEnd j) (P ω s0 (trialStart j)) hst
    (trial_events_ordered k j ω hc) (trial_events_active k j ω hc hω)
    (trial_events_complete k j ω hc hω) (fun _ _ => rfl)
  rw [trial_replay_eq_word k j ω hω] at hp
  exact hp

theorem trial_progress (s0 : PhysicalState) (ω : Sample) (k j : ℕ)
    (hc : GoodClocks clockSlabWidth ω) (hg : GoodAt k (P ω s0 (trialStart j)))
    (hω : ω ∈ forcingEvent k j) :
    PrefixAgree (k+2) (P ω s0 (trialEnd j))
      (wordState k 84 (P ω s0 (trialStart j))) ∧
    Reached (k+1) (P ω s0 (trialEnd j)) := by
  have hp := trial_replay_prefix s0 ω k j hc hω
  refine ⟨hp, ?_⟩
  change physicalField (P ω s0 (trialEnd j)) (3*k+1) = taskBaseNat (k+1)
  rw [prefixAgree_physicalField hp _ (by omega)]
  exact forcing_progress k _ hg

theorem local_forcing_word_progress :
    (∀ k : ℕ, (forcingWord k).length = 84) ∧
    (∀ (k : ℕ) (state : PhysicalState)
        (target : Fin 3 → SizeParametricStarChainJointAdaptiveProcess.Phase),
      ∃ r : ℕ, r ≤ 84 ∧
        (∀ i : Fin 3, physicalPhase (wordState k r state) (2*k+i.val) = target i) ∧
        physicalPhase (wordState k r state) (2*k+3) = physicalPhase state (2*k+3)) ∧
    (∀ (k : ℕ) (state : PhysicalState), GoodAt k state → Reached (k+1) (wordState k 84 state)) ∧
    (∀ (s0 : PhysicalState) (ω : Sample) (k j : ℕ),
      GoodClocks clockSlabWidth ω → GoodAt k (P ω s0 (trialStart j)) →
      ω ∈ forcingEvent k j →
      PrefixAgree (k+2) (P ω s0 (trialEnd j))
        (wordState k 84 (P ω s0 (trialStart j))) ∧ Reached (k+1) (P ω s0 (trialEnd j))) :=
  ⟨forcing_length, forcing_coverage, forcing_progress, trial_progress⟩

theorem reached_all_prefixes (s0 : PhysicalState) (hs0 : GoodAt 0 s0)
    (ω : Sample) (hc : GoodClocks clockSlabWidth ω)
    (hrec : ∀ n J : ℕ, ∃ j : ℕ, J ≤ j ∧ ω ∈ forcingEvent n j) :
    ∀ n : ℕ, ∃ q : ℕ, Reached n (P ω s0 ((q : ℝ)*Δ)) := by
  intro n
  induction n with
  | zero => exact ⟨0, trivial⟩
  | succ n ih =>
    obtain ⟨q, hq⟩ := ih
    obtain ⟨j, hqj, hevent⟩ := hrec n q
    have hd : (0 : ℝ) < Δ := by exact_mod_cast clockSlabWidth_positive
    have hs : 0 ≤ (q : ℝ)*Δ := mul_nonneg (Nat.cast_nonneg _) hd.le
    have hqt : (q : ℝ)*Δ ≤ trialStart j := by
      have hq' : (q : ℝ) ≤ ((84*j : ℕ) : ℝ) := by
        exact_mod_cast (show q ≤ 84*j by omega)
      exact mul_le_mul_of_nonneg_right hq' hd.le
    have hstart := reached_path_monotone s0 hs0 ω hc _ _ hs hqt n hq
    obtain ⟨boundary, slabs, _, _, _, hall⟩ := graphicalProcess_front_bounded
      clockSlabWidth clockSlabWidth_positive ω hc s0 0 hs0 (trialStart j)
    obtain ⟨m, _, _, hm⟩ := hall (trialStart j) le_rfl
    have hnm := (reached_good_iff m n _ hm).mp hstart
    by_cases hnext : n+1 ≤ m
    · exact ⟨84*j, (reached_good_iff m (n+1) _ hm).mpr hnext⟩
    · have hmn : m = n := by omega
      subst m
      exact ⟨84*(j+1), (trial_progress s0 ω n j hc hm hevent).2⟩

/-- The finite-write certificate is inherited with its actual chronological
ring list and finite-evaluation equality, then intersected with the recurrent
marked-event law. The initial state is fixed before the almost-sure quantifier. -/
theorem every_finite_prefix_reached_ae (s0 : PhysicalState) (hs0 : GoodAt 0 s0) :
    ∀ᵐ ω ∂μ,
      (∀ n : ℕ, ∃ q : ℕ, Reached n (P ω s0 ((q : ℝ)*Δ))) ∧
      (∀ n : ℕ, ∃ q : ℕ,
        ∀ i < n, physicalField (P ω s0 ((q : ℝ)*Δ)) (3*i+1) = taskBaseNat (i+1)) ∧
      (∀ T : ℝ, ∃ boundary : ℕ,
        ∀ t : ℝ, 0 ≤ t → t ≤ T →
          ∃ m : ℕ, m ≤ boundary ∧ GoodAt m (P ω s0 t)) ∧
      (∀ T : ℝ, ∃ times : Finset ℝ,
        ∀ s t : ℝ, 0 ≤ s → s ≤ t → t ≤ T →
          (∀ u ∈ times, ¬ (s < u ∧ u ≤ t)) →
          physicalField (P ω s0 s) = physicalField (P ω s0 t)) := by
  have hrec : ∀ᵐ ω ∂μ, ∀ n J : ℕ, ∃ j : ℕ, J ≤ j ∧ ω ∈ forcingEvent n j :=
    forcing_events_recur_ae.2.2.2.2.2
  filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive,
    hrec, infiniteFront_finiteWrites s0 0 hs0] with ω hc hr hfinite
  have harrivals := reached_all_prefixes s0 hs0 ω hc hr
  refine ⟨harrivals, ?_, ?_, ?_⟩
  · intro n
    obtain ⟨q, hq⟩ := harrivals n
    obtain ⟨boundary, slabs, times, hbarrier, hcrosswalk, hfront, hquiet⟩ :=
      hfinite ((q : ℝ)*Δ)
    obtain ⟨m, _, hm⟩ := hfront _ le_rfl
    exact ⟨q, (reached_prefix_iff m n _ hm).mp hq⟩
  · intro T
    obtain ⟨boundary, slabs, times, hbarrier, hcrosswalk, hfront, hquiet⟩ := hfinite T
    exact ⟨boundary, fun t _ ht => hfront t ht⟩
  · intro T
    obtain ⟨boundary, slabs, times, hbarrier, hcrosswalk, hfront, hquiet⟩ := hfinite T
    exact ⟨times, fun s t _ hst ht hno => hquiet s t hst ht hno⟩

end
end Foundation.Rung0.SquareChainLearningLiveness

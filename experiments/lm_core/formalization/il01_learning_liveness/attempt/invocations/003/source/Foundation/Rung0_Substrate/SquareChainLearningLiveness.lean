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

def Reached : ℕ → PhysicalState → Prop
  | 0, _ => True
  | k + 1, state => physicalField state (3*k+1) = taskBaseNat (k+1)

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
  exact ⟨by simpa [RingActive, hd.1], by dsimp; omega,
    trial_time_bounds j r.val r.isLt _ ω hc⟩

lemma measurableSet_zeroMarkCell : MeasurableSet zeroMarkCell :=
  (measurableSet_singleton 0).prod MeasurableSet.univ

lemma measurableSet_trialRegion (k j : ℕ) (cell : Cell) :
    MeasurableSet (trialRegion k j cell) := by
  unfold trialRegion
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
  unfold trialRegion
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

end
end Foundation.Rung0.SquareChainLearningLiveness

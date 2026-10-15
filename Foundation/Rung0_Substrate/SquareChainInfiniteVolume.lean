/-
Phase51 authoring. The independently specified stopped finite comparison law
below is built from the unchanged Phase50 raw learner, not from the graphical
construction whose equality with it is proved separately below.
-/
import Foundation.Rung0_Substrate.SquareChainLocalLearning
import Foundation.Rung0_Substrate.FiniteRangeLineGraphicalProcess
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock
import Mathlib.MeasureTheory.Integral.Indicator

namespace Foundation.Rung0
namespace SquareChainInfiniteVolume

open MeasureTheory ProbabilityTheory
open BoundedDegreeLearningGadgets SquareChainLocalLearning
open FiniteRecordBudgetAdaptiveProcess FinitePushedRateJumpProcess
open FinitePushedRateJumpProcessClock
open FinitePhaseGridGeneratorConsistency FiniteNoisyOscillatorThermodynamics
open DyadicKuramotoGeneratorDynkinBinding
open SizeParametricStarChainCLRWitness Classical
open scoped BigOperators ENNReal NNReal Topology

noncomputable section

abbrev RawState (m : ℕ) := GadgetState (2 * m + 2) m m

def squareLaw (m : ℕ) (hm : 0 < m) := gadgetLaw (finiteGeometry m hm)

def rawProposalRate (m : ℕ) (hm : 0 < m) (state : RawState m)
    (nextPhase : GadgetPhase (2 * m + 2)) : ℝ := by
  classical
  exact if state.history.Terminal then 0 else
    (gadgetRates (preCoupling (squareLaw m hm) state)).rate state.phase nextPhase

theorem rawProposalRate_nonnegative (m : ℕ) (hm : 0 < m) (state : RawState m)
    (nextPhase : GadgetPhase (2 * m + 2)) : 0 ≤ rawProposalRate m hm state nextPhase := by
  unfold rawProposalRate
  split_ifs
  · exact le_rfl
  · exact (gadgetRates _).nonnegative _ _

theorem rawProposalRate_self (m : ℕ) (hm : 0 < m) (state : RawState m) :
    rawProposalRate m hm state state.phase = 0 := by
  unfold rawProposalRate
  split_ifs
  · rfl
  · exact (gadgetRates _).diagonal_zero _

def rawPushedRate (m : ℕ) (hm : 0 < m) (state next : RawState m) : ℝ :=
  ∑ phase : GadgetPhase (2 * m + 2),
    if advance (squareLaw m hm) (policyAt (squareLaw m hm) state) state phase = next
    then rawProposalRate m hm state phase else 0

theorem rawPushedRate_nonnegative (m : ℕ) (hm : 0 < m) (state next : RawState m) :
    0 ≤ rawPushedRate m hm state next := by
  apply Finset.sum_nonneg
  intro phase _
  split_ifs
  · exact rawProposalRate_nonnegative _ _ _ _
  · exact le_rfl

theorem rawPushedRate_stopped (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hstop : state.history.Terminal) (next : RawState m) : rawPushedRate m hm state next = 0 := by
  apply Finset.sum_eq_zero
  intro phase _
  split_ifs
  · simp [rawProposalRate, hstop]
  · rfl

theorem rawPushedRate_self (m : ℕ) (hm : 0 < m) (state : RawState m) :
    rawPushedRate m hm state state = 0 := by
  by_cases hstop : state.history.Terminal
  · exact rawPushedRate_stopped m hm state hstop state
  apply Finset.sum_eq_zero
  intro phase _
  split_ifs with heq
  · have hphase := congrArg JointState.phase heq
    rw [advance_phase_of_not_terminal _ _ _ _ hstop] at hphase
    rw [hphase]
    exact rawProposalRate_self m hm state
  · rfl

theorem rawPushedRate_sum (m : ℕ) (hm : 0 < m) (state : RawState m) :
    (∑ next, rawPushedRate m hm state next) = ∑ phase, rawProposalRate m hm state phase := by
  unfold rawPushedRate
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro phase _
  rw [Finset.sum_ite_eq]
  simp

theorem rawProposal_exit_positive (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hactive : ¬ state.history.Terminal) : 0 < ∑ phase, rawProposalRate m hm state phase := by
  let next := indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase
    (⟨0, by omega⟩, true)
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase next :=
    indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _
  have hpositive : 0 < rawProposalRate m hm state next := by
    rw [rawProposalRate, if_neg hactive]
    exact gadgetRate_positive_of_move _ hmove
  exact lt_of_lt_of_le hpositive
    (Finset.single_le_sum (fun phase _ => rawProposalRate_nonnegative m hm state phase)
      (Finset.mem_univ next))

/-- Independent stopped finite raw-rate system on the existing exact-history carrier. -/
def squareRateSystem (m : ℕ) (hm : 0 < m) : RateSystem (RawState m) where
  rate := rawPushedRate m hm
  stopped := fun state => state.history.Terminal
  rate_nonnegative := rawPushedRate_nonnegative m hm
  rate_self := rawPushedRate_self m hm
  rate_stopped := rawPushedRate_stopped m hm
  active_exit_positive := by
    intro state hactive
    rw [rawPushedRate_sum]
    exact rawProposal_exit_positive m hm state hactive

abbrev RawAddress (m : ℕ) := Fin (2 * m + 2) × Bool

def rawAddressPhase (m : ℕ) (state : RawState m) (address : RawAddress m) :
    GadgetPhase (2 * m + 2) :=
  indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase address

def rawAddressRate (m : ℕ) (hm : 0 < m) (state : RawState m) (address : RawAddress m) : ℝ :=
  rawProposalRate m hm state (rawAddressPhase m state address)

def rawAddressDestination (m : ℕ) (hm : 0 < m) (state : RawState m)
    (address : RawAddress m) : RawState m :=
  advance (squareLaw m hm) (policyAt (squareLaw m hm) state) state
    (rawAddressPhase m state address)

theorem rawProposalRate_of_forbidden (m : ℕ) (hm : 0 < m) (state : RawState m)
    (phase : GadgetPhase (2 * m + 2))
    (hforbidden : ¬ CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase phase) :
    rawProposalRate m hm state phase = 0 := by
  unfold rawProposalRate
  split_ifs
  · rfl
  · exact cyclicGridSparseKuramotoRate_eq_zero_of_forbidden 1 1
      (preCoupling (squareLaw m hm) state) (by norm_num) (by norm_num) hforbidden

/-- Reindex proposals, not destinations: collisions of the raw advance are retained. -/
theorem rawPushedRate_eq_address_sum (m : ℕ) (hm : 0 < m) (state next : RawState m) :
    rawPushedRate m hm state next =
      ∑ address : RawAddress m, if rawAddressDestination m hm state address = next
        then rawAddressRate m hm state address else 0 := by
  let allowed := fun phase : GadgetPhase (2 * m + 2) =>
    CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase phase
  let summand := fun phase : GadgetPhase (2 * m + 2) =>
    if advance (squareLaw m hm) (policyAt (squareLaw m hm) state) state phase = next
      then rawProposalRate m hm state phase else 0
  change (∑ phase, summand phase) = _
  calc
    _ = ∑ phase ∈ Finset.univ.filter allowed, summand phase := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro phase _ hnot
      have hf : ¬ allowed phase := by simpa [allowed] using hnot
      simp [summand, rawProposalRate_of_forbidden m hm state phase hf]
    _ = ∑ phase : {phase // allowed phase}, summand phase := by
      apply Finset.sum_subtype
      intro phase
      simp [allowed]
    _ = ∑ address : RawAddress m,
        summand ((cyclicNeighborEquiv (by norm_num [dyadicResolution]) state.phase) address) := by
      exact (Equiv.sum_comp (cyclicNeighborEquiv (by norm_num [dyadicResolution]) state.phase)
        (fun phase => summand phase)).symm
    _ = _ := by rfl

def physicalProjection (m : ℕ) (hm : 0 < m) (state : RawState m) :
    GadgetPhase (2 * m + 2) × CLRCouplingFieldDynamics.CouplingField (2 * m + 2) :=
  (state.phase, preCoupling (squareLaw m hm) state)

/-- This is the independent law to identify, not a definition by graphical replay. -/
def finiteRawPhysicalPathLaw (m : ℕ) (hm : 0 < m) (initial : RawState m) :
    Measure (ℝ → GadgetPhase (2 * m + 2) ×
      CLRCouplingFieldDynamics.CouplingField (2 * m + 2)) :=
  (seededJumpMeasure (squareRateSystem m hm) initial).map
    (fun sample time => physicalProjection m hm
      (stateAt (squareRateSystem m hm) sample (ENNReal.ofReal time)))

/-! ## First ownership and the independently specified finite-displacement fields -/

def firstOwnerNat (edge : ℕ) : ℕ :=
  if edge % 3 = 0 then edge / 3 - 1 else edge / 3

def initialInfiniteField (edge : ℕ) : ℝ := taskBaseNat (firstOwnerNat edge)

theorem initialInfiniteField_rung (column : ℕ) :
    initialInfiniteField (3 * column) = taskBaseNat (column - 1) := by
  simp [initialInfiniteField, firstOwnerNat]

theorem initialInfiniteField_rail (column : ℕ) (side : Bool) :
    initialInfiniteField (3 * column + if side then 2 else 1) = taskBaseNat column := by
  have h1 : (3 * column + 1) / 3 = column := by omega
  have h2 : (3 * column + 2) / 3 = column := by omega
  cases side <;> simp [initialInfiniteField, firstOwnerNat, h1, h2]

/-- Closed coordinate expression, proved below equal to initial field plus the
finite sum of exactly the existing signed mask displacements. It is never an actuator. -/
def comparisonField (front edge : ℕ) : ℝ :=
  if edge % 3 = 0 then
    if edge / 3 = front then taskBaseNat (edge / 3) else taskBaseNat (edge / 3 + 1)
  else if edge / 3 < front then taskBaseNat (edge / 3 + 1) else taskBaseNat (edge / 3)

theorem comparisonField_rung (front column : ℕ) :
    comparisonField front (3 * column) =
      if column = front then taskBaseNat column else taskBaseNat (column + 1) := by
  simp [comparisonField]

theorem comparisonField_rail (front column : ℕ) (side : Bool) :
    comparisonField front (3 * column + if side then 2 else 1) =
      if column < front then taskBaseNat (column + 1) else taskBaseNat column := by
  have h1 : (3 * column + 1) / 3 = column := by omega
  have h2 : (3 * column + 2) / 3 = column := by omega
  cases side <;> simp [comparisonField, h1, h2]

theorem comparisonField_zero : comparisonField 0 = initialInfiniteField := by
  funext edge
  unfold comparisonField initialInfiniteField firstOwnerNat
  by_cases h : edge % 3 = 0
  · simp only [h, if_true]
    by_cases hz : edge / 3 = 0
    · simp [hz]
    · rw [if_neg hz, taskBaseNat_pred_eq_succ (by omega)]
  · simp [h]

theorem comparisonField_binary (front : ℕ) : BinaryField (comparisonField front) := by
  intro edge
  unfold comparisonField taskBaseNat
  split_ifs <;> simp

theorem taskBaseNat_ne_succ (k : ℕ) : taskBaseNat k ≠ taskBaseNat (k + 1) := by
  rw [taskBaseNat_succ]
  rcases taskSignNat_eq_one_or_neg_one k with h | h <;> rw [h] <;> nlinarith [d_positive]

theorem comparisonField_ready (front : ℕ) : infiniteReady front (comparisonField front) := by
  intro role
  fin_cases role
  · simp [comparisonField_rung]
  · simpa using comparisonField_rail front front false
  · simpa using comparisonField_rail front front true
  · have he : 3 * front + 3 = 3 * (front + 1) := by omega
    change comparisonField front (3 * front + 3) = taskBaseNat front
    rw [he, comparisonField_rung, if_neg (by omega), taskBaseNat_add_two]

theorem comparisonField_ready_iff (front k : ℕ) :
    infiniteReady k (comparisonField front) ↔ k = front := by
  constructor
  · intro h
    have hr := h (0 : Fin 4)
    change comparisonField front (3 * k + 0) = taskBaseNat k at hr
    simp only [Nat.add_zero, comparisonField_rung] at hr
    by_contra hne
    rw [if_neg hne] at hr
    exact taskBaseNat_ne_succ k hr.symm
  · rintro rfl
    exact comparisonField_ready _

theorem comparisonField_succ (front edge : ℕ) :
    comparisonField (front + 1) edge =
      if 3 * front ≤ edge ∧ edge ≤ 3 * front + 3 then taskBaseNat (front + 1)
      else comparisonField front edge := by
  have hmod := Nat.mod_lt edge (by omega : 0 < 3)
  have hdiv := Nat.mod_add_div edge 3
  unfold comparisonField
  by_cases h : edge % 3 = 0
  · simp only [h, if_true]
    by_cases hfront : edge / 3 = front
    · simp [hfront, show 3 * front ≤ edge ∧ edge ≤ 3 * front + 3 by omega]
    · by_cases hnext : edge / 3 = front + 1
      · simp [hnext, hfront, show 3 * front ≤ edge ∧ edge ≤ 3 * front + 3 by omega]
      · simp [hfront, hnext, show ¬ (3 * front ≤ edge ∧ edge ≤ 3 * front + 3) by omega]
  · simp only [h, if_false]
    by_cases hfront : edge / 3 = front
    · simp [hfront, show 3 * front ≤ edge ∧ edge ≤ 3 * front + 3 by omega]
    · have hlt : edge / 3 < front + 1 ↔ edge / 3 < front := by omega
      simp [hlt, show ¬ (3 * front ≤ edge ∧ edge ≤ 3 * front + 3) by omega]

theorem comparisonField_succ_add (front edge : ℕ) :
    comparisonField (front + 1) edge = comparisonField front edge +
      if 3 * front ≤ edge ∧ edge ≤ 3 * front + 3 then taskSignNat front * d else 0 := by
  rw [comparisonField_succ]
  split_ifs with h
  · have he : edge = 3 * front + (⟨edge - 3 * front, by omega⟩ : Fin 4).val := by simp; omega
    have hr := comparisonField_ready front (⟨edge - 3 * front, by omega⟩ : Fin 4)
    rw [← he] at hr
    rw [hr, taskBaseNat_succ]
  · simp

theorem comparisonField_displacement_sum (front edge : ℕ) :
    comparisonField front edge = initialInfiniteField edge +
      ∑ k ∈ Finset.range front,
        if 3 * k ≤ edge ∧ edge ≤ 3 * k + 3 then taskSignNat k * d else 0 := by
  induction front with
  | zero => simp [comparisonField_zero]
  | succ n ih => rw [comparisonField_succ_add, ih, Finset.sum_range_succ]; ring

theorem observedMaskEuler_comparison (front : ℕ) (phase : InfinitePhase)
    (haligned : infiniteAligned front phase) :
    observedMaskEuler front phase (comparisonField front) = comparisonField (front + 1) := by
  rw [observedMaskEuler_eq front phase _ (comparisonField_ready front) haligned]
  funext edge
  rw [comparisonField_succ]
  congr 1
  apply propext
  constructor
  · rintro ⟨role, rfl⟩; omega
  · intro h
    exact ⟨⟨edge - 3 * front, by omega⟩, by simp; omega⟩

def GoodAt (front : ℕ) (state : PhysicalState) : Prop :=
  physicalField state = comparisonField front ∧ ¬ infiniteAligned front (physicalPhase state)

theorem localSelected_comparison_some (center front selected : ℕ) (before after : InfinitePhase) :
    localSelected center before after (comparisonField front) = some selected ↔
      selected = front ∧ (front = center ∨ front + 1 = center) ∧ infiniteAligned front after := by
  constructor
  · intro hs
    obtain ⟨hi, ht⟩ := localSelected_some center selected before after (comparisonField front) hs
    have hk := (comparisonField_ready_iff front selected).mp ht.1
    subst selected
    exact ⟨rfl, hi, ht.2⟩
  · rintro ⟨hk, hi, ha⟩
    subst selected
    rcases hi with h | h
    · subst center
      simp [localSelected, Trigger, comparisonField_ready front, ha]
    · have hc : ¬ Trigger center before after (comparisonField front) := by
        intro ht
        have he := (comparisonField_ready_iff front center).mp ht.1
        omega
      have hp : center - 1 = front := by omega
      have hz : 0 < center := by omega
      unfold localSelected
      rw [if_neg hc]
      have hpred : Trigger (center - 1) before after (comparisonField front) := by
        rw [hp]
        exact ⟨comparisonField_ready front, ha⟩
      rw [if_pos ⟨hz, hpred⟩, hp]

theorem infiniteAligned_not_successor (front : ℕ) (phase : InfinitePhase)
    (ha : infiniteAligned front phase) : ¬ infiniteAligned (front + 1) phase := by
  intro hb
  have hx := ha (3 : Fin 4)
  have hy := hb (0 : Fin 4)
  change Real.cos (cyclicPhaseValue (dyadicResolution 0) (phase (leftNat (3 * front + 3))) -
    cyclicPhaseValue (dyadicResolution 0) (phase (rightNat (3 * front + 3)))) = taskAlignmentNat front at hx
  change Real.cos (cyclicPhaseValue (dyadicResolution 0) (phase (leftNat (3 * (front + 1) + 0))) -
    cyclicPhaseValue (dyadicResolution 0) (phase (rightNat (3 * (front + 1) + 0)))) =
      taskAlignmentNat (front + 1) at hy
  have he : 3 * front + 3 = 3 * (front + 1) + 0 := by omega
  rw [he] at hx
  have heq : taskAlignmentNat front = taskAlignmentNat (front + 1) := hx.symm.trans hy
  by_cases hn : taskEven front
  · have hs : ¬ taskEven (front + 1) := fun h => (taskEven_succ_iff front).mp h hn
    simp [taskAlignmentNat, hn, hs] at heq
  · have hs : taskEven (front + 1) := (taskEven_succ_iff front).mpr hn
    simp [taskAlignmentNat, hn, hs] at heq

def squareLocalRule : FiniteRangeLineGraphicalProcess.RadiusOneRule ColumnState
    FiniteRangeLineGraphicalProcess.Payload where
  update := markedPhysicalUpdate
  unchanged := markedPhysicalUpdate_outside
  reads := fun center mark state other h coordinate hc => markedPhysicalUpdate_reads center mark h coordinate hc

def columnClockRate : ℝ≥0 := ⟨4 * rateUpper, mul_nonneg (by norm_num) rateUpper_positive.le⟩
def clockSlabWidth : ℝ≥0 := 1 / (1 + columnClockRate)

theorem columnClockRate_positive : 0 < columnClockRate := by
  change (0 : ℝ) < 4 * rateUpper
  exact mul_pos (by norm_num) rateUpper_positive

theorem clockSlabWidth_positive : 0 < clockSlabWidth := by
  unfold clockSlabWidth
  positivity

/-- The actual infinite physical path is evaluated from the marked clocks;
neither a terminal counter nor a prescribed front update enters this definition. -/
def infinitePhysicalProcess (sample : CountableMarkedLocalClocks.Sample)
    (initial : PhysicalState) : ℝ → PhysicalState :=
  FiniteRangeLineGraphicalProcess.graphicalProcess squareLocalRule clockSlabWidth sample initial

def infinitePhysicalLaw (initial : PhysicalState) : Measure (ℝ → PhysicalState) :=
  (CountableMarkedLocalClocks.clockMeasure columnClockRate clockSlabWidth).map
    (fun sample => infinitePhysicalProcess sample initial)

theorem infinitePhysicalProcess_measurable :
    Measurable (fun pair : (CountableMarkedLocalClocks.Sample × PhysicalState) × ℝ =>
      infinitePhysicalProcess pair.1.1 pair.1.2 pair.2) :=
  FiniteRangeLineGraphicalProcess.measurable_graphicalProcess_joint squareLocalRule
    measurable_markedPhysicalUpdate clockSlabWidth

theorem infinitePhysicalLaw_probability (initial : PhysicalState) :
    IsProbabilityMeasure (infinitePhysicalLaw initial) := by
  have hm : Measurable (fun sample => infinitePhysicalProcess sample initial) := by
    exact (FiniteRangeLineGraphicalProcess.measurable_graphicalProcess squareLocalRule
      measurable_markedPhysicalUpdate clockSlabWidth).comp (measurable_id.prodMk measurable_const)
  exact Measure.isProbabilityMeasure_map hm.aemeasurable

theorem infiniteAligned_changedPhase_nonincident (center front : ℕ) (side forward : Bool)
    (phase : InfinitePhase) (hc : center ≠ front) (hc1 : center ≠ front + 1) :
    infiniteAligned front (changedPhase center side forward phase) ↔ infiniteAligned front phase := by
  have hend (role : Fin 4) :
      leftNat (3 * front + role.val) ≠ (2 * center + if side then 1 else 0) ∧
      rightNat (3 * front + role.val) ≠ (2 * center + if side then 1 else 0) := by
    have hr := role.isLt
    unfold leftNat rightNat
    split_ifs <;> omega
  unfold infiniteAligned
  apply forall_congr'
  intro role
  simp only [changedPhase, Function.update_of_ne (hend role).1, Function.update_of_ne (hend role).2]

theorem actualPhysicalUpdate_goodAt (center front : ℕ) (side forward : Bool)
    (state : PhysicalState) (hgood : GoodAt front state) :
    ∃ nextFront, GoodAt nextFront (actualPhysicalUpdate center side forward state) ∧
      front ≤ nextFront ∧ nextFront ≤ front + 1 ∧
        (front < nextFront → front = center ∨ front + 1 = center) := by
  let after := changedPhase center side forward (physicalPhase state)
  have hp : physicalPhase (actualPhysicalUpdate center side forward state) = after :=
    congrArg Prod.fst (actualPhysicalUpdate_intertwines center side forward state)
  have hf : physicalField (actualPhysicalUpdate center side forward state) =
      (actualLocalUpdate center side forward (physicalPhase state) (comparisonField front)).2 := by
    have h := congrArg Prod.snd (actualPhysicalUpdate_intertwines center side forward state)
    simpa only [hgood.1] using h
  change physicalField (actualPhysicalUpdate center side forward state) =
    (match localSelected center (physicalPhase state) after (comparisonField front) with
      | none => comparisonField front
      | some k => observedMaskEuler k after (comparisonField front)) at hf
  cases hs : localSelected center (physicalPhase state) after (comparisonField front) with
  | none =>
    refine ⟨front, ⟨?_, ?_⟩, le_rfl, by omega, ?_⟩
    · simpa only [hs] using hf
    · rw [hp]
      intro ha
      by_cases hi : front = center ∨ front + 1 = center
      · have hsel := (localSelected_comparison_some center front front (physicalPhase state) after).mpr
          ⟨rfl, hi, ha⟩
        rw [hs] at hsel
        cases hsel
      · apply hgood.2
        exact (infiniteAligned_changedPhase_nonincident center front side forward
          (physicalPhase state) (by omega) (by omega)).mp ha
    · intro hn; omega
  | some k =>
    obtain ⟨hk, hi, ha⟩ :=
      (localSelected_comparison_some center front k (physicalPhase state) after).mp hs
    subst k
    refine ⟨front + 1, ⟨?_, ?_⟩, by omega, le_rfl, fun _ => hi⟩
    · simpa only [hs, observedMaskEuler_comparison front after ha] using hf
    · rw [hp]
      exact infiniteAligned_not_successor front after ha

theorem markedPhysicalUpdate_goodAt (center front : ℕ) (mark : Fin 4 × ℝ)
    (state : PhysicalState) (hgood : GoodAt front state) :
    ∃ nextFront, GoodAt nextFront (markedPhysicalUpdate center mark state) ∧
      front ≤ nextFront ∧ nextFront ≤ front + 1 ∧
        (front < nextFront → front = center ∨ front + 1 = center) := by
  unfold markedPhysicalUpdate
  split_ifs
  · exact actualPhysicalUpdate_goodAt center front (labelSide mark.1) (labelForward mark.1) state hgood
  · exact ⟨front, hgood, le_rfl, by omega, by intro h; omega⟩

theorem quiet_word_goodAt (events : List (ℕ × (Fin 4 × ℝ)))
    (state : PhysicalState) (front boundary : ℕ)
    (hquiet : ∀ event ∈ events, event.1 ≠ boundary ∧ event.1 ≠ boundary + 1)
    (hgood : GoodAt front state) (hbound : front ≤ boundary) :
    ∃ nextFront, GoodAt nextFront (events.foldl
      (fun current event => markedPhysicalUpdate event.1 event.2 current) state) ∧
      front ≤ nextFront ∧ nextFront ≤ boundary := by
  induction events generalizing state front with
  | nil => exact ⟨front, hgood, le_rfl, hbound⟩
  | cons event tail ih =>
    have he := hquiet event (by simp)
    have ht : ∀ e ∈ tail, e.1 ≠ boundary ∧ e.1 ≠ boundary + 1 :=
      fun e h => hquiet e (by simp [h])
    obtain ⟨n1, hg1, h01, hstep, hloc⟩ :=
      markedPhysicalUpdate_goodAt event.1 front event.2 state hgood
    have hb1 : n1 ≤ boundary := by
      by_contra hbad
      have hi := hloc (by omega : front < n1)
      rcases hi with hi | hi <;> omega
    obtain ⟨n2, hg2, h12, hb2⟩ :=
      ih (state := markedPhysicalUpdate event.1 event.2 state) (front := n1) ht hg1 hb1
    exact ⟨n2, by simpa only [List.foldl_cons] using hg2, h01.trans h12, hb2⟩

theorem finiteFirstOwner_val (m : ℕ) (hm : 0 < m) (edge : Fin (3 * m + 1)) :
    (firstOwner (finiteGeometry m hm) edge).val = firstOwnerNat edge.val := by
  have he := edge.isLt
  have hdiv := Nat.mod_add_div edge.val 3
  have hmod := Nat.mod_lt edge.val (by omega : 0 < 3)
  have hklt : firstOwnerNat edge.val < m := by unfold firstOwnerNat; split_ifs <;> omega
  let k : Fin m := ⟨firstOwnerNat edge.val, hklt⟩
  have hkmem : edge ∈ (finiteGeometry m hm).mask k := by
    change edge ∈ finiteMask k
    rw [mem_finiteMask]
    change 3 * firstOwnerNat edge.val ≤ edge.val ∧ edge.val ≤ 3 * firstOwnerNat edge.val + 3
    unfold firstOwnerNat
    split_ifs <;> omega
  have hupper : (firstOwner (finiteGeometry m hm) edge).val ≤ firstOwnerNat edge.val :=
    firstOwner_le (finiteGeometry m hm) edge k hkmem
  have hmem := firstOwner_mem (finiteGeometry m hm) edge
  change edge ∈ finiteMask (firstOwner (finiteGeometry m hm) edge) at hmem
  have hb := (mem_finiteMask (firstOwner (finiteGeometry m hm) edge) edge).mp hmem
  have hlower : firstOwnerNat edge.val ≤ (firstOwner (finiteGeometry m hm) edge).val := by
    unfold firstOwnerNat
    split_ifs <;> omega
  exact Nat.le_antisymm hupper hlower

theorem finiteInitialLevel_eq (m : ℕ) (hm : 0 < m) (edge : Fin (3 * m + 1)) :
    initialLevel (finiteGeometry m hm) edge = initialInfiniteField edge.val := by
  unfold initialLevel initialInfiniteField
  rw [finiteFirstOwner_val m hm edge]

theorem finiteScheduledLevel_eq (m : ℕ) (hm : 0 < m) (front : ℕ) (hn : front ≤ m)
    (edge : Fin (3 * m + 1)) :
    scheduledLevel (finiteGeometry m hm) front edge = comparisonField front edge.val := by
  induction front with
  | zero => simpa [scheduledLevel, comparisonField_zero] using finiteInitialLevel_eq m hm edge
  | succ n ih =>
    have hlt : n < m := by omega
    rw [scheduledLevel_succ (finiteGeometry m hm) (⟨n, hlt⟩ : Fin m) edge,
      ih (by omega), comparisonField_succ_add]
    simp only [finiteGeometry, mem_finiteMask]

theorem finiteCascadeField_eq (m : ℕ) (hm : 0 < m) (front : ℕ) (hn : front ≤ m) :
    cascadeField (finiteGeometry m hm) front =
      edgeField (finiteGeometry m hm) (fun edge => comparisonField front edge.val) := by
  rw [cascadeField_eq_scheduledField (finiteGeometry m hm) (by norm_num) front hn]
  change edgeField (finiteGeometry m hm) (scheduledLevel (finiteGeometry m hm) front) = _
  exact congrArg (edgeField (finiteGeometry m hm))
    (funext (fun edge => finiteScheduledLevel_eq m hm front hn edge))

theorem finiteAdapted_preCoupling_eq (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hadapted : GadgetAdapted (finiteGeometry m hm) state) :
    preCoupling (squareLaw m hm) state =
      edgeField (finiteGeometry m hm) (fun edge => comparisonField state.history.count edge.val) := by
  change preCoupling (gadgetLaw (finiteGeometry m hm)) state = _
  rw [hadapted]
  exact finiteCascadeField_eq m hm state.history.count (ExactHistory.count_le_budget state.history)

open CountableMarkedLocalClocks FiniteRangeLineGraphicalProcess

theorem finiteEvaluation_goodAt (duration : ℝ≥0) (sample : Sample)
    (initial : PhysicalState) (columns slabs front boundary : ℕ)
    (hbarrier : BarrierUpTo sample slabs boundary)
    (hgood : GoodAt front initial) (hbound : front ≤ boundary) (time : ℝ) :
    ∃ nextFront, GoodAt nextFront
      (finiteEvaluation squareLocalRule duration sample initial columns slabs time) ∧
      front ≤ nextFront ∧ nextFront ≤ boundary := by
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
  exact quiet_word_goodAt
    (indices.map (fun index => (index.1.1, (mark sample index.1 index.2).2)))
    initial front boundary hinactive hgood hbound

theorem prefixAgree_physicalField {boundary : ℕ} {state other : PhysicalState}
    (hagree : PrefixAgree boundary state other) (edge : ℕ)
    (he : edge / 3 ≤ boundary) :
    physicalField state edge = physicalField other edge := by
  simp only [physicalField, physicalBit, hagree _ he]

theorem prefixAgree_physicalPhase {boundary : ℕ} {state other : PhysicalState}
    (hagree : PrefixAgree boundary state other) (vertex : ℕ)
    (hv : vertex / 2 ≤ boundary) :
    physicalPhase state vertex = physicalPhase other vertex := by
  simp only [physicalPhase, hagree _ hv]

theorem prefixAgree_infiniteAligned {boundary front : ℕ}
    {state other : PhysicalState} (hagree : PrefixAgree boundary state other)
    (hf : front + 1 ≤ boundary) :
    infiniteAligned front (physicalPhase state) ↔ infiniteAligned front (physicalPhase other) := by
  unfold infiniteAligned
  apply forall_congr'
  intro role
  have he := mask_endpoints_near front front (Or.inl rfl) role
  rw [prefixAgree_physicalPhase hagree _ (he.1.1.trans hf),
      prefixAgree_physicalPhase hagree _ (he.2.1.trans hf)]

theorem goodAt_front_eq_of_prefix {boundary n m : ℕ}
    {state other : PhysicalState} (hs : GoodAt n state) (ht : GoodAt m other)
    (hn : n ≤ boundary) (hagree : PrefixAgree boundary state other) : n = m := by
  have he := prefixAgree_physicalField hagree (3 * n) (by simpa using hn)
  rw [hs.1, ht.1] at he
  by_contra hnm
  exact taskBaseNat_ne_succ n (by simpa [comparisonField_rung, hnm] using he)

theorem graphicalProcess_goodAt_anchor
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hclocks : GoodClocks duration sample) (initial : PhysicalState)
    (initialFront boundary slabs : ℕ) (hinitial : GoodAt initialFront initial)
    (hinitbound : initialFront ≤ boundary)
    (hbarrier : BarrierUpTo sample slabs boundary)
    (time : ℝ) (htime : time ≤ (slabs : ℝ) * duration)
    (front : ℕ)
    (hanchor : GoodAt front
      (finiteEvaluation squareLocalRule duration sample initial boundary slabs time)) :
    GoodAt front (graphicalProcess squareLocalRule duration sample initial time) := by
  have hlarge : ∀ columns, boundary ≤ columns → GoodAt front
      (finiteEvaluation squareLocalRule duration sample initial columns slabs time) := by
    intro columns hcolumns
    obtain ⟨next, hnext, _, hnextbound⟩ := finiteEvaluation_goodAt
      duration sample initial columns slabs initialFront boundary
      hbarrier hinitial hinitbound time
    have hprefix := finiteEvaluation_barrier squareLocalRule duration sample hclocks.2.1
      initial columns slabs boundary hcolumns hbarrier time
    have hsame := goodAt_front_eq_of_prefix hnext hanchor hnextbound hprefix
    simpa only [hsame] using hnext
  constructor
  · funext edge
    obtain ⟨columns, hcolumns, hb⟩ := hclocks.2.2 slabs (max boundary (edge / 3))
    have he := graphicalProcess_eq_finite squareLocalRule duration hduration sample hclocks
      initial columns slabs (edge / 3) (by omega) hb time htime
    calc
      physicalField (graphicalProcess squareLocalRule duration sample initial time) edge =
          physicalField (finiteEvaluation squareLocalRule duration sample initial columns slabs time) edge := by
        simp only [physicalField, physicalBit, he]
      _ = comparisonField front edge := congrFun (hlarge columns (by omega)).1 edge
  · obtain ⟨columns, hcolumns, hb⟩ := hclocks.2.2 slabs (max boundary (front + 1))
    have hprefix : PrefixAgree (front + 1)
        (graphicalProcess squareLocalRule duration sample initial time)
        (finiteEvaluation squareLocalRule duration sample initial columns slabs time) := by
      intro coordinate hcoordinate
      exact graphicalProcess_eq_finite squareLocalRule duration hduration sample hclocks
        initial columns slabs coordinate (by omega) hb time htime
    intro ha
    exact (hlarge columns (by omega)).2
      ((prefixAgree_infiniteAligned (front := front) hprefix le_rfl).mp ha)

theorem graphicalProcess_field_eq_anchor
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hclocks : GoodClocks duration sample) (initial : PhysicalState)
    (initialFront boundary slabs : ℕ) (hinitial : GoodAt initialFront initial)
    (hinitbound : initialFront ≤ boundary)
    (hbarrier : BarrierUpTo sample slabs boundary)
    (time : ℝ) (htime : time ≤ (slabs : ℝ) * duration) :
    physicalField (graphicalProcess squareLocalRule duration sample initial time) =
      physicalField (finiteEvaluation squareLocalRule duration sample initial boundary slabs time) := by
  obtain ⟨front, hanchor, _, _⟩ := finiteEvaluation_goodAt
    duration sample initial boundary slabs initialFront boundary
    hbarrier hinitial hinitbound time
  have hglobal := graphicalProcess_goodAt_anchor duration hduration sample hclocks
    initial initialFront boundary slabs hinitial hinitbound hbarrier time htime front hanchor
  exact hglobal.1.trans hanchor.1.symm

theorem graphicalProcess_front_bounded
    (duration : ℝ≥0) (hduration : 0 < duration) (sample : Sample)
    (hclocks : GoodClocks duration sample) (initial : PhysicalState)
    (initialFront : ℕ) (hinitial : GoodAt initialFront initial) (T : ℝ) :
    ∃ boundary slabs : ℕ, initialFront ≤ boundary ∧ T ≤ (slabs : ℝ) * duration ∧
      BarrierUpTo sample slabs boundary ∧
      ∀ time, time ≤ T → ∃ front, initialFront ≤ front ∧ front ≤ boundary ∧
        GoodAt front (graphicalProcess squareLocalRule duration sample initial time) := by
  let slabs := horizonSlabs duration T
  have hT : T ≤ (slabs : ℝ) * duration := (horizonSlabs_cover duration hduration T).le
  obtain ⟨boundary, hb, hbarrier⟩ := hclocks.2.2 slabs initialFront
  refine ⟨boundary, slabs, hb, hT, hbarrier, ?_⟩
  intro time ht
  obtain ⟨front, ha, hlow, hupp⟩ := finiteEvaluation_goodAt duration sample initial
    boundary slabs initialFront boundary hbarrier hinitial hb time
  exact ⟨front, hlow, hupp, graphicalProcess_goodAt_anchor duration hduration sample hclocks
    initial initialFront boundary slabs hinitial hb hbarrier time (ht.trans hT) front ha⟩

/-- All-time one-front sharp-good closure, with an actual finite front bound
on every bounded window. No terminal task budget is used in this process. -/
theorem infiniteFront_sharpGood_invariant (initial : PhysicalState) (initialFront : ℕ)
    (hinitial : GoodAt initialFront initial) :
    ∀ᵐ sample ∂clockMeasure columnClockRate clockSlabWidth,
      ∀ T : ℝ, ∃ boundary, ∀ time, time ≤ T → ∃ front,
        initialFront ≤ front ∧ front ≤ boundary ∧ GoodAt front (infinitePhysicalProcess sample initial time) := by
  filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive] with sample hc
  intro T
  obtain ⟨boundary, slabs, _, _, _, hg⟩ := graphicalProcess_front_bounded clockSlabWidth
    clockSlabWidth_positive sample hc initial initialFront hinitial T
  exact ⟨boundary, hg⟩

/-- A single finite actual ring-time certificate controls the entire coupling
field throughout each bounded horizon, not merely any one coordinate. -/
theorem infiniteFront_finiteWrites (initial : PhysicalState) (initialFront : ℕ)
    (hinitial : GoodAt initialFront initial) :
    ∀ᵐ sample ∂clockMeasure columnClockRate clockSlabWidth,
      ∀ T : ℝ, ∃ (boundary slabs : ℕ) (times : Finset ℝ),
        BarrierUpTo sample slabs boundary ∧
        (∀ time, time ≤ T → physicalField (infinitePhysicalProcess sample initial time) =
          physicalField (finiteEvaluation squareLocalRule clockSlabWidth sample initial boundary slabs time)) ∧
        (∀ time, time ≤ T → ∃ front, front ≤ boundary ∧ GoodAt front (infinitePhysicalProcess sample initial time)) ∧
        (∀ s t, s ≤ t → t ≤ T → (∀ u ∈ times, ¬ (s < u ∧ u ≤ t)) →
          physicalField (infinitePhysicalProcess sample initial s) =
            physicalField (infinitePhysicalProcess sample initial t)) := by
  filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive] with sample hc
  intro T
  obtain ⟨boundary, slabs, hb, hT, hbarrier, hg⟩ := graphicalProcess_front_bounded clockSlabWidth
    clockSlabWidth_positive sample hc initial initialFront hinitial T
  let indices := chronologicalIndices clockSlabWidth sample boundary slabs
  let times : Finset ℝ := (indices.map (fun i => eventTime clockSlabWidth sample i.1 i.2)).toFinset
  have hanchor (time : ℝ) (ht : time ≤ T) : physicalField (infinitePhysicalProcess sample initial time) =
      physicalField (finiteEvaluation squareLocalRule clockSlabWidth sample initial boundary slabs time) :=
    graphicalProcess_field_eq_anchor clockSlabWidth clockSlabWidth_positive sample hc initial
      initialFront boundary slabs hinitial hb hbarrier time (ht.trans hT)
  refine ⟨boundary, slabs, times, hbarrier, hanchor, ?_, ?_⟩
  · intro time ht
    obtain ⟨front, _, hfront, hgood⟩ := hg time ht
    exact ⟨front, hfront, hgood⟩
  · intro s t hst ht hquiet
    rw [hanchor s (hst.trans ht), hanchor t ht]
    have hfilter : indices.filter (fun i => eventTime clockSlabWidth sample i.1 i.2 ≤ s) =
        indices.filter (fun i => eventTime clockSlabWidth sample i.1 i.2 ≤ t) := by
      apply List.filter_congr
      intro i hi
      have hm : eventTime clockSlabWidth sample i.1 i.2 ∈ times := by
        simp only [times, List.mem_toFinset, List.mem_map]
        exact ⟨i, hi, rfl⟩
      apply decide_eq_decide.mpr
      constructor
      · exact fun hs => hs.trans hst
      · intro hit
        by_contra his
        exact hquiet _ hm ⟨lt_of_not_ge his, hit⟩
    unfold finiteEvaluation
    rw [hfilter]

theorem rawAddressRate_bounds (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hgood : GadgetSharpGood (finiteGeometry m hm) state) (hactive : ¬ state.history.Terminal)
    (address : RawAddress m) : rateLower ≤ rawAddressRate m hm state address ∧
      rawAddressRate m hm state address ≤ rateUpper := by
  let bits : Fin (3 * m + 1) → Bool := fun e => decide (comparisonField state.history.count e.val = b)
  have hbits : (fun e : Fin (3 * m + 1) => binaryLevel (bits e)) =
      (fun e => comparisonField state.history.count e.val) := by
    funext e
    rcases comparisonField_binary state.history.count e.val with h | h <;>
      simp [bits, h, binaryLevel, b_gt_a.ne, b_gt_a.ne']
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase
      (rawAddressPhase m state address) := indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _
  obtain ⟨site, _, _, hother⟩ := hmove
  have hmove' : CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase
      (rawAddressPhase m state address) := indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _
  have hb := (finiteBinary_rawRate_eq_and_bounds (finiteGeometry m hm) bits hmove' site hother).2
  change rateLower ≤ rawProposalRate m hm state (rawAddressPhase m state address) ∧
    rawProposalRate m hm state (rawAddressPhase m state address) ≤ rateUpper
  rw [rawProposalRate, if_neg hactive, finiteAdapted_preCoupling_eq m hm state hgood.1, ← hbits]
  exact hb

def finiteProposalIntensity (m : ℕ) : ℝ≥0 :=
  ⟨CountableMarkedLocalClocks.FiniteAddressThinning.proposalIntensity (RawAddress m) rateUpper,
    (CountableMarkedLocalClocks.FiniteAddressThinning.proposalIntensity_positive
      (A := RawAddress m) rateUpper rateUpper_positive).le⟩

theorem finiteProposalIntensity_positive (m : ℕ) : 0 < finiteProposalIntensity m :=
  CountableMarkedLocalClocks.FiniteAddressThinning.proposalIntensity_positive
    (A := RawAddress m) rateUpper rateUpper_positive

def finiteProposalMarkLaw (m : ℕ) : Measure (RawAddress m × ℝ) :=
  FiniteAddressThinning.law (RawAddress m)

instance finiteProposalMarkLaw_probability (m : ℕ) : IsProbabilityMeasure (finiteProposalMarkLaw m) := by
  unfold finiteProposalMarkLaw
  infer_instance

def rawAcceptedMarks (m : ℕ) (hm : 0 < m) (state : RawState m) : Set (RawAddress m × ℝ) :=
  FiniteAddressThinning.accepted (rawAddressRate m hm state) rateUpper

def rawMarkDestination (m : ℕ) (hm : 0 < m) (state : RawState m) :
    (RawAddress m × ℝ) → RawState m :=
  FiniteAddressThinning.destination (rawAddressDestination m hm state)

/-- The operational accepted block has the original raw jump row, an independent
unit exponential seed, and the entire unused proposal stream as a fresh factor. -/
theorem finiteRaw_active_block_law (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hgood : GadgetSharpGood (finiteGeometry m hm) state) (hactive : ¬ state.history.Terminal) :
    let P := iidLaw ((expMeasure (finiteProposalIntensity m : ℝ)).prod (finiteProposalMarkLaw m))
    P.map (fun sample =>
      (FirstAccepted.normalize ((squareRateSystem m hm).exitIntensity state)
        (FirstAccepted.output (rawAcceptedMarks m hm state) (rawMarkDestination m hm state) sample),
       iidDrop (FirstAccepted.index (rawAcceptedMarks m hm state) sample + 1) sample)) =
      (((squareRateSystem m hm).jumpRow state).toMeasure.prod (expMeasure 1)).prod P := by
  let r := rawAddressRate m hm state
  let d := rawAddressDestination m hm state
  have hr0 : ∀ a, 0 ≤ r a := fun a => (rateLower_positive.le.trans
    (rawAddressRate_bounds m hm state hgood hactive a).1)
  have hr1 : ∀ a, r a ≤ rateUpper := fun a => (rawAddressRate_bounds m hm state hgood hactive a).2
  have hpush : ∀ next, FiniteAddressThinning.pushed r d next = (squareRateSystem m hm).rate state next :=
    fun next => (rawPushedRate_eq_address_sum m hm state next).symm
  obtain ⟨q, hq1, hqmass, hscale, _, hpos⟩ :=
    FiniteAddressThinning.rateSystem_mark_data (squareRateSystem m hm) state hactive
      r rateUpper rateUpper_positive hr0 hr1 d hpush
  exact FirstAccepted.one_block (finiteProposalIntensity m) q (finiteProposalIntensity_positive m) hq1
    ((squareRateSystem m hm).exitIntensity state)
    ((squareRateSystem m hm).exitIntensity_positive hactive) hscale
    (finiteProposalMarkLaw m) (rawAcceptedMarks m hm state)
    (FiniteAddressThinning.measurable_accepted r rateUpper) hpos hqmass
    (rawMarkDestination m hm state) (FiniteAddressThinning.measurable_destination d)
    ((squareRateSystem m hm).jumpRow state).toMeasure
    (ENNReal.ofReal ((squareRateSystem m hm).exitIntensity state / finiteProposalIntensity m))
    (FiniteAddressThinning.rateSystem_mark_factor (squareRateSystem m hm) state hactive
      r rateUpper rateUpper_positive hr0 hr1 d hpush)

abbrev FiniteRawStream (m : ℕ) := FirstAccepted.Stream (RawAddress m × ℝ)

def finiteRawProposalLaw (m : ℕ) : Measure (FiniteRawStream m) :=
  iidLaw ((expMeasure (finiteProposalIntensity m : ℝ)).prod (finiteProposalMarkLaw m))

instance finiteRawProposalLaw_probability (m : ℕ) : IsProbabilityMeasure (finiteRawProposalLaw m) := by
  letI : IsProbabilityMeasure (expMeasure (finiteProposalIntensity m : ℝ)) :=
    isProbabilityMeasure_expMeasure (finiteProposalIntensity_positive m)
  unfold finiteRawProposalLaw
  infer_instance

def finiteRawConsume (m : ℕ) (hm : 0 < m) (z : RawState m × FiniteRawStream m) :
    (RawState m × ℝ) × FiniteRawStream m :=
  if z.1.history.Terminal then
    ((z.1, (finiteProposalIntensity m : ℝ) * (z.2 0).1), iidDrop 1 z.2)
  else
    (FirstAccepted.normalize ((squareRateSystem m hm).exitIntensity z.1)
      (FirstAccepted.output (rawAcceptedMarks m hm z.1) (rawMarkDestination m hm z.1) z.2),
     iidDrop (FirstAccepted.index (rawAcceptedMarks m hm z.1) z.2 + 1) z.2)

theorem measurable_finiteRawConsume (m : ℕ) (hm : 0 < m) : Measurable (finiteRawConsume m hm) := by
  apply measurable_from_prod_countable_right
  intro state
  by_cases ht : state.history.Terminal
  · simpa only [finiteRawConsume, if_pos ht] using
      (measurable_const.prodMk (measurable_const.mul (measurable_pi_apply 0).fst)).prodMk
        (measurable_iidDrop (A := ℝ × (RawAddress m × ℝ)) 1)
  · have ha := FiniteAddressThinning.measurable_accepted (rawAddressRate m hm state) rateUpper
    have hd := FiniteAddressThinning.measurable_destination (rawAddressDestination m hm state)
    have ho := (FirstAccepted.measurable_normalize ((squareRateSystem m hm).exitIntensity state)).comp
      (FirstAccepted.measurable_output (rawAcceptedMarks m hm state) ha (rawMarkDestination m hm state) hd)
    have htail := measurable_iidDrop_random (FirstAccepted.measurable_index (rawAcceptedMarks m hm state) ha)
    simpa only [finiteRawConsume, if_neg ht, Function.comp_def] using ho.prodMk htail

theorem finiteRawConsume_good (m : ℕ) (hm : 0 < m) (state : RawState m) (sample : FiniteRawStream m)
    (hg : GadgetSharpGood (finiteGeometry m hm) state) :
    GadgetSharpGood (finiteGeometry m hm) (finiteRawConsume m hm (state,sample)).1.1 := by
  by_cases ht : state.history.Terminal
  · simpa only [finiteRawConsume, if_pos ht] using hg
  · simp only [finiteRawConsume, if_neg ht, FirstAccepted.normalize, FirstAccepted.output,
      rawMarkDestination, FiniteAddressThinning.destination, rawAddressDestination]
    exact gadgetSharpGood_advance_move (finiteGeometry m hm) (by norm_num) hg
      (indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _)

theorem finiteRawConsume_block_law (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) state) :
    (finiteRawProposalLaw m).map (fun sample => finiteRawConsume m hm (state,sample)) =
      (((squareRateSystem m hm).jumpRow state).toMeasure.prod (expMeasure 1)).prod (finiteRawProposalLaw m) := by
  by_cases ht : state.history.Terminal
  · have hr := (squareRateSystem m hm).jumpRow_stopped ht
    rw [hr, PMF.toMeasure_pure]
    simpa only [finiteRawProposalLaw, finiteRawConsume, if_pos ht] using
      stopped_block_law (finiteProposalIntensity m : ℝ) (finiteProposalIntensity_positive m)
        (finiteProposalMarkLaw m) state
  · simpa only [finiteRawProposalLaw, finiteRawConsume, if_neg ht] using
      finiteRaw_active_block_law m hm state hg ht

def finiteRawAcceptedSequence (m : ℕ) (hm : 0 < m) (initial : RawState m) :=
  FiniteConsumption.sequence (finiteRawConsume m hm) initial

theorem finiteRawAcceptedSequence_law (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) :
    (finiteRawProposalLaw m).map (finiteRawAcceptedSequence m hm initial) =
      seededJumpMeasure (squareRateSystem m hm) initial :=
  FiniteConsumption.sequence_law (finiteRawProposalLaw m) (squareRateSystem m hm)
    (finiteRawConsume m hm) (measurable_finiteRawConsume m hm)
    (GadgetSharpGood (finiteGeometry m hm)) initial hg (finiteRawConsume_good m hm) (finiteRawConsume_block_law m hm)

/-! ## Literal proposal replay and accepted-block compression -/

def finiteRawProposalStep (m : ℕ) (hm : 0 < m) (state : RawState m)
    (mark : RawAddress m × ℝ) : RawState m :=
  if state.history.Terminal then state else
    if mark ∈ rawAcceptedMarks m hm state then rawMarkDestination m hm state mark else state

def finiteRawProposalFold (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) : ℕ → RawState m
  | 0 => initial
  | n+1 => finiteRawProposalStep m hm (finiteRawProposalFold m hm initial sample n) (sample n).2

def finiteRawProposalProcess (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (time : ℝ) : RawState m :=
  finiteRawProposalFold m hm initial sample
    (InfiniteClockedMarkovProcess.elapsedCount (fun k => (sample k).1) time)

def finiteRawConsumeCount (m : ℕ) (hm : 0 < m) (state : RawState m)
    (sample : FiniteRawStream m) : ℕ :=
  if state.history.Terminal then 1 else FirstAccepted.index (rawAcceptedMarks m hm state) sample + 1

def finiteRawBlockState (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ) : RawState m :=
  terminalState (FiniteConsumption.historyStream (finiteRawConsume m hm) initial n sample).1.1

def finiteRawBlockTail (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ) : FiniteRawStream m :=
  (FiniteConsumption.historyStream (finiteRawConsume m hm) initial n sample).2

def finiteRawConsumedOffset (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) : ℕ → ℕ
  | 0 => 0
  | n+1 => finiteRawConsumedOffset m hm initial sample n +
      finiteRawConsumeCount m hm (finiteRawBlockState m hm initial sample n)
        (finiteRawBlockTail m hm initial sample n)

theorem finiteRawProposalFold_stopped (m : ℕ) (hm : 0 < m) (state : RawState m)
    (sample : FiniteRawStream m) (ht : state.history.Terminal) (n : ℕ) :
    finiteRawProposalFold m hm state sample n = state := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [finiteRawProposalFold, ih, finiteRawProposalStep, if_pos ht]

theorem finiteRawProposalFold_rejected (m : ℕ) (hm : 0 < m) (state : RawState m)
    (sample : FiniteRawStream m) (ht : ¬ state.history.Terminal) (n : ℕ)
    (hr : ∀ k, k < n → (sample k).2 ∉ rawAcceptedMarks m hm state) :
    finiteRawProposalFold m hm state sample n = state := by
  revert hr
  induction n with
  | zero => intro hr; rfl
  | succ n ih =>
    intro hr
    rw [finiteRawProposalFold, ih (fun k hk => hr k (by omega))]
    simp only [finiteRawProposalStep, if_neg ht, if_neg (hr n (by omega))]

theorem finiteRawProposalFold_add (m : ℕ) (hm : 0 < m) (state : RawState m)
    (sample : FiniteRawStream m) (n k : ℕ) :
    finiteRawProposalFold m hm state sample (n+k) =
      finiteRawProposalFold m hm (finiteRawProposalFold m hm state sample n) (iidDrop n sample) k := by
  induction k with
  | zero => simp only [Nat.add_zero, finiteRawProposalFold]
  | succ k ih =>
    rw [Nat.add_succ, finiteRawProposalFold, ih, finiteRawProposalFold]
    congr 1
    simp only [iidDrop, Nat.add_comm]

theorem finiteRawProposalFold_beforeConsume (m : ℕ) (hm : 0 < m) (state : RawState m)
    (sample : FiniteRawStream m) (k : ℕ) (hk : k < finiteRawConsumeCount m hm state sample) :
    finiteRawProposalFold m hm state sample k = state := by
  by_cases ht : state.history.Terminal
  · exact finiteRawProposalFold_stopped m hm state sample ht k
  · apply finiteRawProposalFold_rejected m hm state sample ht k
    intro j hj ha
    have hji : j < FirstAccepted.index (rawAcceptedMarks m hm state) sample := by
      simp only [finiteRawConsumeCount, if_neg ht] at hk
      omega
    exact Nat.find_min (FirstAccepted.searchExists (rawAcceptedMarks m hm state) sample) hji (Or.inl ha)

theorem finiteRawProposalFold_consume (m : ℕ) (hm : 0 < m) (state : RawState m)
    (sample : FiniteRawStream m)
    (hs : ¬ state.history.Terminal → ∃ k, (sample k).2 ∈ rawAcceptedMarks m hm state) :
    finiteRawProposalFold m hm state sample (finiteRawConsumeCount m hm state sample) =
      (finiteRawConsume m hm (state,sample)).1.1 := by
  by_cases ht : state.history.Terminal
  · simp only [finiteRawConsumeCount, if_pos ht, finiteRawConsume]
    exact finiteRawProposalFold_stopped m hm state sample ht 1
  · have hx := FirstAccepted.index_spec (rawAcceptedMarks m hm state) sample (hs ht)
    rw [finiteRawConsumeCount, if_neg ht, finiteRawProposalFold,
      finiteRawProposalFold_rejected m hm state sample ht _ hx.2]
    simp only [finiteRawProposalStep, if_neg ht, if_pos hx.1, finiteRawConsume,
      FirstAccepted.normalize, FirstAccepted.output]

theorem finiteRawBlockState_succ (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ) :
    finiteRawBlockState m hm initial sample (n+1) =
      (finiteRawConsume m hm (finiteRawBlockState m hm initial sample n,
        finiteRawBlockTail m hm initial sample n)).1.1 := by
  simp only [finiteRawBlockState, finiteRawBlockTail, FiniteConsumption.historyStream,
    FiniteConsumption.historyStep, FiniteConsumption.extendHistory, terminalState_snocPath]

theorem finiteRawBlockTail_succ (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ) :
    finiteRawBlockTail m hm initial sample (n+1) =
      iidDrop (finiteRawConsumeCount m hm (finiteRawBlockState m hm initial sample n)
        (finiteRawBlockTail m hm initial sample n)) (finiteRawBlockTail m hm initial sample n) := by
  change (finiteRawConsume m hm (finiteRawBlockState m hm initial sample n,
    finiteRawBlockTail m hm initial sample n)).2 = _
  by_cases ht : (finiteRawBlockState m hm initial sample n).history.Terminal
  · simp only [finiteRawConsume, finiteRawConsumeCount, if_pos ht]
  · simp only [finiteRawConsume, finiteRawConsumeCount, if_neg ht]

theorem iidDrop_add {A : Type*} (a b : ℕ) (sample : ℕ → A) :
    iidDrop b (iidDrop a sample) = iidDrop (a+b) sample := by
  funext k
  simp only [iidDrop]
  congr 1
  omega

theorem finiteRawBlockTail_eq (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ) :
    finiteRawBlockTail m hm initial sample n = iidDrop (finiteRawConsumedOffset m hm initial sample n) sample := by
  induction n with
  | zero => rfl
  | succ n ih =>
    let count := finiteRawConsumeCount m hm (finiteRawBlockState m hm initial sample n)
      (finiteRawBlockTail m hm initial sample n)
    calc
      _ = iidDrop count (finiteRawBlockTail m hm initial sample n) := finiteRawBlockTail_succ m hm initial sample n
      _ = iidDrop count (iidDrop (finiteRawConsumedOffset m hm initial sample n) sample) := congrArg (iidDrop count) ih
      _ = _ := iidDrop_add _ _ sample

def FiniteRawSuccess (m : ℕ) (hm : 0 < m) (sample : FiniteRawStream m) : Prop :=
  ∀ state : RawState m, GadgetSharpGood (finiteGeometry m hm) state → ¬ state.history.Terminal →
    ∀ offset, ∃ k, (iidDrop offset sample k).2 ∈ rawAcceptedMarks m hm state

theorem finiteRawProposalFold_offset (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) (sample : FiniteRawStream m)
    (hs : FiniteRawSuccess m hm sample) (n : ℕ) :
    finiteRawProposalFold m hm initial sample (finiteRawConsumedOffset m hm initial sample n) =
      finiteRawBlockState m hm initial sample n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change finiteRawProposalFold m hm initial sample
      (finiteRawConsumedOffset m hm initial sample n +
        finiteRawConsumeCount m hm (finiteRawBlockState m hm initial sample n)
          (finiteRawBlockTail m hm initial sample n)) = _
    rw [finiteRawProposalFold_add, ih, ← finiteRawBlockTail_eq]
    rw [finiteRawProposalFold_consume]
    · exact (finiteRawBlockState_succ m hm initial sample n).symm
    · intro ht
      have hgn := FiniteConsumption.historyStream_good (finiteRawConsume m hm)
        (GadgetSharpGood (finiteGeometry m hm)) initial hg (finiteRawConsume_good m hm) n sample
      rw [finiteRawBlockTail_eq]
      exact hs (finiteRawBlockState m hm initial sample n) hgn ht (finiteRawConsumedOffset m hm initial sample n)

theorem rawAcceptedMarks_positive (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) state) (ht : ¬ state.history.Terminal) :
    0 < finiteProposalMarkLaw m (rawAcceptedMarks m hm state) := by
  let r := rawAddressRate m hm state
  let d := rawAddressDestination m hm state
  have hr0 : ∀ a, 0 ≤ r a := fun a => rateLower_positive.le.trans (rawAddressRate_bounds m hm state hg ht a).1
  have hr1 : ∀ a, r a ≤ rateUpper := fun a => (rawAddressRate_bounds m hm state hg ht a).2
  have hp : ∀ next, FiniteAddressThinning.pushed r d next = (squareRateSystem m hm).rate state next :=
    fun next => (rawPushedRate_eq_address_sum m hm state next).symm
  obtain ⟨q, hq1, hqmass, hscale, hmass, hpos⟩ := FiniteAddressThinning.rateSystem_mark_data
    (squareRateSystem m hm) state ht r rateUpper rateUpper_positive hr0 hr1 d hp
  exact hpos

theorem finiteRawSuccess_ae (m : ℕ) (hm : 0 < m) :
    ∀ᵐ sample ∂finiteRawProposalLaw m, FiniteRawSuccess m hm sample := by
  letI : IsProbabilityMeasure (expMeasure (finiteProposalIntensity m : ℝ)) :=
    isProbabilityMeasure_expMeasure (NNReal.coe_pos.mpr (finiteProposalIntensity_positive m))
  change ∀ᵐ sample ∂finiteRawProposalLaw m, ∀ state : RawState m,
    GadgetSharpGood (finiteGeometry m hm) state → ¬ state.history.Terminal →
      ∀ offset, ∃ k, (iidDrop offset sample k).2 ∈ rawAcceptedMarks m hm state
  apply ae_all_iff.mpr
  intro state
  by_cases hg : GadgetSharpGood (finiteGeometry m hm) state
  · by_cases ht : state.history.Terminal
    · exact Filter.Eventually.of_forall (fun _ _ hnot => (hnot ht).elim)
    · have hever := FirstAccepted.ever_ae (expMeasure (finiteProposalIntensity m : ℝ))
        (finiteProposalMarkLaw m) (rawAcceptedMarks m hm state)
        (FiniteAddressThinning.measurable_accepted (rawAddressRate m hm state) rateUpper)
        (rawAcceptedMarks_positive m hm state hg ht)
      have hall : ∀ᵐ sample ∂finiteRawProposalLaw m, ∀ offset, ∃ k,
          (iidDrop offset sample k).2 ∈ rawAcceptedMarks m hm state := by
        apply ae_all_iff.mpr
        intro offset
        have hmap : ∀ᵐ sample ∂(finiteRawProposalLaw m).map (iidDrop offset),
            ∃ k, (sample k).2 ∈ rawAcceptedMarks m hm state := by
          rw [show (finiteRawProposalLaw m).map (iidDrop offset) = finiteRawProposalLaw m from iidLaw_map_drop _ offset]
          exact hever
        exact ae_of_ae_map (measurable_iidDrop offset).aemeasurable hmap
      exact hall.mono (fun _ h _ _ => h)
  · exact Filter.Eventually.of_forall (fun _ h => (hg h).elim)

section DirectClockIntervals
variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State]

theorem directArrival_mono (system : RateSystem State) (sample : SeededJumpSample State) :
    Monotone (physicalArrival system sample) := by
  intro i j hij
  exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.range_mono hij) (fun _ _ _ => bot_le)

theorem directCount_interval (system : RateSystem State) (sample : SeededJumpSample State)
    (time : ℝ≥0∞) (hex : ∃ n, crosses system sample time n) :
    physicalArrival system sample (elapsedCount system sample time) ≤ time ∧
      time < physicalArrival system sample (elapsedCount system sample time + 1) := by
  have hu : crosses system sample time (elapsedCount system sample time) := by
    rcases Nat.find_spec (crossingSearch_exists system sample time) with h | h
    · exact h
    · exact (h.2 hex).elim
  refine ⟨?_, hu⟩
  cases hn : elapsedCount system sample time with
  | zero => simp [physicalArrival]
  | succ k =>
    have hmin := Nat.find_min (crossingSearch_exists system sample time)
      (show k < elapsedCount system sample time by omega)
    have hnlt : ¬ time < physicalArrival system sample (k+1) := fun h => hmin (Or.inl h)
    exact le_of_not_gt hnlt

theorem directCount_eq_of_interval (system : RateSystem State) (sample : SeededJumpSample State)
    (time : ℝ≥0∞) (n : ℕ) (hl : physicalArrival system sample n ≤ time)
    (hu : time < physicalArrival system sample (n+1)) : elapsedCount system sample time = n := by
  apply le_antisymm
  · exact Nat.find_min' (crossingSearch_exists system sample time) (Or.inl hu)
  · by_contra h
    have hn : elapsedCount system sample time < n := Nat.lt_of_not_ge h
    have hx := (directCount_interval system sample time ⟨n,hu⟩).2
    exact (not_lt_of_ge hl) (hx.trans_le (directArrival_mono system sample (by omega)))

theorem direct_exists_crossing (system : RateSystem State) (sample : SeededJumpSample State)
    (hne : FinitePushedRateJumpProcessClock.Nonexplosive system sample)
    (time : ℝ≥0∞) (ht : time < ∞) : ∃ n, crosses system sample time n := by
  obtain ⟨n,hn⟩ := ((tendsto_order.mp hne).1 time ht).exists
  exact ⟨n, hn.trans_le (directArrival_mono system sample (Nat.le_succ n))⟩

theorem directArrival_finite_active (system : RateSystem State) (sample : SeededJumpSample State)
    (n : ℕ) (hn : physicalArrival system sample n < ∞) : ∀ k, k < n → ¬ system.stopped (sample.1 k) := by
  intro k hk ht
  have hle : physicalHolding system sample k ≤ physicalArrival system sample n :=
    Finset.single_le_sum (fun _ _ => bot_le) (Finset.mem_range.mpr hk)
  rw [physicalHolding_stopped system sample k ht] at hle
  exact (not_le_of_gt hn) hle
end DirectClockIntervals

theorem finiteRawAcceptedSequence_seed (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ) :
    (finiteRawAcceptedSequence m hm initial sample).2 n =
      (finiteRawConsume m hm (finiteRawBlockState m hm initial sample n,
        finiteRawBlockTail m hm initial sample n)).1.2 := by
  simp only [finiteRawAcceptedSequence, FiniteConsumption.sequence, FiniteConsumption.historyStream,
    FiniteConsumption.historyStep, FiniteConsumption.extendHistory, FiniteConsumption.seedSnoc,
    Fin.lastCases_last, finiteRawBlockState, finiteRawBlockTail]

theorem finiteRaw_physicalHolding (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ)
    (ht : ¬ (finiteRawBlockState m hm initial sample n).history.Terminal) :
    physicalHolding (squareRateSystem m hm) (finiteRawAcceptedSequence m hm initial sample) n =
      ENNReal.ofReal (InfiniteClockedMarkovProcess.arrivalTime
        (fun k => (finiteRawBlockTail m hm initial sample n k).1)
        (finiteRawConsumeCount m hm (finiteRawBlockState m hm initial sample n)
          (finiteRawBlockTail m hm initial sample n))) := by
  rw [physicalHolding_active _ _ _ ht, finiteRawAcceptedSequence_seed]
  simp only [finiteRawConsume, if_neg ht, FirstAccepted.normalize, FirstAccepted.output, finiteRawConsumeCount]
  have hp : 0 < (squareRateSystem m hm).exitIntensity (finiteRawBlockState m hm initial sample n) :=
    (squareRateSystem m hm).exitIntensity_positive ht
  rw [max_eq_left (mul_nonneg hp.le (InfiniteClockedFiniteShadow.arrivalTime_nonnegative _ _))]
  congr 1
  change (squareRateSystem m hm).exitIntensity (finiteRawBlockState m hm initial sample n) * _ /
    (squareRateSystem m hm).exitIntensity (finiteRawBlockState m hm initial sample n) = _
  field_simp [ne_of_gt hp]

theorem rawArrival_add_drop (waits : ℕ → ℝ) (a b : ℕ) :
    InfiniteClockedMarkovProcess.arrivalTime waits (a+b) =
      InfiniteClockedMarkovProcess.arrivalTime waits a +
      InfiniteClockedMarkovProcess.arrivalTime (fun k => waits (k+a)) b := by
  unfold InfiniteClockedMarkovProcess.arrivalTime
  rw [Finset.sum_range_add]
  congr 1
  apply Finset.sum_congr rfl
  intro k _
  simp only [InfiniteClockedMarkovProcess.holdingTime, Nat.add_comm]

theorem finiteRaw_physicalArrival (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (n : ℕ)
    (ha : ∀ k, k < n → ¬ (finiteRawBlockState m hm initial sample k).history.Terminal) :
    physicalArrival (squareRateSystem m hm) (finiteRawAcceptedSequence m hm initial sample) n =
      ENNReal.ofReal (InfiniteClockedMarkovProcess.arrivalTime (fun k => (sample k).1)
        (finiteRawConsumedOffset m hm initial sample n)) := by
  revert ha
  induction n with
  | zero => intro ha; simp [physicalArrival, finiteRawConsumedOffset, InfiniteClockedMarkovProcess.arrivalTime]
  | succ n ih =>
    intro ha
    rw [physicalArrival_succ, ih (fun k hk => ha k (by omega)),
      finiteRaw_physicalHolding m hm initial sample n (ha n (by omega)),
      ← ENNReal.ofReal_add (InfiniteClockedFiniteShadow.arrivalTime_nonnegative _ _)
        (InfiniteClockedFiniteShadow.arrivalTime_nonnegative _ _)]
    congr 1
    change _ = InfiniteClockedMarkovProcess.arrivalTime (fun k => (sample k).1)
      (finiteRawConsumedOffset m hm initial sample n + finiteRawConsumeCount m hm
        (finiteRawBlockState m hm initial sample n) (finiteRawBlockTail m hm initial sample n))
    rw [rawArrival_add_drop]
    congr 1
    rw [finiteRawBlockTail_eq]
    rfl

theorem finiteRawProposalProcess_eq_stateAt_nonneg (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) (sample : FiniteRawStream m)
    (hs : FiniteRawSuccess m hm sample)
    (hr : InfiniteClockedMarkovProcess.Nonexplosive (fun k => (sample k).1))
    (hd : FinitePushedRateJumpProcessClock.Nonexplosive (squareRateSystem m hm)
      (finiteRawAcceptedSequence m hm initial sample)) (time : ℝ) (htime : 0 ≤ time) :
    finiteRawProposalProcess m hm initial sample time =
      stateAt (squareRateSystem m hm) (finiteRawAcceptedSequence m hm initial sample) (ENNReal.ofReal time) := by
  let system := squareRateSystem m hm
  let path := finiteRawAcceptedSequence m hm initial sample
  let jumps := FinitePushedRateJumpProcessClock.elapsedCount system path (ENNReal.ofReal time)
  let proposals := InfiniteClockedMarkovProcess.elapsedCount (fun k => (sample k).1) time
  let offset := finiteRawConsumedOffset m hm initial sample jumps
  have hdir := directCount_interval system path (ENNReal.ofReal time)
    (direct_exists_crossing system path hd (ENNReal.ofReal time) ENNReal.ofReal_lt_top)
  have ha : ∀ k, k < jumps → ¬ (finiteRawBlockState m hm initial sample k).history.Terminal :=
    directArrival_finite_active system path jumps (hdir.1.trans_lt ENNReal.ofReal_lt_top)
  have halign := finiteRaw_physicalArrival m hm initial sample jumps ha
  have hlo : InfiniteClockedMarkovProcess.arrivalTime (fun k => (sample k).1) offset ≤ time := by
    apply (ENNReal.ofReal_le_ofReal_iff htime).mp
    rw [← halign]
    exact hdir.1
  have hprop : InfiniteClockedMarkovProcess.arrivalTime (fun k => (sample k).1) proposals ≤ time ∧
      time < InfiniteClockedMarkovProcess.arrivalTime (fun k => (sample k).1) (proposals+1) :=
    (InfiniteClockedFiniteShadow.elapsedCount_eq_iff_mem_arrivalIntervalEvent hr htime proposals).mp rfl
  have hoff : offset ≤ proposals := by
    by_contra h
    have hlt : proposals+1 ≤ offset := by omega
    exact (not_lt_of_ge hlo) (hprop.2.trans_le (InfiniteClockedFiniteShadow.arrivalTime_mono _ hlt))
  change finiteRawProposalFold m hm initial sample proposals = finiteRawBlockState m hm initial sample jumps
  rw [← Nat.add_sub_of_le hoff, finiteRawProposalFold_add,
    finiteRawProposalFold_offset m hm initial hg sample hs jumps, ← finiteRawBlockTail_eq m hm initial sample jumps]
  by_cases hstop : (finiteRawBlockState m hm initial sample jumps).history.Terminal
  · exact finiteRawProposalFold_stopped m hm _ _ hstop _
  · have hanext : ∀ k, k < jumps+1 → ¬ (finiteRawBlockState m hm initial sample k).history.Terminal := by
      intro k hk
      by_cases hkj : k < jumps
      · exact ha k hkj
      · have he : k = jumps := by omega
        simpa only [he] using hstop
    have hnext : time < InfiniteClockedMarkovProcess.arrivalTime (fun k => (sample k).1)
        (finiteRawConsumedOffset m hm initial sample (jumps+1)) := by
      apply (ENNReal.ofReal_lt_ofReal_iff_of_nonneg htime).mp
      rw [← finiteRaw_physicalArrival m hm initial sample (jumps+1) hanext]
      exact hdir.2
    have hbefore : proposals < finiteRawConsumedOffset m hm initial sample (jumps+1) := by
      by_contra h
      have hle : finiteRawConsumedOffset m hm initial sample (jumps+1) ≤ proposals := by omega
      exact (not_lt_of_ge hprop.1) (hnext.trans_le (InfiniteClockedFiniteShadow.arrivalTime_mono _ hle))
    apply finiteRawProposalFold_beforeConsume
    change proposals - offset < _
    change proposals < offset + finiteRawConsumeCount m hm (finiteRawBlockState m hm initial sample jumps)
      (finiteRawBlockTail m hm initial sample jumps) at hbefore
    omega

theorem finiteRaw_stateAt_zero (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (hw : 0 < (sample 0).1) :
    stateAt (squareRateSystem m hm) (finiteRawAcceptedSequence m hm initial sample) 0 = initial := by
  let system := squareRateSystem m hm
  let path := finiteRawAcceptedSequence m hm initial sample
  have hu : (0 : ℝ≥0∞) < physicalArrival system path 1 := by
    rw [physicalArrival_succ]
    simp only [physicalArrival, Finset.range_zero, Finset.sum_empty, zero_add]
    by_cases ht : initial.history.Terminal
    · rw [physicalHolding_stopped system path 0 ht]
      exact ENNReal.zero_lt_top
    · rw [finiteRaw_physicalHolding m hm initial sample 0 ht]
      apply ENNReal.ofReal_pos.mpr
      let count := finiteRawConsumeCount m hm initial sample
      have hc : 0 < count := by simp [count, finiteRawConsumeCount, ht]
      have hfirst : 0 < InfiniteClockedMarkovProcess.holdingTime (fun k => (sample k).1) 0 := by
        simpa [InfiniteClockedMarkovProcess.holdingTime, max_eq_left hw.le] using hw
      change 0 < ∑ k ∈ Finset.range count, InfiniteClockedMarkovProcess.holdingTime (fun j => (sample j).1) k
      exact hfirst.trans_le (Finset.single_le_sum
        (fun k _ => InfiniteClockedFiniteShadow.holdingTime_nonnegative (fun j => (sample j).1) k)
        (Finset.mem_range.mpr hc))
  have he : FinitePushedRateJumpProcessClock.elapsedCount system path 0 = 0 :=
    directCount_eq_of_interval system path 0 0 (by simp [physicalArrival]) hu
  change path.1 (FinitePushedRateJumpProcessClock.elapsedCount system path 0) = initial
  rw [he]
  rfl

theorem finiteRawProposalProcess_eq_stateAt_neg (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (hw : 0 < (sample 0).1) (time : ℝ) (ht : time < 0) :
    finiteRawProposalProcess m hm initial sample time =
      stateAt (squareRateSystem m hm) (finiteRawAcceptedSequence m hm initial sample) (ENNReal.ofReal time) := by
  rw [finiteRawProposalProcess, InfiniteClockedFiniteShadow.elapsedCount_eq_zero_of_neg _ ht,
    finiteRawProposalFold, ENNReal.ofReal_of_nonpos ht.le, finiteRaw_stateAt_zero m hm initial sample hw]

theorem finiteRawProposalProcess_eq_stateAt_ae (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) :
    ∀ᵐ sample ∂finiteRawProposalLaw m, ∀ time : ℝ, finiteRawProposalProcess m hm initial sample time =
      stateAt (squareRateSystem m hm) (finiteRawAcceptedSequence m hm initial sample) (ENNReal.ofReal time) := by
  have hr := FirstAccepted.nonexplosive_ae (finiteProposalIntensity m)
    (finiteProposalIntensity_positive m) (finiteProposalMarkLaw m)
  have hd : ∀ᵐ sample ∂finiteRawProposalLaw m,
      FinitePushedRateJumpProcessClock.Nonexplosive (squareRateSystem m hm)
        (finiteRawAcceptedSequence m hm initial sample) := by
    have h := seededJump_nonexplosive_ae (squareRateSystem m hm) initial
    rw [← finiteRawAcceptedSequence_law m hm initial hg] at h
    exact ae_of_ae_map (FiniteConsumption.measurable_sequence (finiteRawConsume m hm)
      (measurable_finiteRawConsume m hm) initial).aemeasurable h
  have hp : ∀ᵐ sample ∂finiteRawProposalLaw m, 0 < (sample 0).1 := by
    have h := InfiniteClockedMarkovProcess.waitCoordinates_positive_ae (finiteProposalIntensity m : ℝ)
      (NNReal.coe_pos.mpr (finiteProposalIntensity_positive m))
    rw [← FirstAccepted.waits_law (finiteProposalIntensity m)
      (finiteProposalIntensity_positive m) (finiteProposalMarkLaw m)] at h
    have h' := ae_of_ae_map FirstAccepted.measurable_waits.aemeasurable h
    exact h'.mono (fun sample hs => hs 0)
  filter_upwards [finiteRawSuccess_ae m hm, hr, hd, hp] with sample hs hraw hdir hpos
  intro time
  by_cases ht : 0 ≤ time
  · exact finiteRawProposalProcess_eq_stateAt_nonneg m hm initial hg sample hs hraw hdir time ht
  · exact finiteRawProposalProcess_eq_stateAt_neg m hm initial sample hpos time (lt_of_not_ge ht)

def finiteRawProposalPhysicalPath (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (time : ℝ) := physicalProjection m hm (finiteRawProposalProcess m hm initial sample time)

theorem finiteRawProposalPhysicalPath_law (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) :
    (finiteRawProposalLaw m).map (finiteRawProposalPhysicalPath m hm initial) = finiteRawPhysicalPathLaw m hm initial := by
  let obs := fun path : SeededJumpSample (RawState m) => fun time : ℝ =>
    physicalProjection m hm (stateAt (squareRateSystem m hm) path (ENNReal.ofReal time))
  have hobs : Measurable obs := by
    apply measurable_pi_lambda
    intro time
    exact (measurable_of_countable (physicalProjection m hm)).comp
      (measurable_stateAt (squareRateSystem m hm) (ENNReal.ofReal time))
  have he : finiteRawProposalPhysicalPath m hm initial =ᵐ[finiteRawProposalLaw m]
      obs ∘ finiteRawAcceptedSequence m hm initial := by
    filter_upwards [finiteRawProposalProcess_eq_stateAt_ae m hm initial hg] with sample hs
    funext time
    exact congrArg (physicalProjection m hm) (hs time)
  calc
    _ = (finiteRawProposalLaw m).map (obs ∘ finiteRawAcceptedSequence m hm initial) := Measure.map_congr he
    _ = ((finiteRawProposalLaw m).map (finiteRawAcceptedSequence m hm initial)).map obs :=
      (Measure.map_map hobs (FiniteConsumption.measurable_sequence (finiteRawConsume m hm)
        (measurable_finiteRawConsume m hm) initial)).symm
    _ = finiteRawPhysicalPathLaw m hm initial := by rw [finiteRawAcceptedSequence_law m hm initial hg]; rfl

/-! ## An explicit pair of consecutive, oppositely signed physical CLR writes -/

def witnessPhase0 : InfinitePhase := fun v => if v = 0 ∨ v = 5 then 1 else 0
def witnessPhase1 : InfinitePhase := fun v => if v = 5 then 1 else 0
def witnessPhase2 : InfinitePhase := fun v => if v = 2 ∨ v = 5 then 1 else 0

theorem witnessPhase1_aligned : infiniteAligned 0 witnessPhase1 := by
  intro role
  have hp : witnessPhase1 (leftNat (3*0+role.val)) = 0 ∧ witnessPhase1 (rightNat (3*0+role.val)) = 0 := by
    fin_cases role <;> decide
  simp only [Nat.mul_zero,Nat.zero_add] at hp
  change Real.cos (_ - _) = _
  simp only [Nat.mul_zero,Nat.zero_add]
  rw [hp.1,hp.2]
  simp [taskAlignmentNat,taskEven]

theorem witnessPhase2_aligned : infiniteAligned 1 witnessPhase2 := by
  intro role
  have hp : (witnessPhase2 (leftNat (3*1+role.val)) = 0 ∧ witnessPhase2 (rightNat (3*1+role.val)) = 1) ∨
      (witnessPhase2 (leftNat (3*1+role.val)) = 1 ∧ witnessPhase2 (rightNat (3*1+role.val)) = 0) := by
    fin_cases role <;> decide
  rcases hp with ⟨hl,hr⟩ | ⟨hl,hr⟩
  all_goals simp [hl,hr,taskAlignmentNat,taskEven,cyclicPhaseValue,dyadicResolution]
  all_goals rw [show 2*Real.pi/4 = Real.pi/2 by ring, Real.cos_pi_div_two]

theorem witnessPhase0_nonaligned : ¬ infiniteAligned 0 witnessPhase0 := by
  intro h
  have he := h (0 : Fin 4)
  norm_num [witnessPhase0,leftNat,rightNat,taskAlignmentNat,taskEven,cyclicPhaseValue,dyadicResolution] at he
  rw [show 2*Real.pi/4 = Real.pi/2 by ring, Real.cos_pi_div_two] at he
  norm_num at he

theorem witnessPhase_move01 : changedPhase 0 false false witnessPhase0 = witnessPhase1 := by
  have hp : cyclicPred (dyadicResolution_positive 0) (1 : SizeParametricStarChainJointAdaptiveProcess.Phase) = 0 := by decide
  funext v
  by_cases h : v = 0
  · subst v; simp [changedPhase,witnessPhase0,witnessPhase1,hp]
  · simp [changedPhase,witnessPhase0,witnessPhase1,h,Function.update_of_ne]

theorem witnessPhase_move12 : changedPhase 1 false true witnessPhase1 = witnessPhase2 := by
  have hp : cyclicSucc (dyadicResolution_positive 0) (0 : SizeParametricStarChainJointAdaptiveProcess.Phase) = 1 := by decide
  funext v
  by_cases h : v = 2
  · subst v; simp [changedPhase,witnessPhase1,witnessPhase2,hp]
  · simp [changedPhase,witnessPhase1,witnessPhase2,h,Function.update_of_ne]

theorem actualPhysicalUpdate_encoded_write (center front : ℕ) (side forward : Bool) (phase : InfinitePhase)
    (hincident : front = center ∨ front+1 = center)
    (haligned : infiniteAligned front (changedPhase center side forward phase)) :
    actualPhysicalUpdate center side forward (encodePhysical phase (comparisonField front)) =
      encodePhysical (changedPhase center side forward phase) (comparisonField (front+1)) := by
  have hsel := (localSelected_comparison_some center front front phase
    (changedPhase center side forward phase)).mpr ⟨rfl,hincident,haligned⟩
  have hupdate : actualLocalUpdate center side forward phase (comparisonField front) =
      (changedPhase center side forward phase,comparisonField (front+1)) := by
    dsimp only [actualLocalUpdate]
    rw [hsel]
    change (_, observedMaskEuler front _ _) = _
    rw [observedMaskEuler_comparison front _ haligned]
  unfold actualPhysicalUpdate
  rw [physicalPhase_encode,physicalField_encode _ _ (comparisonField_binary front),hupdate]

def witnessState0 : PhysicalState := encodePhysical witnessPhase0 (comparisonField 0)
def witnessState1 : PhysicalState := encodePhysical witnessPhase1 (comparisonField 1)
def witnessState2 : PhysicalState := encodePhysical witnessPhase2 (comparisonField 2)

theorem witnessState0_good : GoodAt 0 witnessState0 := by
  constructor
  · exact physicalField_encode _ _ (comparisonField_binary 0)
  · change ¬ infiniteAligned 0 (physicalPhase (encodePhysical witnessPhase0 (comparisonField 0)))
    rw [physicalPhase_encode]; exact witnessPhase0_nonaligned

theorem witness_write01 : actualPhysicalUpdate 0 false false witnessState0 = witnessState1 := by
  have h := actualPhysicalUpdate_encoded_write 0 0 false false witnessPhase0 (Or.inl rfl)
    (by rw [witnessPhase_move01]; exact witnessPhase1_aligned)
  simpa only [witnessState0,witnessState1,witnessPhase_move01] using h

theorem witness_write12 : actualPhysicalUpdate 1 false true witnessState1 = witnessState2 := by
  have h := actualPhysicalUpdate_encoded_write 1 1 false true witnessPhase1 (Or.inl rfl)
    (by rw [witnessPhase_move12]; exact witnessPhase2_aligned)
  simpa only [witnessState1,witnessState2,witnessPhase_move12] using h

/-! ## Finite-boundary transport on the independently specified raw learner -/

def finiteRawPhaseLift (m : ℕ) (state : RawState m) : InfinitePhase :=
  fun vertex => if h : vertex < 2*m+2 then state.phase ⟨vertex,h⟩ else 0
def finiteRawLift (m : ℕ) (state : RawState m) : PhysicalState :=
  encodePhysical (finiteRawPhaseLift m state) (comparisonField state.history.count)
theorem finiteRawPhaseLift_restrict (m : ℕ) (state : RawState m) :
    (fun v : Fin (2*m+2) => finiteRawPhaseLift m state v.val) = state.phase := by
  funext v
  simp [finiteRawPhaseLift,v.isLt]
theorem finiteRawLift_phase (m : ℕ) (state : RawState m) :
    physicalPhase (finiteRawLift m state) = finiteRawPhaseLift m state := physicalPhase_encode _ _
theorem finiteRawLift_field (m : ℕ) (state : RawState m) :
    physicalField (finiteRawLift m state) = comparisonField state.history.count :=
  physicalField_encode _ _ (comparisonField_binary _)
theorem finiteRawLift_good (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) state) (ht : ¬ state.history.Terminal) :
    GoodAt state.history.count (finiteRawLift m state) := by
  refine ⟨finiteRawLift_field m state,?_⟩
  rw [finiteRawLift_phase]
  intro ha
  apply hg.2 ht
  have he := (finiteAligned_iff_infiniteAligned m hm (currentTask state ht) (finiteRawPhaseLift m state)).mpr ha
  rwa [finiteRawPhaseLift_restrict] at he

theorem truncatedSelected_interior (m center : ℕ) (hc : center < m)
    (before after : InfinitePhase) (field : InfiniteField) :
    truncatedSelected m center before after field = localSelected center before after field := by
  have hp : center-1 < m := by omega
  simp [truncatedSelected,localSelected,hc,hp]
theorem truncatedLocalUpdate_interior (m center : ℕ) (hc : center < m)
    (side forward : Bool) (phase : InfinitePhase) (field : InfiniteField) :
    truncatedLocalUpdate m center side forward phase field = actualLocalUpdate center side forward phase field := by
  simp only [truncatedLocalUpdate,actualLocalUpdate,truncatedSelected_interior m center hc]

theorem comparisonField_front_of_rung (n k : ℕ)
    (he : comparisonField k (3*n) = comparisonField n (3*n)) : k = n := by
  by_contra hkn
  have hnk : n ≠ k := Ne.symm hkn
  simp only [comparisonField_rung,if_neg hnk,if_pos rfl] at he
  exact taskBaseNat_ne_succ n he.symm

theorem prefixAgree_of_physical (b : ℕ) (state other : PhysicalState)
    (hp : ∀ v, v/2 ≤ b → physicalPhase state v = physicalPhase other v)
    (hf : ∀ e, e/3 ≤ b → physicalField state e = physicalField other e) : PrefixAgree b state other := by
  intro coordinate hc
  rw [← encodePhysical_projections state,← encodePhysical_projections other]
  apply ColumnState.ext
  · funext side
    apply hp
    cases side <;> simp <;> omega
  · dsimp only [encodePhysical]
    rw [hf (3*coordinate) (by simpa using hc)]
  · funext side
    dsimp only [encodePhysical]
    rw [hf (3*coordinate + if side then 2 else 1) (by cases side <;> simp <;> omega)]

def finiteColumnAddress (m center : ℕ) (hc : center ≤ m) (side forward : Bool) : RawAddress m :=
  (⟨2*center+(if side then 1 else 0),by cases side <;> simp <;> omega⟩,forward)
theorem rawAddressPhase_lift (m center : ℕ) (hc : center ≤ m) (side forward : Bool) (state : RawState m) :
    rawAddressPhase m state (finiteColumnAddress m center hc side forward) =
      fun v => changedPhase center side forward (finiteRawPhaseLift m state) v.val := by
  rw [finite_changedPhase_eq_indexed m center hc side forward,finiteRawPhaseLift_restrict]
  rfl

theorem rawAdvance_interior_lift (m : ℕ) (hm : 0 < m) (center : ℕ) (hc : center < m)
    (side forward : Bool) (state : RawState m) (hg : GadgetSharpGood (finiteGeometry m hm) state)
    (ht : ¬ state.history.Terminal) :
    let next := rawAddressDestination m hm state (finiteColumnAddress m center hc.le side forward)
    let updated := actualPhysicalUpdate center side forward (finiteRawLift m state)
    ∃ n, GoodAt n updated ∧ next.history.count = n ∧ state.history.count ≤ n ∧
      n ≤ state.history.count+1 ∧ PrefixAgree m (finiteRawLift m next) updated := by
  let next := rawAddressDestination m hm state (finiteColumnAddress m center hc.le side forward)
  let updated := actualPhysicalUpdate center side forward (finiteRawLift m state)
  have hgNext : GadgetSharpGood (finiteGeometry m hm) next :=
    gadgetSharpGood_advance_move (finiteGeometry m hm) (by norm_num) hg
      (indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _)
  obtain ⟨n,hgn,hlo,hup,hinfluence⟩ := actualPhysicalUpdate_goodAt center state.history.count side forward
    (finiteRawLift m state) (finiteRawLift_good m hm state hg ht)
  have hn : n ≤ m := by
    have ha := ExactHistory.count_lt_budget_of_not_terminal state.history ht
    omega
  have hnext : next = advance (squareLaw m hm) (policyAt (squareLaw m hm) state) state
      (fun v => changedPhase center side forward (finiteRawPhaseLift m state) v.val) := by
    dsimp only [next,rawAddressDestination]
    rw [rawAddressPhase_lift]
  have htransport := localUpdate_finiteLaw_equiv m hm center hc.le side forward state hg ht
    (finiteRawPhaseLift m state) (comparisonField state.history.count) (comparisonField_binary _)
    (finiteRawPhaseLift_restrict m state).symm (finiteAdapted_preCoupling_eq m hm state hg.1)
  dsimp only at htransport
  change ((advance (squareLaw m hm) (policyAt (squareLaw m hm) state) state
    (fun v => changedPhase center side forward (finiteRawPhaseLift m state) v.val)).phase,
    preCoupling (squareLaw m hm) (advance (squareLaw m hm) (policyAt (squareLaw m hm) state) state
    (fun v => changedPhase center side forward (finiteRawPhaseLift m state) v.val))) = _ at htransport
  rw [← hnext,truncatedLocalUpdate_interior m center hc] at htransport
  have hphysical := actualPhysicalUpdate_intertwines center side forward (finiteRawLift m state)
  rw [finiteRawLift_phase,finiteRawLift_field] at hphysical
  have hphase : next.phase = fun v => physicalPhase updated v.val := by
    have hh := congrArg Prod.fst htransport
    dsimp only at hh
    rw [hh]
    funext v
    exact (congrFun (congrArg Prod.fst hphysical) v.val).symm
  have hfield : preCoupling (squareLaw m hm) next = edgeField (finiteGeometry m hm) (fun e => physicalField updated e.val) := by
    have hh := congrArg Prod.snd htransport
    dsimp only at hh
    rw [hh]
    congr 1
    funext e
    exact (congrFun (congrArg Prod.snd hphysical) e.val).symm
  have hncount : next.history.count = n := by
    let e : Fin (3*m+1) := ⟨3*n,by omega⟩
    have he := congrArg (fun field => field ((finiteGeometry m hm).left e) ((finiteGeometry m hm).right e)) hfield
    rw [finiteAdapted_preCoupling_eq m hm next hgNext.1] at he
    simp only [edgeField_forward] at he
    rw [hgn.1] at he
    exact comparisonField_front_of_rung n next.history.count he
  refine ⟨n,hgn,hncount,hlo,hup,?_⟩
  apply prefixAgree_of_physical m
  · intro v hv
    have hvfin : v < 2*m+2 := by omega
    rw [finiteRawLift_phase]
    simp only [finiteRawPhaseLift,dif_pos hvfin]
    exact congrFun hphase ⟨v,hvfin⟩
  · intro e he
    rw [finiteRawLift_field,hncount,hgn.1]

theorem rawAdvance_right_inert (m : ℕ) (hm : 0 < m) (boundary center : ℕ)
    (hc : center ≤ m) (hright : boundary+1 < center) (side forward : Bool)
    (state : RawState m) (hg : GadgetSharpGood (finiteGeometry m hm) state)
    (ht : ¬ state.history.Terminal) (hfront : state.history.count ≤ boundary) :
    let next := rawAddressDestination m hm state (finiteColumnAddress m center hc side forward)
    next.history.count = state.history.count ∧ PrefixAgree boundary (finiteRawLift m next) (finiteRawLift m state) := by
  let nextPhase := rawAddressPhase m state (finiteColumnAddress m center hc side forward)
  let next := rawAddressDestination m hm state (finiteColumnAddress m center hc side forward)
  have hnot : ¬ infiniteAligned state.history.count (changedPhase center side forward (finiteRawPhaseLift m state)) := by
    intro ha
    apply (finiteRawLift_good m hm state hg ht).2
    rw [finiteRawLift_phase]
    exact (infiniteAligned_changedPhase_nonincident center state.history.count side forward
      (finiteRawPhaseLift m state) (by omega) (by omega)).mp ha
  have hp : policyAt (squareLaw m hm) state = some (currentTask state ht) :=
    gadgetPolicy_current (finiteGeometry m hm) (by norm_num) hg.1 ht
  have hinadmissible : ¬ (squareLaw m hm).admissible (preCoupling (squareLaw m hm) state)
      (policyAt (squareLaw m hm) state) state.phase nextPhase := by
    rw [hp]
    intro ha
    apply hnot
    apply (finiteAligned_iff_infiniteAligned m hm (currentTask state ht)
      (changedPhase center side forward (finiteRawPhaseLift m state))).mp
    rw [← rawAddressPhase_lift m center hc side forward state]
    exact ha.2.1
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase nextPhase :=
    indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _
  have hnext : next = {history := state.history,phase := nextPhase} :=
    advance_of_inadmissible (squareLaw m hm) (policyAt (squareLaw m hm) state) state nextPhase
      ht (Classical.choose_spec hmove).1.symm hinadmissible
  dsimp only [next] at hnext
  refine ⟨by rw [hnext],?_⟩
  apply prefixAgree_of_physical boundary
  · intro v hv
    have hvfin : v < 2*m+2 := by omega
    rw [finiteRawLift_phase,finiteRawLift_phase]
    simp only [finiteRawPhaseLift,dif_pos hvfin,hnext]
    change nextPhase ⟨v,hvfin⟩ = state.phase ⟨v,hvfin⟩
    have hpnext := congrFun (rawAddressPhase_lift m center hc side forward state) ⟨v,hvfin⟩
    dsimp only [nextPhase]
    rw [hpnext]
    have hne : v ≠ 2*center+(if side then 1 else 0) := by cases side <;> simp <;> omega
    rw [changedPhase,Function.update_of_ne hne]
    simp [finiteRawPhaseLift,hvfin]
  · intro e he
    rw [finiteRawLift_field,finiteRawLift_field,hnext]

theorem rawColumnRate_eq_local (m : ℕ) (hm : 0 < m) (center : ℕ) (hc : center < m)
    (side forward : Bool) (raw : RawState m) (hg : GadgetSharpGood (finiteGeometry m hm) raw)
    (ht : ¬ raw.history.Terminal) :
    rawAddressRate m hm raw (finiteColumnAddress m center hc.le side forward) =
      localAddressRate center side forward (finiteRawLift m raw) := by
  have h := localRates_finiteLaw_equiv_and_bounds m hm center hc.le side forward (finiteRawLift m raw)
  have he := h.1.trans (h.2.2.2 hc)
  calc
    _ = (gadgetRates (edgeField (finiteGeometry m hm) (fun e => comparisonField raw.history.count e.val))).rate raw.phase
        (fun v => changedPhase center side forward (finiteRawPhaseLift m raw) v.val) := by
      rw [rawAddressRate,rawProposalRate,if_neg ht,finiteAdapted_preCoupling_eq m hm raw hg.1,rawAddressPhase_lift]
    _ = _ := by simpa only [finiteRawLift_field,finiteRawLift_phase,finiteRawPhaseLift_restrict] using he

theorem finiteRawProposalStep_good (m : ℕ) (hm : 0 < m) (raw : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) raw) (z : RawAddress m × ℝ) :
    GadgetSharpGood (finiteGeometry m hm) (finiteRawProposalStep m hm raw z) := by
  unfold finiteRawProposalStep
  split_ifs
  · exact hg
  · exact gadgetSharpGood_advance_move (finiteGeometry m hm) (by norm_num) hg
      (indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _)
  · exact hg

def FiniteRawCoupled (m : ℕ) (hm : 0 < m) (boundary : ℕ) (raw : RawState m) (physical : PhysicalState) : Prop :=
  GadgetSharpGood (finiteGeometry m hm) raw ∧ raw.history.count ≤ boundary ∧
    GoodAt raw.history.count physical ∧ PrefixAgree boundary (finiteRawLift m raw) physical

theorem finiteRawCoupled_step (m : ℕ) (hm : 0 < m) (boundary center : ℕ)
    (hb : boundary < m) (hc : center ≤ m) (hq0 : center ≠ boundary) (hq1 : center ≠ boundary+1)
    (mark : Fin 4 × ℝ) (raw : RawState m) (physical : PhysicalState)
    (h : FiniteRawCoupled m hm boundary raw physical) :
    FiniteRawCoupled m hm boundary
      (finiteRawProposalStep m hm raw
        (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1),mark.2))
      (if center < boundary then markedPhysicalUpdate center mark physical else physical) := by
  obtain ⟨hg,hcount,hphys,hprefix⟩ := h
  have ht : ¬ raw.history.Terminal := by
    intro hs
    have he : raw.history.count = m := hs
    omega
  have hgstep := finiteRawProposalStep_good m hm raw hg
    (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1),mark.2)
  by_cases hleft : center < boundary
  · rw [if_pos hleft]
    have hcm : center < m := hleft.trans hb
    have hnear : ∀ q, Near center q → finiteRawLift m raw q = physical q := by
      intro q hq
      exact hprefix q (by rcases hq with ⟨hlo,hhi⟩; omega)
    have hr : rawAddressRate m hm raw (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1)) =
        localAddressRate center (labelSide mark.1) (labelForward mark.1) physical := by
      rw [rawColumnRate_eq_local m hm center hcm (labelSide mark.1) (labelForward mark.1) raw hg ht,
        localAddressRate_reads _ _ _ hnear]
    have hrlocal := localAddressRate_reads center (labelSide mark.1) (labelForward mark.1) hnear
    by_cases ha : mark.2 ≤ localAddressRate center (labelSide mark.1) (labelForward mark.1) physical / rateUpper
    · have hraw : finiteRawProposalStep m hm raw
          (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1),mark.2) =
          rawAddressDestination m hm raw (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1)) := by
        simp [finiteRawProposalStep,ht,rawAcceptedMarks,FiniteAddressThinning.accepted,hr,ha,
          rawMarkDestination,FiniteAddressThinning.destination]
      obtain ⟨n,hn,hrawcount,hlo,hup,hrawprefix⟩ := rawAdvance_interior_lift m hm center hcm
        (labelSide mark.1) (labelForward mark.1) raw hg ht
      obtain ⟨n',hn',hlo',hup',hinf⟩ := markedPhysicalUpdate_goodAt center raw.history.count mark physical hphys
      have hn'b : n' ≤ boundary := by
        by_contra hnb
        have he : raw.history.count = boundary := by omega
        have hi := hinf (by omega)
        omega
      have hcompare : PrefixAgree boundary
          (actualPhysicalUpdate center (labelSide mark.1) (labelForward mark.1) (finiteRawLift m raw))
          (markedPhysicalUpdate center mark physical) := by
        have hi := update_prefix_local squareLocalRule hleft mark hprefix
        change PrefixAgree boundary (markedPhysicalUpdate center mark (finiteRawLift m raw))
          (markedPhysicalUpdate center mark physical) at hi
        have hgate : mark.2 ≤ localAddressRate center (labelSide mark.1) (labelForward mark.1)
            (finiteRawLift m raw) / rateUpper := by rwa [hrlocal]
        simpa only [markedPhysicalUpdate,if_pos hgate] using hi
      have hnn : n' = n := goodAt_front_eq_of_prefix hn' hn hn'b (fun q hq => (hcompare q hq).symm)
      rw [hraw] at hgstep ⊢
      refine ⟨hgstep,?_,?_,?_⟩
      · rw [hrawcount,← hnn]; exact hn'b
      · rw [hrawcount,← hnn]; exact hn'
      · intro q hq
        exact (hrawprefix q (hq.trans hb.le)).trans (hcompare q hq)
    · have hraw : finiteRawProposalStep m hm raw
          (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1),mark.2) = raw := by
        simp [finiteRawProposalStep,ht,rawAcceptedMarks,FiniteAddressThinning.accepted,hr,ha]
      rw [hraw]
      simpa only [markedPhysicalUpdate,if_neg ha] using
        (show FiniteRawCoupled m hm boundary raw physical from ⟨hg,hcount,hphys,hprefix⟩)
  · rw [if_neg hleft]
    have hright : boundary+1 < center := by omega
    by_cases ha : (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1),mark.2) ∈ rawAcceptedMarks m hm raw
    · have hraw : finiteRawProposalStep m hm raw
          (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1),mark.2) =
          rawAddressDestination m hm raw (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1)) := by
        simp only [finiteRawProposalStep,if_neg ht,if_pos ha,rawMarkDestination,FiniteAddressThinning.destination]
      obtain ⟨hcnt,hpref⟩ := rawAdvance_right_inert m hm boundary center hc hright
        (labelSide mark.1) (labelForward mark.1) raw hg ht hcount
      rw [hraw] at hgstep ⊢
      refine ⟨hgstep,by rwa [hcnt],by rwa [hcnt],?_⟩
      intro q hq
      exact (hpref q hq).trans (hprefix q hq)
    · have hraw : finiteRawProposalStep m hm raw
          (finiteColumnAddress m center hc (labelSide mark.1) (labelForward mark.1),mark.2) = raw := by
        simp only [finiteRawProposalStep,if_neg ht,if_neg ha]
      rw [hraw]
      exact ⟨hg,hcount,hphys,hprefix⟩

def finiteRawColumnStep (m : ℕ) (hm : 0 < m) (raw : RawState m) (event : ℕ × (Fin 4 × ℝ)) : RawState m :=
  if hc : event.1 ≤ m then finiteRawProposalStep m hm raw
    (finiteColumnAddress m event.1 hc (labelSide event.2.1) (labelForward event.2.1),event.2.2) else raw
def finiteRawColumnReplay (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (events : List (ℕ × (Fin 4 × ℝ))) : RawState m := events.foldl (finiteRawColumnStep m hm) initial

theorem finiteRawColumnReplay_coupled (m : ℕ) (hm : 0 < m) (boundary : ℕ) (hb : boundary < m)
    (raw : RawState m) (physical : PhysicalState) (events : List (ℕ × (Fin 4 × ℝ)))
    (he : ∀ event ∈ events, event.1 ≤ m ∧ event.1 ≠ boundary ∧ event.1 ≠ boundary+1)
    (h : FiniteRawCoupled m hm boundary raw physical) :
    FiniteRawCoupled m hm boundary (finiteRawColumnReplay m hm raw events)
      (replay squareLocalRule physical (events.filter (fun e => e.1 < boundary))) := by
  induction events generalizing raw physical with
  | nil => exact h
  | cons event tail ih =>
    have hh := he event (by simp)
    have ht : ∀ e ∈ tail, e.1 ≤ m ∧ e.1 ≠ boundary ∧ e.1 ≠ boundary+1 := fun e hmem => he e (by simp [hmem])
    have hstep := finiteRawCoupled_step m hm boundary event.1 hb hh.1 hh.2.1 hh.2.2 event.2 raw physical h
    have hraw : finiteRawColumnStep m hm raw event = finiteRawProposalStep m hm raw
        (finiteColumnAddress m event.1 hh.1 (labelSide event.2.1) (labelForward event.2.1),event.2.2) := by
      simp only [finiteRawColumnStep,dif_pos hh.1]
    by_cases hl : event.1 < boundary
    · rw [if_pos hl] at hstep
      simpa [finiteRawColumnReplay,hraw,hl,replay,squareLocalRule] using ih _ _ ht hstep
    · rw [if_neg hl] at hstep
      simpa [finiteRawColumnReplay,hraw,hl,replay,squareLocalRule] using ih _ _ ht hstep

def finiteRawClockEvaluation (m : ℕ) (hm : 0 < m) (δ : ℝ≥0) (sample : Sample)
    (initial : RawState m) (slabs : ℕ) (time : ℝ) : RawState m :=
  finiteRawColumnReplay m hm initial (((chronologicalIndices δ sample (m+1) slabs).filter
    (fun i => eventTime δ sample i.1 i.2 ≤ time)).map (fun i => (i.1.1,(mark sample i.1 i.2).2)))
def finiteRawClockProcess (m : ℕ) (hm : 0 < m) (sample : Sample) (initial : RawState m) (time : ℝ) : RawState m :=
  finiteRawClockEvaluation m hm clockSlabWidth sample initial (horizonSlabs clockSlabWidth time) time

theorem finiteRawClockEvaluation_coupled (m : ℕ) (hm : 0 < m) (δ : ℝ≥0) (sample : Sample)
    (hc : GoodClocks δ sample) (boundary slabs : ℕ) (hb : boundary < m)
    (hbar : BarrierUpTo sample slabs boundary) (raw : RawState m) (physical : PhysicalState)
    (h : FiniteRawCoupled m hm boundary raw physical) (time : ℝ) :
    FiniteRawCoupled m hm boundary (finiteRawClockEvaluation m hm δ sample raw slabs time)
      (finiteEvaluation squareLocalRule δ sample physical boundary slabs time) := by
  let indices := (chronologicalIndices δ sample (m+1) slabs).filter (fun i => eventTime δ sample i.1 i.2 ≤ time)
  let events := indices.map (fun i => (i.1.1,(mark sample i.1 i.2).2))
  have he : ∀ event ∈ events, event.1 ≤ m ∧ event.1 ≠ boundary ∧ event.1 ≠ boundary+1 := by
    intro event hmem
    obtain ⟨i,hi,rfl⟩ := List.mem_map.mp hmem
    have hw := (chronologicalIndices_mem δ sample (m+1) slabs i).mp (List.mem_filter.mp hi).1
    refine ⟨by omega,?_,?_⟩
    · intro heq
      have hz : count sample i.1 = 0 := by
        have hp : i.1 = (boundary,i.1.2) := Prod.ext heq rfl
        rw [hp]
        exact (hbar i.1.2 hw.2.1).1
      omega
    · intro heq
      have hz : count sample i.1 = 0 := by
        have hp : i.1 = (boundary+1,i.1.2) := Prod.ext heq rfl
        rw [hp]
        exact (hbar i.1.2 hw.2.1).2
      omega
  have hfilter : events.filter (fun e => e.1 < boundary) =
      ((chronologicalIndices δ sample boundary slabs).filter (fun i => eventTime δ sample i.1 i.2 ≤ time)).map
        (fun i => (i.1.1,(mark sample i.1 i.2).2)) := by
    dsimp only [events,indices]
    rw [List.filter_map]
    congr 1
    rw [List.filter_filter]
    rw [← chronologicalIndices_cut δ sample hc.2.1 (m+1) slabs boundary (by omega)]
    rw [List.filter_filter]
    congr 1
    funext i
    exact Bool.and_comm _ _
  have hout := finiteRawColumnReplay_coupled m hm boundary hb raw physical events he h
  rw [hfilter] at hout
  exact hout

def finiteRawInitial (m : ℕ) (hm : 0 < m) (initial : PhysicalState) : RawState m :=
  gadgetRoot (finiteGeometry m hm) m (fun v => physicalPhase initial v.val)
theorem finiteRawInitial_good (m : ℕ) (hm : 0 < m) (initial : PhysicalState) (hi : GoodAt 0 initial) :
    GadgetSharpGood (finiteGeometry m hm) (finiteRawInitial m hm initial) := by
  apply gadgetRoot_sharpGood
  intro k hk ha
  apply hi.2
  have h := (finiteAligned_iff_infiniteAligned m hm k (physicalPhase initial)).mp ha
  simpa only [hk] using h
theorem finiteRawInitial_coupled (m : ℕ) (hm : 0 < m) (boundary : ℕ) (hb : boundary < m)
    (initial : PhysicalState) (hi : GoodAt 0 initial) : FiniteRawCoupled m hm boundary (finiteRawInitial m hm initial) initial := by
  have hc : (finiteRawInitial m hm initial).history.count = 0 := by simp [finiteRawInitial,gadgetRoot_count]
  refine ⟨finiteRawInitial_good m hm initial hi,by rw [hc]; omega,by rwa [hc],?_⟩
  apply prefixAgree_of_physical boundary
  · intro v hv
    have hvfin : v < 2*m+2 := by omega
    rw [finiteRawLift_phase]
    simp [finiteRawPhaseLift,hvfin,finiteRawInitial,gadgetRoot]
  · intro e he
    rw [finiteRawLift_field,hc,hi.1]

theorem horizonSlabs_mono (δ : ℝ≥0) : Monotone (horizonSlabs δ) := by
  intro s t hst
  unfold horizonSlabs
  exact Nat.add_le_add_right (Nat.ceil_mono (div_le_div_of_nonneg_right (max_le_max hst le_rfl) δ.2)) 1

theorem finiteRawClockProcess_window_agreement (initial : PhysicalState) (hi : GoodAt 0 initial)
    (sample : Sample) (hc : GoodClocks clockSlabWidth sample) (observed : ℕ) (T : ℝ) :
    ∃ boundary, observed ≤ boundary ∧ ∀ m (hm : 0 < m), boundary < m → ∀ time, time ≤ T →
      (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.count ≤ boundary ∧
      ¬ (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.Terminal ∧
      PrefixAgree observed (finiteRawLift m (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time))
        (infinitePhysicalProcess sample initial time) := by
  let slabs := horizonSlabs clockSlabWidth T
  obtain ⟨boundary,hobs,hbar⟩ := hc.2.2 slabs observed
  refine ⟨boundary,hobs,?_⟩
  intro m hm hbm time ht
  let small := horizonSlabs clockSlabWidth time
  have hsmall : small ≤ slabs := horizonSlabs_mono clockSlabWidth ht
  have hbarSmall : BarrierUpTo sample small boundary := by
    intro slab hs
    exact hbar slab (hs.trans_le hsmall)
  have hcoupled := finiteRawClockEvaluation_coupled m hm clockSlabWidth sample hc boundary small hbm
    hbarSmall (finiteRawInitial m hm initial) initial (finiteRawInitial_coupled m hm boundary hbm initial hi) time
  refine ⟨hcoupled.2.1,?_,?_⟩
  · intro hterminal
    have he : (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.count = m := hterminal
    have hbnd := hcoupled.2.1
    change (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.count ≤ boundary at hbnd
    omega
  · intro q hq
    have hbq : q ≤ boundary := hq.trans hobs
    exact (hcoupled.2.2.2 q hbq).trans
      (graphicalProcess_eq_finite squareLocalRule clockSlabWidth clockSlabWidth_positive sample hc initial
        boundary small q hbq hbarSmall time (horizonSlabs_cover clockSlabWidth clockSlabWidth_positive time).le).symm

theorem finiteRawClockProcess_eventually_agree (initial : PhysicalState) (hi : GoodAt 0 initial) (observed : ℕ) (T : ℝ) :
    ∀ᵐ sample ∂clockMeasure columnClockRate clockSlabWidth, ∃ boundary, observed ≤ boundary ∧
      ∀ m (hm : 0 < m), boundary < m → ∀ time, time ≤ T →
        (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.count ≤ boundary ∧
        ¬ (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.Terminal ∧
        PrefixAgree observed (finiteRawLift m (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time))
          (infinitePhysicalProcess sample initial time) := by
  filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive] with sample hc
  exact finiteRawClockProcess_window_agreement initial hi sample hc observed T

theorem measurable_finiteRawProposalStep (m : ℕ) (hm : 0 < m) :
    Measurable (fun z : RawState m × (RawAddress m × ℝ) => finiteRawProposalStep m hm z.1 z.2) := by
  apply measurable_from_prod_countable_right
  intro raw
  by_cases ht : raw.history.Terminal
  · simpa only [finiteRawProposalStep,if_pos ht] using
      (measurable_const : Measurable (fun _ : RawAddress m × ℝ => raw))
  · simp only [finiteRawProposalStep,if_neg ht]
    exact Measurable.ite (FiniteAddressThinning.measurable_accepted (rawAddressRate m hm raw) rateUpper)
      (FiniteAddressThinning.measurable_destination (rawAddressDestination m hm raw)) measurable_const
theorem measurable_finiteRawColumnStep (m : ℕ) (hm : 0 < m) (center : ℕ) :
    Measurable (fun z : RawState m × (Fin 4 × ℝ) => finiteRawColumnStep m hm z.1 (center,z.2)) := by
  by_cases hc : center ≤ m
  · let addr : Fin 4 → RawAddress m := fun label => finiteColumnAddress m center hc (labelSide label) (labelForward label)
    have ha : Measurable addr := measurable_of_countable _
    have hh := (measurable_finiteRawProposalStep m hm).comp
      (measurable_fst.prodMk ((ha.comp measurable_snd.fst).prodMk measurable_snd.snd))
    simpa only [finiteRawColumnStep,dif_pos hc,Function.comp_def,addr] using hh
  · simpa only [finiteRawColumnStep,dif_neg hc] using
      (measurable_fst : Measurable (Prod.fst : RawState m × (Fin 4 × ℝ) → RawState m))
theorem measurable_finiteRawIndexReplay (m : ℕ) (hm : 0 < m) (indices : List EventIndex) :
    Measurable (fun z : Sample × RawState m => finiteRawColumnReplay m hm z.2
      (indices.map (fun i => (i.1.1,(mark z.1 i.1 i.2).2)))) := by
  induction indices with
  | nil => exact measurable_snd
  | cons head tail ih =>
    have hmark : Measurable (fun z : Sample × RawState m => (mark z.1 head.1 head.2).2) :=
      (measurable_mark head.1 head.2).snd.comp measurable_fst
    have hstep := (measurable_finiteRawColumnStep m hm head.1.1).comp (measurable_snd.prodMk hmark)
    exact ih.comp (measurable_fst.prodMk hstep)
theorem measurable_finiteRawClockEvaluation (m : ℕ) (hm : 0 < m) (δ : ℝ≥0) (slabs : ℕ) (time : ℝ) :
    Measurable (fun z : Sample × RawState m => finiteRawClockEvaluation m hm δ z.1 z.2 slabs time) := by
  have hfilter : Measurable (fun pair : Sample × List EventIndex =>
      pair.2.filter (fun i => eventTime δ pair.1 i.1 i.2 ≤ time)) :=
    measurable_from_prod_countable_left (fun indices => measurable_timeFilter δ time indices)
  have hindices := hfilter.comp (measurable_id.prodMk (measurable_chronologicalIndices δ (m+1) slabs))
  have hreplay : Measurable (fun pair : (Sample × RawState m) × List EventIndex =>
      finiteRawColumnReplay m hm pair.1.2 (pair.2.map (fun i => (i.1.1,(mark pair.1.1 i.1 i.2).2)))) :=
    measurable_from_prod_countable_left (fun indices => measurable_finiteRawIndexReplay m hm indices)
  exact hreplay.comp (measurable_id.prodMk (hindices.comp measurable_fst))
theorem measurable_finiteRawClockProcess (m : ℕ) (hm : 0 < m) (initial : RawState m) (time : ℝ) :
    Measurable (fun sample => finiteRawClockProcess m hm sample initial time) :=
  (measurable_finiteRawClockEvaluation m hm clockSlabWidth (horizonSlabs clockSlabWidth time) time).comp
    (measurable_id.prodMk measurable_const)
theorem measurable_finiteRawClockPath (m : ℕ) (hm : 0 < m) (initial : RawState m) :
    Measurable (fun sample time => finiteRawClockProcess m hm sample initial time) :=
  measurable_pi_lambda _ (fun time => measurable_finiteRawClockProcess m hm initial time)
def finiteRawStatePathLaw (m : ℕ) (hm : 0 < m) (initial : RawState m) : Measure (ℝ → RawState m) :=
  (seededJumpMeasure (squareRateSystem m hm) initial).map
    (fun sample time => stateAt (squareRateSystem m hm) sample (ENNReal.ofReal time))
theorem finiteRawProposalProcess_law (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) :
    (finiteRawProposalLaw m).map (finiteRawProposalProcess m hm initial) = finiteRawStatePathLaw m hm initial := by
  let obs := fun path : SeededJumpSample (RawState m) => fun time : ℝ =>
    stateAt (squareRateSystem m hm) path (ENNReal.ofReal time)
  have hobs : Measurable obs := measurable_pi_lambda _ fun time =>
    measurable_stateAt (squareRateSystem m hm) (ENNReal.ofReal time)
  have he : finiteRawProposalProcess m hm initial =ᵐ[finiteRawProposalLaw m] obs ∘ finiteRawAcceptedSequence m hm initial := by
    filter_upwards [finiteRawProposalProcess_eq_stateAt_ae m hm initial hg] with sample hs
    exact funext hs
  calc
    _ = (finiteRawProposalLaw m).map (obs ∘ finiteRawAcceptedSequence m hm initial) := Measure.map_congr he
    _ = ((finiteRawProposalLaw m).map (finiteRawAcceptedSequence m hm initial)).map obs :=
      (Measure.map_map hobs (FiniteConsumption.measurable_sequence (finiteRawConsume m hm)
        (measurable_finiteRawConsume m hm) initial)).symm
    _ = finiteRawStatePathLaw m hm initial := by rw [finiteRawAcceptedSequence_law m hm initial hg]; rfl
theorem finiteRawLift_physicalProjection_coordinates (m : ℕ) (hm : 0 < m) (raw : RawState m)
    (hg : GadgetAdapted (finiteGeometry m hm) raw) :
    (∀ vertex : Fin (2*m+2),physicalPhase (finiteRawLift m raw) vertex.val=(physicalProjection m hm raw).1 vertex) ∧
    (∀ edge : Fin (3*m+1),physicalField (finiteRawLift m raw) edge.val=
      (physicalProjection m hm raw).2 (finiteLeft edge) (finiteRight edge)) := by
  constructor
  · intro vertex
    rw [finiteRawLift_phase]
    exact congrFun (finiteRawPhaseLift_restrict m raw) vertex
  · intro edge
    rw [finiteRawLift_field]
    change comparisonField raw.history.count edge.val=preCoupling (squareLaw m hm) raw (finiteLeft edge) (finiteRight edge)
    rw [finiteAdapted_preCoupling_eq m hm raw hg]
    exact (edgeField_forward (finiteGeometry m hm) (fun e => comparisonField raw.history.count e.val) edge).symm
def finiteClockAddressEquiv (m : ℕ) : (Fin (m+1) × Fin 4) ≃ RawAddress m where
  toFun z := (⟨2*z.1.val+z.2.val/2,by have := z.1.isLt; have := z.2.isLt; omega⟩,labelForward z.2)
  invFun z := (⟨z.1.val/2,by have := z.1.isLt; omega⟩,
    ⟨2*(z.1.val%2)+(if z.2 then 1 else 0),by
      have := Nat.mod_lt z.1.val (by omega : 0<2); split_ifs <;> omega⟩)
  left_inv z := by
    rcases z with ⟨c,l⟩
    apply Prod.ext
    · apply Fin.ext
      have := l.isLt
      dsimp
      omega
    · apply Fin.ext
      fin_cases l <;> simp [labelForward] <;> omega
  right_inv z := by
    rcases z with ⟨v,d⟩
    apply Prod.ext
    · apply Fin.ext
      have := Nat.mod_lt v.val (by omega : 0<2)
      cases d <;> dsimp <;> omega
    · cases d <;> simp [labelForward]
lemma finiteClockAddressEquiv_column (m : ℕ) (c : Fin (m+1)) (l : Fin 4) :
    finiteClockAddressEquiv m (c,l)=finiteColumnAddress m c.val (Nat.le_of_lt_succ c.isLt) (labelSide l) (labelForward l) := by
  apply Prod.ext
  · apply Fin.ext
    fin_cases l <;> simp [finiteClockAddressEquiv,finiteColumnAddress,labelSide]
  · rfl
def finiteRawMarkToColumn (m : ℕ) (z : RawAddress m × ℝ) : ℕ × (Fin 4 × ℝ) :=
  let p := (finiteClockAddressEquiv m).symm z.1
  (p.1.val,(p.2,z.2))
lemma measurable_finiteRawMarkToColumn (m : ℕ) : Measurable (finiteRawMarkToColumn m) :=
  ((measurable_of_countable (fun a : RawAddress m => ((finiteClockAddressEquiv m).symm a).1.val)).comp measurable_fst).prodMk
    (((measurable_of_countable (fun a : RawAddress m => ((finiteClockAddressEquiv m).symm a).2)).comp measurable_fst).prodMk measurable_snd)
lemma finiteRawMarkToColumn_law (m : ℕ) :
    (finiteProposalMarkLaw m).map (finiteRawMarkToColumn m)=columnPayloadLaw (m+1) := by
  let e := finiteClockAddressEquiv m
  let μ := ((PMF.uniformOfFintype (Fin (m+1))).toMeasure).prod
    (((PMF.uniformOfFintype (Fin 4)).toMeasure).prod (TimedFiniteWordLaw.intervalTimeLaw 1))
  let f : Fin (m+1) × (Fin 4 × ℝ) → RawAddress m × ℝ := fun z => (e (z.1,z.2.1),z.2.2)
  have hf : Measurable f := ((measurable_of_countable e).comp
    (measurable_fst.prodMk measurable_snd.fst)).prodMk measurable_snd.snd
  have hforward : μ.map f=finiteProposalMarkLaw m := uniform_address_with_thinning e (TimedFiniteWordLaw.intervalTimeLaw 1)
  rw [← hforward,Measure.map_map (measurable_finiteRawMarkToColumn m) hf]
  change μ.map (finiteRawMarkToColumn m ∘ f)=μ.map (fun z => (z.1.val,z.2))
  congr 1
  funext z
  simp [finiteRawMarkToColumn,f,e,Function.comp_def]
lemma finiteRawColumnStep_decode (m : ℕ) (hm : 0 < m) (state : RawState m) (z : RawAddress m × ℝ) :
    finiteRawColumnStep m hm state (finiteRawMarkToColumn m z)=finiteRawProposalStep m hm state z := by
  let p := (finiteClockAddressEquiv m).symm z.1
  have hc : p.1.val ≤ m := Nat.le_of_lt_succ p.1.isLt
  have ha : finiteColumnAddress m p.1.val hc (labelSide p.2) (labelForward p.2)=z.1 :=
    (finiteClockAddressEquiv_column m p.1 p.2).symm.trans ((finiteClockAddressEquiv m).apply_symm_apply z.1)
  change (if hc : p.1.val ≤ m then finiteRawProposalStep m hm state
    (finiteColumnAddress m p.1.val hc (labelSide p.2) (labelForward p.2),z.2) else state)=_
  rw [dif_pos hc,ha]
lemma finiteProposalIntensity_eq_columns (m : ℕ) : finiteProposalIntensity m=(m+1 : ℝ≥0)*columnClockRate := by
  apply Subtype.ext
  change (Fintype.card (RawAddress m) : ℝ)*rateUpper=((m+1 : ℝ≥0) : ℝ)*(4*rateUpper)
  simp only [RawAddress,Fintype.card_prod,Fintype.card_fin,Fintype.card_bool,
    Nat.cast_mul,Nat.cast_add,Nat.cast_ofNat,NNReal.coe_add,NNReal.coe_one,NNReal.coe_natCast]
  ring
lemma finiteRawClockEvaluation_eq_word (m : ℕ) (hm : 0 < m) (δ : ℝ≥0)
    (sample : Sample) (initial : RawState m) (slabs : ℕ) (time : ℝ) :
    finiteRawClockEvaluation m hm δ sample initial slabs time=
      timedWordFold (finiteRawColumnStep m hm) initial time (finiteClockMarkedWord δ sample (m+1) slabs) :=
  (timedWordFold_indicesMarkedWord (finiteRawColumnStep m hm) initial δ sample
    (chronologicalIndices δ sample (m+1) slabs) time).symm

def witnessAcceptance : ℝ := rateLower/rateUpper
theorem witnessAcceptance_bounds : 0<witnessAcceptance ∧ witnessAcceptance ≤ 1 := by
  refine ⟨div_pos rateLower_positive rateUpper_positive,?_⟩
  apply (div_le_one rateUpper_positive).2
  exact (localAddressRate_bounds 0 false false witnessState0).2.1.trans
    (localAddressRate_bounds 0 false false witnessState0).2.2
theorem markedPhysicalUpdate_low (center : ℕ) (label : Fin 4) (u : ℝ) (state : PhysicalState)
    (hu : u ≤ witnessAcceptance) :
    markedPhysicalUpdate center (label,u) state=actualPhysicalUpdate center (labelSide label) (labelForward label) state := by
  apply if_pos
  exact hu.trans (div_le_div_of_nonneg_right
    (localAddressRate_bounds center (labelSide label) (labelForward label) state).2.1 rateUpper_positive.le)
theorem witness_marked_write01 (u : ℝ) (hu : u ≤ witnessAcceptance) :
    markedPhysicalUpdate 0 (0,u) witnessState0=witnessState1 := by
  rw [markedPhysicalUpdate_low _ _ _ _ hu]
  exact witness_write01
theorem witness_marked_write12 (u : ℝ) (hu : u ≤ witnessAcceptance) :
    markedPhysicalUpdate 1 (1,u) witnessState1=witnessState2 := by
  rw [markedPhysicalUpdate_low _ _ _ _ hu]
  exact witness_write12
def firstMarkCell (timeSet : Set ℝ) (label : Fin 4) (α : ℝ) : Set CellSample :=
  ({1} : Set ℕ) ×ˢ ((fun reservoir : ℕ → CountableMarkedLocalClocks.Mark => reservoir 0) ⁻¹'
    (timeSet ×ˢ (({label} : Set (Fin 4)) ×ˢ Set.Iic α)))
def zeroMarkCell : Set CellSample := ({0} : Set ℕ) ×ˢ Set.univ
theorem measurableSet_firstMarkCell (timeSet : Set ℝ) (ht : MeasurableSet timeSet) (label : Fin 4) (α : ℝ) :
    MeasurableSet (firstMarkCell timeSet label α) :=
  (measurableSet_singleton 1).prod
    ((ht.prod ((measurableSet_singleton label).prod measurableSet_Iic)).preimage (measurable_pi_apply 0))
theorem firstMarkCell_mass (κ δ : ℝ≥0) (timeSet : Set ℝ) (ht : MeasurableSet timeSet)
    (label : Fin 4) (α : ℝ) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) :
    cellMeasure κ δ (firstMarkCell timeSet label α)=poissonMeasure (κ*δ) {1} *
      (TimedFiniteWordLaw.intervalTimeLaw δ timeSet*((4 : ℝ≥0∞)⁻¹*ENNReal.ofReal α)) := by
  rw [firstMarkCell,cellMeasure,Measure.prod_prod]
  rw [← Measure.map_apply (μ := markSequenceMeasure δ)
    (f := fun reservoir : ℕ → CountableMarkedLocalClocks.Mark => reservoir 0)
    (measurable_pi_apply 0) (ht.prod ((measurableSet_singleton label).prod measurableSet_Iic))]
  rw [markSequenceMeasure,Measure.infinitePi_map_eval,markMeasure,Measure.prod_prod,Measure.prod_prod,
    FiniteAddressThinning.unit_Iic α hα0 hα1]
  rw [labelMeasure,PMF.toMeasure_apply_singleton _ _ (measurableSet_singleton label),PMF.uniformOfFintype_apply]
  simp
def twoWriteRegions (δ : ℝ≥0) (α : ℝ) (cell : Cell) : Set CellSample :=
  if cell.1=0 then firstMarkCell (Set.Iic ((δ : ℝ)/2)) 0 α
  else if cell.1=1 then firstMarkCell (Set.Ioi ((δ : ℝ)/2)) 1 α else zeroMarkCell
def twoWriteClockEvent (δ : ℝ≥0) (α : ℝ) : Set Sample :=
  Set.pi ({(0,0),(1,0),(2,0),(3,0)} : Finset Cell) (twoWriteRegions δ α)
theorem measurableSet_twoWriteClockEvent (δ : ℝ≥0) (α : ℝ) : MeasurableSet (twoWriteClockEvent δ α) := by
  apply MeasurableSet.pi (Finset.countable_toSet _)
  intro cell _
  unfold twoWriteRegions
  split_ifs
  · exact measurableSet_firstMarkCell _ measurableSet_Iic _ _
  · exact measurableSet_firstMarkCell _ measurableSet_Ioi _ _
  · exact (measurableSet_singleton 0).prod MeasurableSet.univ
theorem twoWriteClockEvent_mass (κ δ : ℝ≥0) (α : ℝ) (hα0 : 0 ≤ α) (hα1 : α ≤ 1) :
    clockMeasure κ δ (twoWriteClockEvent δ α)=
      (poissonMeasure (κ*δ) {1})^2*(poissonMeasure (κ*δ) {0})^2*
      TimedFiniteWordLaw.intervalTimeLaw δ (Set.Iic ((δ : ℝ)/2))*
      TimedFiniteWordLaw.intervalTimeLaw δ (Set.Ioi ((δ : ℝ)/2))*
      ((4 : ℝ≥0∞)⁻¹*ENNReal.ofReal α)^2 := by
  rw [clockMeasure,twoWriteClockEvent,Measure.infinitePi_pi]
  · norm_num [Finset.prod_insert,Finset.prod_singleton,twoWriteRegions]
    rw [firstMarkCell_mass κ δ _ measurableSet_Iic _ _ hα0 hα1,
      firstMarkCell_mass κ δ _ measurableSet_Ioi _ _ hα0 hα1]
    simp only [zeroMarkCell,cellMeasure,Measure.prod_prod,measure_univ,mul_one]
    ring
  · intro cell _
    unfold twoWriteRegions
    split_ifs
    · exact measurableSet_firstMarkCell _ measurableSet_Iic _ _
    · exact measurableSet_firstMarkCell _ measurableSet_Ioi _ _
    · exact (measurableSet_singleton 0).prod MeasurableSet.univ
def witnessEvent0 : EventIndex := ((0,0),0)
def witnessEvent1 : EventIndex := ((1,0),0)
theorem witness_chronological (δ : ℝ≥0) (sample : Sample) (hc : GoodClocks δ sample)
    (h0 : count sample (0,0)=1) (h1 : count sample (1,0)=1)
    (ht : eventTime δ sample (0,0) 0 ≤ eventTime δ sample (1,0) 0) :
    chronologicalIndices δ sample 2 1=[witnessEvent0,witnessEvent1] := by
  apply List.Perm.eq_of_pairwise (le := timeLE δ sample)
  · intro i j _ _ hij hji
    exact hc.2.1 (le_antisymm hij hji)
  · exact List.pairwise_insertionSort _ _
  · simpa [witnessEvent0,witnessEvent1,timeLE] using ht
  · apply (List.perm_ext_iff_of_nodup
      ((List.perm_insertionSort _ _).symm.nodup (Finset.nodup_toList _))
      (by decide : ([witnessEvent0,witnessEvent1] : List EventIndex).Nodup)).mpr
    rintro ⟨⟨column,slab⟩,rank⟩
    change ((column,slab),rank) ∈ chronologicalIndices δ sample 2 1 ↔
      ((column,slab),rank) ∈ [witnessEvent0,witnessEvent1]
    rw [chronologicalIndices_mem]
    simp only [List.mem_cons,List.not_mem_nil,or_false]
    constructor
    · rintro ⟨hcol,hslab,hrank⟩
      have hs : slab=0 := by omega
      subst slab
      have hcol01 : column=0 ∨ column=1 := by omega
      rcases hcol01 with hz|ho
      · subst column
        rw [h0] at hrank
        have hr : rank=0 := by omega
        subst rank
        exact Or.inl rfl
      · subst column
        rw [h1] at hrank
        have hr : rank=0 := by omega
        subst rank
        exact Or.inr rfl
    · rintro (he|he)
      · cases he; simp [witnessEvent0,h0]
      · cases he; simp [witnessEvent1,h1]
theorem witness_replay_halves (δ : ℝ≥0) (sample : Sample) (hc : GoodClocks δ sample)
    (h0 : count sample (0,0)=1) (h1 : count sample (1,0)=1)
    (ht0 : (mark sample (0,0) 0).1 ≤ (δ : ℝ)/2) (ht1 : (δ : ℝ)/2<(mark sample (1,0) 0).1)
    (hl0 : (mark sample (0,0) 0).2.1=0) (hl1 : (mark sample (1,0) 0).2.1=1)
    (hu0 : (mark sample (0,0) 0).2.2 ≤ witnessAcceptance) (hu1 : (mark sample (1,0) 0).2.2 ≤ witnessAcceptance) :
    finiteEvaluation squareLocalRule δ sample witnessState0 2 1 ((δ : ℝ)/2)=witnessState1 ∧
    finiteEvaluation squareLocalRule δ sample witnessState0 2 1 δ=witnessState2 := by
  have he0 : eventTime δ sample (0,0) 0=(mark sample (0,0) 0).1 := by simp [eventTime]
  have he1 : eventTime δ sample (1,0) 0=(mark sample (1,0) 0).1 := by simp [eventTime]
  have hlist := witness_chronological δ sample hc h0 h1 (by rw [he0,he1]; exact ht0.trans ht1.le)
  have ht0D : eventTime δ sample (0,0) 0 ≤ (δ : ℝ) := by rw [he0]; exact (hc.1 (0,0) 0).2
  have ht1D : eventTime δ sample (1,0) 0 ≤ (δ : ℝ) := by rw [he1]; exact (hc.1 (1,0) 0).2
  have hm0 : (mark sample (0,0) 0).2=(0,(mark sample (0,0) 0).2.2) := Prod.ext hl0 rfl
  have hm1 : (mark sample (1,0) 0).2=(1,(mark sample (1,0) 0).2.2) := Prod.ext hl1 rfl
  constructor
  · simp only [finiteEvaluation,hlist,witnessEvent0,witnessEvent1,List.filter_cons,
      he0,he1,decide_eq_true_eq,ht0,not_le_of_gt ht1,if_true,if_false,List.filter_nil]
    change markedPhysicalUpdate 0 (mark sample (0,0) 0).2 witnessState0 = witnessState1
    rw [hm0]
    exact witness_marked_write01 _ hu0
  · simp only [finiteEvaluation,hlist,witnessEvent0,witnessEvent1,List.filter_cons,
      ht0D,ht1D,decide_true,if_true,List.filter_nil]
    change markedPhysicalUpdate 1 (mark sample (1,0) 0).2
      (markedPhysicalUpdate 0 (mark sample (0,0) 0).2 witnessState0) = witnessState2
    rw [hm0,hm1,witness_marked_write01 _ hu0,witness_marked_write12 _ hu1]
theorem twoWriteClockEvent_data (δ : ℝ≥0) (α : ℝ) (sample : Sample)
    (hs : sample ∈ twoWriteClockEvent δ α) :
    (count sample (0,0)=1 ∧ (mark sample (0,0) 0).1 ≤ (δ : ℝ)/2 ∧
      (mark sample (0,0) 0).2.1=0 ∧ (mark sample (0,0) 0).2.2 ≤ α) ∧
    (count sample (1,0)=1 ∧ (δ : ℝ)/2<(mark sample (1,0) 0).1 ∧
      (mark sample (1,0) 0).2.1=1 ∧ (mark sample (1,0) 0).2.2 ≤ α) ∧
    count sample (2,0)=0 ∧ count sample (3,0)=0 := by
  refine ⟨?_,?_,?_,?_⟩
  · simpa [twoWriteRegions,firstMarkCell,count,mark] using hs (0,0) (by simp)
  · simpa [twoWriteRegions,firstMarkCell,count,mark] using hs (1,0) (by simp)
  · simpa [twoWriteRegions,zeroMarkCell,count] using hs (2,0) (by simp)
  · simpa [twoWriteRegions,zeroMarkCell,count] using hs (3,0) (by simp)
theorem twoWriteClockEvent_positive (κ δ : ℝ≥0) (hκ : 0 < κ) (hδ : 0 < δ)
    (α : ℝ) (hα0 : 0<α) (hα1 : α ≤ 1) : 0<clockMeasure κ δ (twoWriteClockEvent δ α) := by
  have hh : (0 : ℝ≥0)<δ/2 := by positivity
  have hhδ : δ/2<δ := half_lt_self hδ
  have he : 0<TimedFiniteWordLaw.intervalTimeLaw δ (Set.Iic ((δ : ℝ)/2)) := by
    change 0<TimedFiniteWordLawProjectivity.survivorMass δ (δ/2)
    rw [TimedFiniteWordLawProjectivity.survivorMass_eq_ratio δ (δ/2) hh hhδ.le]
    exact ENNReal.mul_pos_iff.mpr ⟨ENNReal.inv_pos.mpr ENNReal.coe_ne_top,ENNReal.coe_pos.mpr hh⟩
  have hl : 0<TimedFiniteWordLaw.intervalTimeLaw δ (Set.Ioi ((δ : ℝ)/2)) := by
    change 0<TimedFiniteWordLawProjectivity.lateMass δ (δ/2)
    rw [TimedFiniteWordLawProjectivity.lateMass_eq_ratio δ (δ/2) hhδ.le hδ]
    have hr : (0 : ℝ≥0)<δ-δ/2 := tsub_pos_iff_lt.mpr hhδ
    exact ENNReal.mul_pos_iff.mpr ⟨ENNReal.inv_pos.mpr ENNReal.coe_ne_top,ENNReal.coe_pos.mpr hr⟩
  rw [twoWriteClockEvent_mass κ δ α hα0.le hα1]
  have hp0 : 0<poissonMeasure (κ*δ) {0} := by rw [poissonMeasure_singleton]; positivity
  have hp1 : 0<poissonMeasure (κ*δ) {1} := by rw [poissonMeasure_singleton]; positivity
  have hfactor : 0 < (4 : ℝ≥0∞)⁻¹ * ENNReal.ofReal α :=
    ENNReal.mul_pos_iff.mpr ⟨ENNReal.inv_pos.mpr (by norm_num),ENNReal.ofReal_pos.mpr hα0⟩
  exact ENNReal.mul_pos_iff.mpr ⟨ENNReal.mul_pos_iff.mpr ⟨ENNReal.mul_pos_iff.mpr
    ⟨ENNReal.mul_pos_iff.mpr ⟨ENNReal.pow_pos hp1 2,ENNReal.pow_pos hp0 2⟩,he⟩,hl⟩,
    ENNReal.pow_pos hfactor 2⟩
theorem witness_infinite_fields (δ : ℝ≥0) (hδ : 0 < δ) (sample : Sample)
    (hc : GoodClocks δ sample) (hs : sample ∈ twoWriteClockEvent δ witnessAcceptance) :
    physicalField (graphicalProcess squareLocalRule δ sample witnessState0 ((δ : ℝ)/2))=comparisonField 1 ∧
    physicalField (graphicalProcess squareLocalRule δ sample witnessState0 δ)=comparisonField 2 := by
  obtain ⟨h0,h1,h2,h3⟩ := twoWriteClockEvent_data δ witnessAcceptance sample hs
  have hbar : BarrierUpTo sample 1 2 := by
    intro slab hslab
    have hz : slab=0 := by omega
    subst slab
    exact ⟨h2,h3⟩
  have hr := witness_replay_halves δ sample hc h0.1 h1.1 h0.2.1 h1.2.1 h0.2.2.1 h1.2.2.1 h0.2.2.2 h1.2.2.2
  constructor
  · rw [graphicalProcess_field_eq_anchor δ hδ sample hc witnessState0 0 2 1 witnessState0_good (by omega) hbar _ (by simp),hr.1]
    exact physicalField_encode _ _ (comparisonField_binary 1)
  · rw [graphicalProcess_field_eq_anchor δ hδ sample hc witnessState0 0 2 1 witnessState0_good (by omega) hbar _ (by simp),hr.2]
    exact physicalField_encode _ _ (comparisonField_binary 2)
theorem witness_infinite_phases (δ : ℝ≥0) (hδ : 0 < δ) (sample : Sample)
    (hc : GoodClocks δ sample) (hs : sample ∈ twoWriteClockEvent δ witnessAcceptance) :
    physicalPhase (graphicalProcess squareLocalRule δ sample witnessState0 ((δ : ℝ)/2)) 0=0 ∧
    physicalPhase (graphicalProcess squareLocalRule δ sample witnessState0 δ) 2=1 := by
  obtain ⟨h0,h1,h2,h3⟩ := twoWriteClockEvent_data δ witnessAcceptance sample hs
  have hbar : BarrierUpTo sample 1 2 := by
    intro slab hslab
    have hz : slab=0 := by omega
    subst slab
    exact ⟨h2,h3⟩
  have hr := witness_replay_halves δ sample hc h0.1 h1.1 h0.2.1 h1.2.1
    h0.2.2.1 h1.2.2.1 h0.2.2.2 h1.2.2.2
  have hhalf : PrefixAgree 2 (graphicalProcess squareLocalRule δ sample witnessState0 ((δ : ℝ)/2)) witnessState1 := by
    intro q hq
    rw [graphicalProcess_eq_finite squareLocalRule δ hδ sample hc witnessState0
      2 1 q hq hbar _ (by simp),hr.1]
  have hfull : PrefixAgree 2 (graphicalProcess squareLocalRule δ sample witnessState0 δ) witnessState2 := by
    intro q hq
    rw [graphicalProcess_eq_finite squareLocalRule δ hδ sample hc witnessState0 2 1 q hq hbar _ (by simp),hr.2]
  constructor
  · calc
      _ = physicalPhase witnessState1 0 := prefixAgree_physicalPhase hhalf 0 (by decide)
      _ = 0 := by simp [witnessState1,physicalPhase_encode,witnessPhase1]
  · calc
      _ = physicalPhase witnessState2 2 := prefixAgree_physicalPhase hfull 2 (by decide)
      _ = 1 := by simp [witnessState2,physicalPhase_encode,witnessPhase2]
theorem witness_initial_phase_values : physicalPhase witnessState0 0=1 ∧ physicalPhase witnessState0 2=0 := by
  simp [witnessState0,physicalPhase_encode,witnessPhase0]
theorem measurable_physicalPhase_coordinate (vertex : ℕ) :
    Measurable (fun state : PhysicalState => physicalPhase state vertex) :=
  (measurable_of_countable (fun c : ColumnState => c.phase (decide (vertex%2=1)))).comp
    (measurable_pi_apply (vertex/2))

def twoWriteCylinder : Set (ℝ → PhysicalState) := {path |
  physicalField (path ((clockSlabWidth : ℝ)/2)) 1=b ∧
  physicalField (path ((clockSlabWidth : ℝ)/2)) 4=b ∧
  physicalField (path clockSlabWidth) 4=a ∧
  physicalPhase (path ((clockSlabWidth : ℝ)/2)) 0=0 ∧
  physicalPhase (path clockSlabWidth) 2=1}
theorem measurable_physicalField_coordinate (edge : ℕ) :
    Measurable (fun state : PhysicalState => physicalField state edge) := by
  unfold physicalField physicalBit
  split_ifs
  · exact (measurable_of_countable (fun c : ColumnState => binaryLevel c.rung)).comp (measurable_pi_apply (edge/3))
  · exact (measurable_of_countable (fun c : ColumnState =>
      binaryLevel (c.rail (decide (edge%3=2))))).comp (measurable_pi_apply (edge/3))
theorem measurableSet_twoWriteCylinder : MeasurableSet twoWriteCylinder := by
  apply MeasurableSet.inter
  · exact measurableSet_eq_fun ((measurable_physicalField_coordinate 1).comp (measurable_pi_apply _)) measurable_const
  · apply MeasurableSet.inter
    · exact measurableSet_eq_fun ((measurable_physicalField_coordinate 4).comp (measurable_pi_apply _)) measurable_const
    · apply MeasurableSet.inter
      · exact measurableSet_eq_fun ((measurable_physicalField_coordinate 4).comp (measurable_pi_apply _)) measurable_const
      · apply MeasurableSet.inter
        · exact measurableSet_eq_fun ((measurable_physicalPhase_coordinate 0).comp (measurable_pi_apply _)) measurable_const
        · exact measurableSet_eq_fun ((measurable_physicalPhase_coordinate 2).comp (measurable_pi_apply _)) measurable_const
theorem infiniteTwoWriteCylinder_positive : 0 < infinitePhysicalLaw witnessState0 twoWriteCylinder := by
  let E := twoWriteClockEvent clockSlabWidth witnessAcceptance
  have hp : 0<clockMeasure columnClockRate clockSlabWidth E :=
    twoWriteClockEvent_positive _ _ columnClockRate_positive clockSlabWidth_positive _
      witnessAcceptance_bounds.1 witnessAcceptance_bounds.2
  have he : clockMeasure columnClockRate clockSlabWidth (E ∩ {sample | GoodClocks clockSlabWidth sample})=
      clockMeasure columnClockRate clockSlabWidth E := by
    apply measure_congr
    filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive] with sample hc
    apply propext
    change (sample ∈ E ∧ GoodClocks clockSlabWidth sample) ↔ sample ∈ E
    exact and_iff_left hc
  have hm : Measurable (fun sample => infinitePhysicalProcess sample witnessState0) :=
    (measurable_graphicalProcess squareLocalRule measurable_markedPhysicalUpdate clockSlabWidth).comp
      (measurable_id.prodMk measurable_const)
  rw [infinitePhysicalLaw,Measure.map_apply hm measurableSet_twoWriteCylinder]
  apply lt_of_lt_of_le (he.symm ▸ hp)
  apply measure_mono
  rintro sample ⟨hs,hc⟩
  obtain ⟨hfirst,hsecond⟩ := witness_infinite_fields _ clockSlabWidth_positive sample hc hs
  obtain ⟨hphaseFirst,hphaseSecond⟩ := witness_infinite_phases _ clockSlabWidth_positive sample hc hs
  change physicalField (infinitePhysicalProcess sample witnessState0 ((clockSlabWidth : ℝ)/2)) 1=b ∧
    physicalField (infinitePhysicalProcess sample witnessState0 ((clockSlabWidth : ℝ)/2)) 4=b ∧
    physicalField (infinitePhysicalProcess sample witnessState0 clockSlabWidth) 4=a ∧
    physicalPhase (infinitePhysicalProcess sample witnessState0 ((clockSlabWidth : ℝ)/2)) 0=0 ∧
    physicalPhase (infinitePhysicalProcess sample witnessState0 clockSlabWidth) 2=1
  unfold infinitePhysicalProcess
  rw [hfirst,hsecond,hphaseFirst,hphaseSecond]
  norm_num [comparisonField,taskBaseNat,taskEven]

def finiteRawColumnStream (m : ℕ) (sample : FiniteRawStream m) : ℕ → ℝ × (ℕ × (Fin 4 × ℝ)) :=
  fun k => ((sample k).1,finiteRawMarkToColumn m (sample k).2)
lemma measurable_finiteRawColumnStream (m : ℕ) : Measurable (finiteRawColumnStream m) :=
  measurable_pi_lambda _ fun k => (measurable_pi_apply k).fst.prodMk
    ((measurable_finiteRawMarkToColumn m).comp (measurable_pi_apply k).snd)
lemma finiteRawColumnStream_law (m : ℕ) :
    (finiteRawProposalLaw m).map (finiteRawColumnStream m)=
      iidLaw ((expMeasure (finiteProposalIntensity m : ℝ)).prod (columnPayloadLaw (m+1))) := by
  letI : IsProbabilityMeasure (expMeasure (finiteProposalIntensity m : ℝ)) :=
    isProbabilityMeasure_expMeasure (finiteProposalIntensity_positive m)
  have hatom : ((expMeasure (finiteProposalIntensity m : ℝ)).prod (finiteProposalMarkLaw m)).map
      (Prod.map id (finiteRawMarkToColumn m))=
      (expMeasure (finiteProposalIntensity m : ℝ)).prod (columnPayloadLaw (m+1)) := by
    rw [← Measure.map_prod_map _ _ measurable_id (measurable_finiteRawMarkToColumn m),
      Measure.map_id,finiteRawMarkToColumn_law]
  unfold finiteRawProposalLaw iidLaw finiteRawColumnStream
  change (Measure.infinitePi (fun _ : ℕ =>
    (expMeasure (finiteProposalIntensity m : ℝ)).prod (finiteProposalMarkLaw m))).map
      (fun sample k => Prod.map id (finiteRawMarkToColumn m) (sample k)) = _
  rw [Measure.infinitePi_map_pi _ (fun _ => measurable_id.prodMap (measurable_finiteRawMarkToColumn m))]
  simp_rw [hatom]
lemma finiteClockMarkedWord_rawRenewal_law (m S : ℕ) [NeZero S] :
    (clockMeasure columnClockRate clockSlabWidth).map
      (fun sample => finiteClockMarkedWord clockSlabWidth sample (m+1) S)=
    (finiteRawProposalLaw m).map
      (fun sample => streamRenewalMarkedWord ((S : ℝ)*clockSlabWidth) (finiteRawColumnStream m sample)) := by
  have hr := streamRenewalMarkedWord_law (finiteProposalIntensity m)
    ((S : ℝ≥0)*clockSlabWidth) (finiteProposalIntensity_positive m) (columnPayloadLaw (m+1))
  have hm := Measure.map_map
    (measurable_streamRenewalMarkedWord (((S : ℝ≥0)*clockSlabWidth : ℝ≥0) : ℝ))
    (measurable_finiteRawColumnStream m) (μ := finiteRawProposalLaw m)
  rw [finiteRawColumnStream_law] at hm
  rw [finiteClockMarkedWord_law columnClockRate clockSlabWidth columnClockRate_positive clockSlabWidth_positive (m+1) S]
  rw [finiteProposalIntensity_eq_columns] at hr hm
  simpa only [Nat.cast_add,Nat.cast_one,NNReal.coe_mul,NNReal.coe_natCast,
    NNReal.coe_one,Function.comp_def] using hr.symm.trans hm
lemma measurable_finiteRawColumnStep_all (m : ℕ) (hm : 0 < m) :
    Measurable (Function.uncurry (finiteRawColumnStep m hm)) := by
  have h : Measurable (fun z : (RawState m × (Fin 4 × ℝ)) × ℕ =>
      finiteRawColumnStep m hm z.1.1 (z.2,z.1.2)) :=
    measurable_from_prod_countable_left (measurable_finiteRawColumnStep m hm)
  exact h.comp ((measurable_fst.prodMk measurable_snd.snd).prodMk measurable_snd.fst)
lemma finiteRawColumn_prefixFold (m : ℕ) (hm : 0 < m) (initial : RawState m) (sample : FiniteRawStream m) (n : ℕ) :
    prefixFold (finiteRawColumnStep m hm) initial (fun k => (finiteRawColumnStream m sample k).2) n=
      finiteRawProposalFold m hm initial sample n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change finiteRawColumnStep m hm
      (prefixFold (finiteRawColumnStep m hm) initial
        (fun k => (finiteRawColumnStream m sample k).2) n)
      (finiteRawMarkToColumn m (sample n).2) =
      finiteRawProposalStep m hm (finiteRawProposalFold m hm initial sample n) (sample n).2
    rw [ih]
    exact finiteRawColumnStep_decode m hm _ _
lemma finiteRawProposalProcess_eq_timedWord (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (sample : FiniteRawStream m) (hne : InfiniteClockedMarkovProcess.Nonexplosive (fun k => (sample k).1))
    (time H : ℝ) (ht : time ≤ H) :
    finiteRawProposalProcess m hm initial sample time=timedWordFold (finiteRawColumnStep m hm) initial time
      (streamRenewalMarkedWord H (finiteRawColumnStream m sample)) := by
  have hne' : InfiniteClockedMarkovProcess.Nonexplosive
      (fun k => (finiteRawColumnStream m sample k).1) := hne
  rw [timed_streamRenewalMarkedWord_eq (finiteRawColumnStep m hm) initial
    (finiteRawColumnStream m sample) hne' time H ht,finiteRawColumn_prefixFold]
  rfl
lemma measurable_finiteRawProposalFold (m : ℕ) (hm : 0 < m) (initial : RawState m) (n : ℕ) :
    Measurable (fun sample => finiteRawProposalFold m hm initial sample n) := by
  induction n with
  | zero => exact measurable_const
  | succ n ih => exact (measurable_finiteRawProposalStep m hm).comp (ih.prodMk (measurable_pi_apply n).snd)
lemma measurable_finiteRawProposalProcess (m : ℕ) (hm : 0 < m) (initial : RawState m) :
    Measurable (finiteRawProposalProcess m hm initial) := by
  apply measurable_pi_lambda
  intro time
  have hfold : Measurable (fun z : FiniteRawStream m × ℕ => finiteRawProposalFold m hm initial z.1 z.2) :=
    measurable_from_prod_countable_left (measurable_finiteRawProposalFold m hm initial)
  exact hfold.comp (measurable_id.prodMk
    ((InfiniteClockedMarkovProcess.measurable_elapsedCount time).comp FirstAccepted.measurable_waits))
theorem finiteRawClockEvaluation_horizon (m : ℕ) (hm : 0 < m) (δ : ℝ≥0) (hδ : 0 < δ)
    (sample : Sample) (hgood : GoodClocks δ sample) (initial : RawState m) (small large : ℕ)
    (hslabs : small ≤ large) (time : ℝ) (htime : time ≤ (small : ℝ)*δ) :
    finiteRawClockEvaluation m hm δ sample initial large time=finiteRawClockEvaluation m hm δ sample initial small time :=
  congrArg (fun indices : List EventIndex => finiteRawColumnReplay m hm initial
    (indices.map (fun i => (i.1.1,(mark sample i.1 i.2).2))))
    (chronologicalIndices_filter_horizon δ hδ sample hgood (m+1) small large hslabs time htime)
lemma finiteRawClockProcess_finiteQuery_law (m : ℕ) (hm : 0 < m) (initial : RawState m) (I : Finset ℝ) :
    (clockMeasure columnClockRate clockSlabWidth).map
      (fun sample => fun t : I => finiteRawClockProcess m hm sample initial t.val)=
    (finiteRawProposalLaw m).map (fun sample => fun t : I => finiteRawProposalProcess m hm initial sample t.val) := by
  let S : ℕ := I.sup (horizonSlabs clockSlabWidth)+1
  letI : NeZero S := ⟨by dsimp [S]; omega⟩
  let H : ℝ := (S : ℝ)*clockSlabWidth
  let W : Sample → WordSigma (ℝ × (ℕ × (Fin 4 × ℝ))) := fun sample => finiteClockMarkedWord clockSlabWidth sample (m+1) S
  let R : FiniteRawStream m → WordSigma (ℝ × (ℕ × (Fin 4 × ℝ))) :=
    fun sample => streamRenewalMarkedWord H (finiteRawColumnStream m sample)
  let Q : WordSigma (ℝ × (ℕ × (Fin 4 × ℝ))) → (I → RawState m) :=
    fun w t => timedWordFold (finiteRawColumnStep m hm) initial t.val w
  have hW : Measurable W := measurable_finiteClockMarkedWord clockSlabWidth (m+1) S
  have hR : Measurable R := (measurable_streamRenewalMarkedWord H).comp (measurable_finiteRawColumnStream m)
  have hQ : Measurable Q := measurable_pi_lambda _ fun t =>
    measurable_timedWordFold _ (measurable_finiteRawColumnStep_all m hm) initial t.val
  have hsmall (t : I) : horizonSlabs clockSlabWidth t.val ≤ S := (Finset.le_sup t.property).trans (Nat.le_succ _)
  have htH (t : I) : t.val ≤ H := by
    have hn : (horizonSlabs clockSlabWidth t.val : ℝ) ≤ (S : ℝ) := by exact_mod_cast hsmall t
    exact (horizonSlabs_cover clockSlabWidth clockSlabWidth_positive t.val).le.trans
      (mul_le_mul_of_nonneg_right hn clockSlabWidth.coe_nonneg)
  have hc : (fun sample => fun t : I => finiteRawClockProcess m hm sample initial t.val)
      =ᵐ[clockMeasure columnClockRate clockSlabWidth] Q ∘ W := by
    filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive] with sample hg
    funext t
    change finiteRawClockProcess m hm sample initial t.val=timedWordFold _ initial t.val (W sample)
    calc
      _ = finiteRawClockEvaluation m hm clockSlabWidth sample initial S t.val :=
        (finiteRawClockEvaluation_horizon m hm clockSlabWidth clockSlabWidth_positive sample hg initial
          (horizonSlabs clockSlabWidth t.val) S (hsmall t) t.val
          (horizonSlabs_cover clockSlabWidth clockSlabWidth_positive t.val).le).symm
      _ = _ := finiteRawClockEvaluation_eq_word m hm clockSlabWidth sample initial S t.val
  have hr : (fun sample => fun t : I => finiteRawProposalProcess m hm initial sample t.val)
      =ᵐ[finiteRawProposalLaw m] Q ∘ R := by
    filter_upwards [FirstAccepted.nonexplosive_ae (finiteProposalIntensity m)
      (finiteProposalIntensity_positive m) (finiteProposalMarkLaw m)] with sample hne
    funext t
    exact finiteRawProposalProcess_eq_timedWord m hm initial sample hne t.val H (htH t)
  have hWR : (clockMeasure columnClockRate clockSlabWidth).map W=(finiteRawProposalLaw m).map R :=
    finiteClockMarkedWord_rawRenewal_law m S
  calc
    _ = (clockMeasure columnClockRate clockSlabWidth).map (Q ∘ W) := Measure.map_congr hc
    _ = ((clockMeasure columnClockRate clockSlabWidth).map W).map Q := (Measure.map_map hQ hW).symm
    _ = ((finiteRawProposalLaw m).map R).map Q := by rw [hWR]
    _ = (finiteRawProposalLaw m).map (Q ∘ R) := Measure.map_map hQ hR
    _ = _ := (Measure.map_congr hr).symm
lemma pathLaw_eq_of_finite_queries {Ω Ξ T X : Type*} [MeasurableSpace Ω] [MeasurableSpace Ξ] [MeasurableSpace X]
    (μ : Measure Ω) (ν : Measure Ξ) [IsProbabilityMeasure μ] [IsProbabilityMeasure ν]
    (f : Ω → T → X) (g : Ξ → T → X) (hf : Measurable f) (hg : Measurable g)
    (hfinite : ∀ I : Finset T,μ.map (fun ω => fun i : I => f ω i.val)=ν.map (fun ξ => fun i : I => g ξ i.val)) :
    μ.map f=ν.map g := by
  let P : (I : Finset T) → Measure (I → X) := fun I => (ν.map g).map I.restrict
  letI : IsProbabilityMeasure (ν.map g) := Measure.isProbabilityMeasure_map hg.aemeasurable
  letI (I : Finset T) : IsProbabilityMeasure (P I) :=
    Measure.isProbabilityMeasure_map (Finset.measurable_restrict I).aemeasurable
  have hμ : IsProjectiveLimit (μ.map f) P := by
    intro I
    change (μ.map f).map I.restrict=(ν.map g).map I.restrict
    rw [Measure.map_map (Finset.measurable_restrict I) hf,Measure.map_map (Finset.measurable_restrict I) hg]
    exact hfinite I
  exact hμ.unique (fun I => rfl)
theorem finiteRawClockPath_law (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) :
    (clockMeasure columnClockRate clockSlabWidth).map (fun sample => finiteRawClockProcess m hm sample initial)=
      finiteRawStatePathLaw m hm initial := by
  calc
    _ = (finiteRawProposalLaw m).map (finiteRawProposalProcess m hm initial) :=
      pathLaw_eq_of_finite_queries _ _ _ _ (measurable_finiteRawClockPath m hm initial)
        (measurable_finiteRawProposalProcess m hm initial) (finiteRawClockProcess_finiteQuery_law m hm initial)
    _ = _ := finiteRawProposalProcess_law m hm initial hg

theorem finiteStoppedLaw_agreement (m : ℕ) (hm : 0 < m) (initial : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) initial) :
    (clockMeasure columnClockRate clockSlabWidth).map
      (fun sample time => physicalProjection m hm (finiteRawClockProcess m hm sample initial time))=
      finiteRawPhysicalPathLaw m hm initial := by
  let obs : (ℝ → RawState m) → (ℝ → GadgetPhase (2*m+2) × CLRCouplingFieldDynamics.CouplingField (2*m+2)) :=
    fun path time => physicalProjection m hm (path time)
  have hobs : Measurable obs := measurable_pi_lambda _ fun time =>
    (measurable_of_countable (physicalProjection m hm)).comp (measurable_pi_apply time)
  have hraw : Measurable (fun sample time => stateAt (squareRateSystem m hm) sample (ENNReal.ofReal time)) :=
    measurable_pi_lambda _ fun time => measurable_stateAt (squareRateSystem m hm) (ENNReal.ofReal time)
  calc
    _ = ((clockMeasure columnClockRate clockSlabWidth).map
          (fun sample time => finiteRawClockProcess m hm sample initial time)).map obs :=
      (Measure.map_map hobs (measurable_finiteRawClockPath m hm initial)).symm
    _ = (finiteRawStatePathLaw m hm initial).map obs := by rw [finiteRawClockPath_law m hm initial hg]
    _ = finiteRawPhysicalPathLaw m hm initial := by
      unfold finiteRawStatePathLaw finiteRawPhysicalPathLaw
      rw [Measure.map_map hobs hraw]
      rfl
section CylinderConvergence
variable {I : Type*} [Fintype I]
def queryPhysical (query : I → ℕ × ℝ) (path : ℝ → PhysicalState) : I → ColumnState :=
  fun i => path (query i).2 (query i).1
theorem measurable_queryPhysical (query : I → ℕ × ℝ) : Measurable (queryPhysical query) := by
  apply measurable_pi_lambda
  intro i
  exact (measurable_pi_apply (query i).1).comp (measurable_pi_apply (query i).2)
def finiteRawClockQuery (query : I → ℕ × ℝ) (initial : PhysicalState) (volume : ℕ) (sample : Sample) : I → ColumnState :=
  fun i => finiteRawLift (volume+1) (finiteRawClockProcess (volume+1) (by omega) sample
    (finiteRawInitial (volume+1) (by omega) initial) (query i).2) (query i).1
def finiteStoppedCylinderLaw (query : I → ℕ × ℝ) (initial : PhysicalState) (volume : ℕ) : Measure (I → ColumnState) :=
  (seededJumpMeasure (squareRateSystem (volume+1) (by omega))
    (finiteRawInitial (volume+1) (by omega) initial)).map (fun seed i =>
      finiteRawLift (volume+1) (stateAt (squareRateSystem (volume+1) (by omega)) seed
        (ENNReal.ofReal (query i).2)) (query i).1)
theorem measurable_finiteRawClockQuery (query : I → ℕ × ℝ) (initial : PhysicalState) (volume : ℕ) :
    Measurable (finiteRawClockQuery query initial volume) := by
  apply measurable_pi_lambda
  intro i
  exact (measurable_of_countable (fun raw : RawState (volume+1) => finiteRawLift (volume+1) raw (query i).1)).comp
    (measurable_finiteRawClockProcess (volume+1) (by omega)
      (finiteRawInitial (volume+1) (by omega) initial) (query i).2)
theorem finiteRawClockQuery_law (query : I → ℕ × ℝ) (initial : PhysicalState) (hi : GoodAt 0 initial) (volume : ℕ) :
    (clockMeasure columnClockRate clockSlabWidth).map (finiteRawClockQuery query initial volume)=
      finiteStoppedCylinderLaw query initial volume := by
  let obs : (ℝ → RawState (volume+1)) → I → ColumnState :=
    fun path i => finiteRawLift (volume+1) (path (query i).2) (query i).1
  have hobs : Measurable obs := measurable_pi_lambda _ fun i =>
    (measurable_of_countable (fun raw : RawState (volume+1) => finiteRawLift (volume+1) raw (query i).1)).comp
      (measurable_pi_apply (query i).2)
  have hraw : Measurable (fun seed time => stateAt (squareRateSystem (volume+1) (by omega)) seed (ENNReal.ofReal time)) :=
    measurable_pi_lambda _ fun time => measurable_stateAt _ _
  change (clockMeasure columnClockRate clockSlabWidth).map
    (obs ∘ (fun sample => finiteRawClockProcess (volume+1) (by omega) sample (finiteRawInitial (volume+1) (by omega) initial)))=_
  rw [← Measure.map_map hobs (measurable_finiteRawClockPath _ _ _),
    finiteRawClockPath_law _ _ _ (finiteRawInitial_good _ _ initial hi),finiteRawStatePathLaw,
    Measure.map_map hobs hraw]
  rfl
theorem finiteStoppedLaw_cylinder_convergence (initial : PhysicalState) (hi : GoodAt 0 initial)
    (query : I → ℕ × ℝ) (U : Set (I → ColumnState)) (hU : MeasurableSet U) :
    Filter.Tendsto (fun volume => finiteStoppedCylinderLaw query initial volume U) Filter.atTop
      (𝓝 (((infinitePhysicalLaw initial).map (queryPhysical query)) U)) := by
  let μ := clockMeasure columnClockRate clockSlabWidth
  let R := Finset.univ.sup (fun i => (query i).1)
  let T : ℝ := ∑ i,max (query i).2 0
  have hr (i : I) : (query i).1 ≤ R := Finset.le_sup (f := fun i => (query i).1) (Finset.mem_univ i)
  have ht (i : I) : (query i).2 ≤ T :=
    (le_max_left _ _).trans (Finset.single_le_sum (fun j _ => le_max_right (query j).2 0) (Finset.mem_univ i))
  let A := (fun sample => queryPhysical query (infinitePhysicalProcess sample initial)) ⁻¹' U
  let As := fun volume => finiteRawClockQuery query initial volume ⁻¹' U
  have hInfinity : Measurable (fun sample => queryPhysical query (infinitePhysicalProcess sample initial)) :=
    (measurable_queryPhysical query).comp
      ((measurable_graphicalProcess squareLocalRule measurable_markedPhysicalUpdate clockSlabWidth).comp
        (measurable_id.prodMk measurable_const))
  have hfinite (volume : ℕ) : Measurable (finiteRawClockQuery query initial volume) :=
    measurable_finiteRawClockQuery query initial volume
  have hlim : ∀ᵐ sample ∂μ,∀ᶠ volume in Filter.atTop,sample ∈ As volume ↔ sample ∈ A := by
    filter_upwards [finiteRawClockProcess_eventually_agree initial hi R T] with sample hs
    obtain ⟨boundary,hR,hwindow⟩ := hs
    apply Filter.eventually_atTop.mpr
    refine ⟨boundary,?_⟩
    intro volume hv
    have he : finiteRawClockQuery query initial volume sample=queryPhysical query (infinitePhysicalProcess sample initial) := by
      funext i
      exact (hwindow (volume+1) (by omega) (by omega) (query i).2 (ht i)).2.2 (query i).1 (hr i)
    change finiteRawClockQuery query initial volume sample ∈ U ↔ queryPhysical query (infinitePhysicalProcess sample initial) ∈ U
    rw [he]
  have hmeas := tendsto_measure_of_ae_tendsto_indicator_of_isFiniteMeasure Filter.atTop
    (μ := μ) (A := A) (As := As) (hU.preimage hInfinity) (fun volume => hU.preimage (hfinite volume)) hlim
  have hm (volume : ℕ) : μ (As volume)=finiteStoppedCylinderLaw query initial volume U := by
    rw [← finiteRawClockQuery_law query initial hi volume,Measure.map_apply (hfinite volume) hU]
  have htarget : μ A=((infinitePhysicalLaw initial).map (queryPhysical query)) U := by
    have hpath : Measurable (fun sample : Sample => infinitePhysicalProcess sample initial) :=
      (measurable_graphicalProcess squareLocalRule measurable_markedPhysicalUpdate clockSlabWidth).comp
        (measurable_id.prodMk measurable_const)
    rw [infinitePhysicalLaw,Measure.map_map (measurable_queryPhysical query) hpath,
      Measure.map_apply ((measurable_queryPhysical query).comp hpath) hU]
    rfl
  simpa only [hm,htarget] using hmeas
end CylinderConvergence

def CouplingFrozenAt (initial : PhysicalState) (path : ℝ → PhysicalState) : Prop :=
  ∀ time,physicalField (path time)=physicalField initial
theorem witness_initial_field_one : physicalField witnessState0 1=a := by
  rw [show witnessState0=encodePhysical witnessPhase0 (comparisonField 0) by rfl,
    physicalField_encode _ _ (comparisonField_binary 0)]
  norm_num [comparisonField,taskBaseNat,taskEven]
theorem twoWriteCylinder_not_frozen (path : ℝ → PhysicalState) (hc : path ∈ twoWriteCylinder) :
    ¬ CouplingFrozenAt witnessState0 path := by
  intro hf
  have he : physicalField (path ((clockSlabWidth : ℝ)/2)) 1=b := hc.1
  rw [hf ((clockSlabWidth : ℝ)/2),witness_initial_field_one] at he
  exact b_gt_a.ne he
theorem frozen_actuator_cannot_reproduce_writes : Disjoint twoWriteCylinder {path | CouplingFrozenAt witnessState0 path} := by
  apply Set.disjoint_left.mpr
  intro path hc hf
  exact twoWriteCylinder_not_frozen path hc hf
theorem barrier_ring_center_excluded (sample : Sample) (slabs boundary : ℕ)
    (hb : BarrierUpTo sample slabs boundary) (index : EventIndex)
    (ha : RingActive sample index) (hs : index.1.2<slabs) : index.1.1≠boundary ∧ index.1.1≠boundary+1 := by
  have h := hb index.1.2 hs
  constructor
  · intro he
    change index.2<count sample (index.1.1,index.1.2) at ha
    rw [he,h.1] at ha
    omega
  · intro he
    change index.2<count sample (index.1.1,index.1.2) at ha
    rw [he,h.2] at ha
    omega
theorem forced_barrier_connection_violates_footprint (sample : Sample) (slabs boundary n : ℕ)
    (hb : BarrierUpTo sample slabs boundary) (events : Fin n → EventIndex) (points : Fin (n+1) → ℕ)
    (ha : ∀ i,RingActive sample (events i)) (hs : ∀ i,(events i).1.2<slabs)
    (hleft : points 0 ≤ boundary) (hright : boundary<points (Fin.last n)) :
    ¬ ∀ i : Fin n,InFootprint (events i).1.1 (points i.castSucc) ∧ InFootprint (events i).1.1 (points i.succ) := by
  intro hfoot
  have hall : ∀ i : Fin (n+1),points i ≤ boundary := by
    intro i
    induction i using Fin.induction with
    | zero => exact hleft
    | succ i ih =>
      by_contra hnot
      have hx := footprint_crossing_requires_barrier_center boundary (events i).1.1
        (points i.castSucc) (points i.succ) ih (Nat.lt_of_not_ge hnot) (hfoot i).1 (hfoot i).2
      have he := barrier_ring_center_excluded sample slabs boundary hb (events i) (ha i) (hs i)
      exact hx.elim he.1 he.2
  exact (not_lt_of_ge (hall (Fin.last n))) hright
theorem finiteRaw_exit_lower (m : ℕ) (hm : 0 < m) (state : RawState m)
    (hg : GadgetSharpGood (finiteGeometry m hm) state) (ha : ¬ state.history.Terminal) :
    4*((m : ℝ)+1)*rateLower ≤ (squareRateSystem m hm).exitIntensity state := by
  have hp : ∀ next,FiniteAddressThinning.pushed (rawAddressRate m hm state) (rawAddressDestination m hm state) next=
      (squareRateSystem m hm).rate state next := fun next => (rawPushedRate_eq_address_sum m hm state next).symm
  calc
    _ = ∑ _address : RawAddress m,rateLower := by
      simp only [Finset.sum_const,Finset.card_univ,RawAddress,Fintype.card_prod,
        Fintype.card_fin,Fintype.card_bool,nsmul_eq_mul,Nat.cast_mul,Nat.cast_add,Nat.cast_ofNat]
      ring
    _ ≤ ∑ address : RawAddress m,rawAddressRate m hm state address :=
      Finset.sum_le_sum (fun address _ => (rawAddressRate_bounds m hm state hg ha address).1)
    _ = _ := FiniteAddressThinning.pushed_total_eq_exit (squareRateSystem m hm) state
      (rawAddressRate m hm state) (rawAddressDestination m hm state) hp
def prefixNoiseRate (m : ℕ) (state : PhysicalState) : ℝ :=
  ∑ column : Fin (m+1),∑ side : Bool,∑ forward : Bool,localAddressRate column.val side forward state
theorem prefixNoiseRate_lower (m : ℕ) (state : PhysicalState) :
    4*((m : ℝ)+1)*rateLower ≤ prefixNoiseRate m state := by
  calc
    _ = ∑ _column : Fin (m+1),∑ _side : Bool,∑ _forward : Bool,rateLower := by simp; ring
    _ ≤ _ := by
      apply Finset.sum_le_sum
      intro column _
      apply Finset.sum_le_sum
      intro side _
      apply Finset.sum_le_sum
      intro forward _
      exact (localAddressRate_bounds column.val side forward state).2.1
theorem prefixNoiseRate_unbounded (state : PhysicalState) (C : ℝ) : ∃ m : ℕ,C<prefixNoiseRate m state := by
  have hp : 0<4*rateLower := mul_pos (by norm_num) rateLower_positive
  obtain ⟨m,hm⟩ := exists_nat_gt (C/(4*rateLower))
  refine ⟨m,lt_of_lt_of_le ?_ (prefixNoiseRate_lower m state)⟩
  have hx : C<(m : ℝ)*(4*rateLower) := (div_lt_iff₀ hp).mp hm
  nlinarith [rateLower_positive]
theorem no_uniform_total_noise_clock (state : PhysicalState) :
    ¬ ∃ C : ℝ,∀ m : ℕ,prefixNoiseRate m state ≤ C := by
  rintro ⟨C,hC⟩
  obtain ⟨m,hm⟩ := prefixNoiseRate_unbounded state C
  exact (not_lt_of_ge (hC m)) hm

theorem twoWriteCylinder_phase_motion (path : ℝ → PhysicalState) (hp : path ∈ twoWriteCylinder) :
    physicalPhase (path ((clockSlabWidth : ℝ)/2)) 0≠physicalPhase witnessState0 0 ∧
    physicalPhase (path clockSlabWidth) 2≠physicalPhase witnessState0 2 := by
  constructor
  · rw [hp.2.2.2.1,witness_initial_phase_values.1]; decide
  · rw [hp.2.2.2.2,witness_initial_phase_values.2]; decide

def InfiniteVolumeBoundaryControls : Prop :=
  Disjoint twoWriteCylinder {path | CouplingFrozenAt witnessState0 path} ∧
  (∀ (m : ℕ) (hm : 0 < m) (state : RawState m),state.history.Terminal →
    ∀ (sample : FiniteRawStream m) (time : ℝ),finiteRawProposalProcess m hm state sample time=state) ∧
  (∀ initial : PhysicalState,GoodAt 0 initial → ∀ (observed : ℕ) (T : ℝ),
    ∀ᵐ sample ∂clockMeasure columnClockRate clockSlabWidth,∃ boundary,observed≤boundary ∧
      ∀ m (hm : 0 < m),boundary < m → ∀ time,time ≤ T →
        (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.count≤boundary ∧
        ¬ (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time).history.Terminal ∧
        PrefixAgree observed (finiteRawLift m (finiteRawClockProcess m hm sample (finiteRawInitial m hm initial) time))
          (infinitePhysicalProcess sample initial time)) ∧
  (∀ (m : ℕ) (hm : 0 < m) (state : RawState m),GadgetSharpGood (finiteGeometry m hm) state →
    ¬ state.history.Terminal → 4*((m : ℝ)+1)*rateLower≤(squareRateSystem m hm).exitIntensity state) ∧
  (∀ state : PhysicalState,¬ ∃ C : ℝ,∀ m : ℕ,prefixNoiseRate m state≤C) ∧
  (∀ (sample : Sample) (slabs boundary n : ℕ),BarrierUpTo sample slabs boundary →
    ∀ (events : Fin n → EventIndex) (points : Fin (n+1) → ℕ),
      (∀ i,RingActive sample (events i)) → (∀ i,(events i).1.2<slabs) →
      points 0≤boundary → boundary<points (Fin.last n) →
      ¬ ∀ i : Fin n,InFootprint (events i).1.1 (points i.castSucc) ∧ InFootprint (events i).1.1 (points i.succ)) ∧
  (∀ (boundary : ℕ) (events : List (ℕ × Payload)),
    (∀ event ∈ events,event.1≠boundary ∧ event.1≠boundary+1) → ∀ state : PhysicalState,
      PrefixAgree boundary (replay squareLocalRule state events)
        (replay squareLocalRule state (events.filter (fun event => event.1<boundary))))
theorem infiniteVolume_boundary_controls : InfiniteVolumeBoundaryControls := by
  refine ⟨frozen_actuator_cannot_reproduce_writes,?_,?_,?_,?_,?_,?_⟩
  · intro m hm state ht sample time
    unfold finiteRawProposalProcess
    exact finiteRawProposalFold_stopped m hm state sample ht _
  · intro initial hi observed T
    exact finiteRawClockProcess_eventually_agree initial hi observed T
  · exact finiteRaw_exit_lower
  · exact no_uniform_total_noise_clock
  · exact forced_barrier_connection_violates_footprint
  · intro boundary events hinactive state
    exact (finiteReplay_barrier_consistent squareLocalRule boundary events hinactive state).1

/-- The full marked finite-window law and arbitrary-time independent increments of the
literal count/reservoir clocks used by the physical construction. -/
def Phase51ClockLaws : Prop :=
  (∀ (C S : ℕ) [NeZero C] [NeZero S],
    (clockMeasure columnClockRate clockSlabWidth).map (actualClockWindowWord clockSlabWidth C S) =
      (poissonWordLaw (((C : ℝ≥0)*columnClockRate)*((S : ℝ≥0)*clockSlabWidth))
        ((TimedFiniteWordLaw.intervalTimeLaw ((S : ℝ≥0)*clockSlabWidth)).prod (columnPayloadLaw C))).map sortedPairedWord) ∧
  (∀ (offset C S : ℕ) [NeZero C] [NeZero S] (n : ℕ) (cut : Fin (n+2) → ℝ≥0),
    StrictMono cut → cut 0 = 0 → cut (Fin.last (n+1)) = (S : ℝ≥0)*clockSlabWidth →
      (clockMeasure columnClockRate clockSlabWidth).map
        (actualClockPartitionCounts clockSlabWidth C S n cut ∘ shiftClockSample offset) =
      familyPiLaw n (fun i : Fin (n+1) =>
        poissonMeasure ((C : ℝ≥0)*columnClockRate*(cut i.succ-cut i.castSucc))))

theorem phase51ClockLaws : Phase51ClockLaws := by
  constructor
  · intro C S _ _
    exact actualClockWindowWord_law columnClockRate clockSlabWidth
      columnClockRate_positive clockSlabWidth_positive C S
  · intro offset C S _ _ n cut hcut hzero hlast
    exact markedClock_shifted_independentIncrements columnClockRate clockSlabWidth
      columnClockRate_positive clockSlabWidth_positive offset C S n cut hcut hzero hlast

open TwoSquareLocalLearning in
def AmbientOutsideSupportControl : Prop :=
  ¬ GadgetSharpGood geometry ambientState ∧
  (5 : Fin 6) ∉ support geometry 0 ∧
  CyclicNearestNeighborMove (dyadicResolution_positive 0) ambientState.phase ambientAfter ∧
  ambientNext.history.count = 1 ∧ 0 < policyRow law ambientState ambientNext ∧
  ¬ GadgetMarked geometry ambientState ambientNext ∧
  gadgetProfile geometry 0 ambientNext.phase = gadgetProfile geometry 0 ambientState.phase

/-- One-front, q=4 square-chain graphical construction. This theorem does not claim
all-state locality, a bounded global noise clock, almost-sure completion, or a
thermodynamic credit/cost conclusion. Finite raw laws retain their original terminal stop. -/
theorem squareChain_phase51_capstone (initial : PhysicalState) (hi : GoodAt 0 initial) :
    Measurable (fun pair : (Sample × PhysicalState) × ℝ =>
      infinitePhysicalProcess pair.1.1 pair.1.2 pair.2) ∧
    IsProbabilityMeasure (infinitePhysicalLaw initial) ∧
    (∀ᵐ sample ∂clockMeasure columnClockRate clockSlabWidth,
      LocalClockSolution squareLocalRule clockSlabWidth sample initial (infinitePhysicalProcess sample initial) ∧
      Cadlag (infinitePhysicalProcess sample initial) ∧
      (∀ path : ℝ → PhysicalState, LocalClockSolution squareLocalRule clockSlabWidth sample initial path →
        path = infinitePhysicalProcess sample initial) ∧
      (∀ columns slabs : ℕ, Set.Finite {index : Cell × ℕ |
        index.1.1 < columns ∧ index.2 < CountableMarkedLocalClocks.count sample index.1 ∧
        eventTime clockSlabWidth sample index.1 index.2 ≤ (slabs : ℝ)*clockSlabWidth})) ∧
    (∀ᵐ sample ∂clockMeasure columnClockRate clockSlabWidth,
      ∀ T : ℝ, ∃ boundary, ∀ time, time ≤ T → ∃ front,
        0 ≤ front ∧ front ≤ boundary ∧ GoodAt front (infinitePhysicalProcess sample initial time)) ∧
    (∀ᵐ sample ∂clockMeasure columnClockRate clockSlabWidth,
      ∀ T : ℝ, ∃ times : Finset ℝ, ∀ s t, s ≤ t → t ≤ T →
        (∀ u ∈ times, ¬ (s < u ∧ u ≤ t)) →
        physicalField (infinitePhysicalProcess sample initial s) =
          physicalField (infinitePhysicalProcess sample initial t)) ∧
    (∀ (m : ℕ) (hm : 0 < m) (raw : RawState m), GadgetSharpGood (finiteGeometry m hm) raw →
      (clockMeasure columnClockRate clockSlabWidth).map
        (fun sample time => physicalProjection m hm (finiteRawClockProcess m hm sample raw time)) =
        finiteRawPhysicalPathLaw m hm raw) ∧
    (∀ (q : ℕ) (query : Fin q → ℕ × ℝ) (U : Set (Fin q → ColumnState)), MeasurableSet U →
      Filter.Tendsto (fun volume => finiteStoppedCylinderLaw query initial volume U) Filter.atTop
        (𝓝 (((infinitePhysicalLaw initial).map (queryPhysical query)) U))) ∧
    (GoodAt 0 witnessState0 ∧ 0 < infinitePhysicalLaw witnessState0 twoWriteCylinder) ∧
    InfiniteVolumeBoundaryControls ∧ AmbientDistantControl ∧ AmbientOutsideSupportControl ∧
    Phase51ClockLaws ∧
    (∀ (m : ℕ) (hm : 0 < m) (raw : RawState m), GadgetAdapted (finiteGeometry m hm) raw →
      (∀ vertex : Fin (2*m+2), physicalPhase (finiteRawLift m raw) vertex.val =
        (physicalProjection m hm raw).1 vertex) ∧
      (∀ edge : Fin (3*m+1), physicalField (finiteRawLift m raw) edge.val =
        (physicalProjection m hm raw).2 (finiteLeft edge) (finiteRight edge))) := by
  refine ⟨infinitePhysicalProcess_measurable,infinitePhysicalLaw_probability initial,?_,
    infiniteFront_sharpGood_invariant initial 0 hi,?_,?_,?_,
    ⟨witnessState0_good,infiniteTwoWriteCylinder_positive⟩,infiniteVolume_boundary_controls,
    ambient_locality_controls.1,ambient_locality_controls.2,phase51ClockLaws,
    finiteRawLift_physicalProjection_coordinates⟩
  · filter_upwards [goodClocks_ae columnClockRate clockSlabWidth clockSlabWidth_positive,
      markedClock_localFinite columnClockRate clockSlabWidth clockSlabWidth_positive] with sample hc hfinite
    refine ⟨graphicalProcess_isLocalClockSolution squareLocalRule clockSlabWidth clockSlabWidth_positive sample hc initial,
      graphicalProcess_cadlag squareLocalRule clockSlabWidth clockSlabWidth_positive sample hc initial,?_,hfinite⟩
    intro path hsol
    exact graphicalProcess_local_unique squareLocalRule clockSlabWidth clockSlabWidth_positive sample hc initial path hsol
  · filter_upwards [infiniteFront_finiteWrites initial 0 hi] with sample hw
    intro T
    obtain ⟨boundary,slabs,times,hbar,hanchor,hfront,hquiet⟩ := hw T
    exact ⟨times,hquiet⟩
  · intro m hm raw hg
    exact finiteStoppedLaw_agreement m hm raw hg
  · intro q query U hU
    exact finiteStoppedLaw_cylinder_convergence initial hi query U hU

def node_squareChain_phase51_capstone : Foundation.Meta.NodeMeta :=
  { decl := ``squareChain_phase51_capstone, rung := 0, kind := .proven, root := .unrooted,
    title := "COUNTABLE SQUARE-CHAIN LOCAL LEARNING: actual marked clocks, unique local physical paths and original stopped finite-law cylinder limit",
    paper := "RSCH-da622ed4f0e74fd717e3 original Phase51; one-front q=4 finite-energy square-chain infinite-volume capstone" }

def phase51Scope : String :=
  "Countable one-sided square chain, q=4 phases, binary coupling fields and the stated one-front sharp-good initial domain. The actual observed-mask CLR fold and ordered-pair finite rates are locally transported; explicit count/reservoir marked clocks give intrinsic measurable unique cadlag physical paths, full marked finite-window laws and arbitrary finite time-partition independent increments. Original finite raw terminal budgets and genuine boundary rates remain unchanged; their stopped physical laws have the proved common-clock finite-cylinder limit. A finite positive-probability cylinder contains two actual learning writes and phase motion. Global finite selection is not asserted local on arbitrary ambient states; both distant-hot and original already-aligned outside-support controls remain. No bounded global noise clock, all-state/all-topology locality, almost-sure completion, thermodynamic/export/efficiency result, architecture integration, runtime performance or rung advancement is asserted."

end
end SquareChainInfiniteVolume
end Foundation.Rung0

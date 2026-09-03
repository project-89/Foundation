/-
Phase51 authoring. The independently specified stopped finite comparison law
below is built from the unchanged Phase50 raw learner, not from the graphical
construction whose equality with it remains a separate proof obligation.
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
open scoped BigOperators ENNReal NNReal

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
    simpa only [finiteRawConsume, if_neg ht] using ho.prodMk htail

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

end
end SquareChainInfiniteVolume
end Foundation.Rung0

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
open scoped BigOperators ENNReal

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

end
end SquareChainInfiniteVolume
end Foundation.Rung0

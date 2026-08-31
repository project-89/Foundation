/-
Rung 0 -- the direct continuous-time jump skeleton for the size-parametric
star-chain process.

The sampled row used by the absorption theorem is a proposal-epoch
uniformization and therefore contains virtual self rings.  This sibling does
not rename those rings as physical jumps.  Instead it pushes the genuine
phase rates through the policy-selected `advance` map, sums collisions on the
joint carrier, and normalizes only by the resulting off-diagonal exit
intensity.  Terminal histories are stopped.
-/
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcess
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessAbsorption
import Foundation.Rung0_Substrate.InfiniteClockedMarkovProcess

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal

namespace SizeParametricStarChainJointAdaptiveProcess

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open FiniteRecordBudgetAdaptiveProcess
open FinitePushedRateJumpProcess

noncomputable section

/-! ## Physical proposals and their pushforward to joint states -/

/-- Genuine phase-proposal rate at one joint state.  A terminal raw history is
stopped before any proposal is emitted. -/
def directPhaseProposalRate (m : ℕ) (state : CanonicalJointState m)
    (nextPhase : PhaseState m) : ℝ := by
  classical
  exact if state.history.Terminal then 0
    else
      (physicalRates (preCoupling (jointLaw m) state)).rate
        state.phase nextPhase

theorem directPhaseProposalRate_nonnegative (m : ℕ)
    (state : CanonicalJointState m) (nextPhase : PhaseState m) :
    0 ≤ directPhaseProposalRate m state nextPhase := by
  unfold directPhaseProposalRate
  split_ifs
  · exact le_rfl
  · exact (physicalRates (preCoupling (jointLaw m) state)).nonnegative
      state.phase nextPhase

theorem directPhaseProposalRate_self (m : ℕ)
    (state : CanonicalJointState m) :
    directPhaseProposalRate m state state.phase = 0 := by
  unfold directPhaseProposalRate
  split_ifs
  · rfl
  · exact (physicalRates
      (preCoupling (jointLaw m) state)).diagonal_zero state.phase

theorem directPhaseProposalRate_stopped {m : ℕ}
    {state : CanonicalJointState m} (hstopped : state.history.Terminal)
    (nextPhase : PhaseState m) :
    directPhaseProposalRate m state nextPhase = 0 := by
  simp [directPhaseProposalRate, hstopped]

/-- Push physical phase rates through the deterministic policy-selected joint
update.  The finite sum makes collision aggregation explicit. -/
def directPushedJointRate (m : ℕ) (state next : CanonicalJointState m) : ℝ :=
  ∑ nextPhase : PhaseState m,
    if advance (jointLaw m) (policyAt (jointLaw m) state) state nextPhase = next
    then directPhaseProposalRate m state nextPhase
    else 0

theorem directPushedJointRate_nonnegative (m : ℕ)
    (state next : CanonicalJointState m) :
    0 ≤ directPushedJointRate m state next := by
  unfold directPushedJointRate
  exact Finset.sum_nonneg fun nextPhase _ ↦ by
    split_ifs
    · exact directPhaseProposalRate_nonnegative m state nextPhase
    · exact le_rfl

theorem directPushedJointRate_stopped {m : ℕ}
    {state : CanonicalJointState m} (hstopped : state.history.Terminal)
    (next : CanonicalJointState m) :
    directPushedJointRate m state next = 0 := by
  unfold directPushedJointRate
  apply Finset.sum_eq_zero
  intro nextPhase _
  split_ifs
  · exact directPhaseProposalRate_stopped hstopped nextPhase
  · rfl

theorem directPushedJointRate_self (m : ℕ)
    (state : CanonicalJointState m) :
    directPushedJointRate m state state = 0 := by
  classical
  by_cases hstopped : state.history.Terminal
  · exact directPushedJointRate_stopped hstopped state
  · unfold directPushedJointRate
    apply Finset.sum_eq_zero
    intro nextPhase _
    split_ifs with heq
    · have hphase := congrArg JointState.phase heq
      have hnextPhase : nextPhase = state.phase := by
        simpa [advance_phase_of_not_terminal (jointLaw m)
          (policyAt (jointLaw m) state) state nextPhase hstopped] using hphase
      subst nextPhase
      exact directPhaseProposalRate_self m state
    · rfl

/-- Summing after the finite pushforward recovers the complete physical phase
exit mass exactly. -/
theorem sum_directPushedJointRate (m : ℕ)
    (state : CanonicalJointState m) :
    (∑ next, directPushedJointRate m state next) =
      ∑ nextPhase, directPhaseProposalRate m state nextPhase := by
  classical
  unfold directPushedJointRate
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro nextPhase _
  rw [Finset.sum_ite_eq]
  simp

/-! ## Every active state has a real physical exit -/

/-- One fixed forward cyclic neighbor.  The site carrier has size `2*m+2`,
so site zero is available for every `m`. -/
def directWitnessNeighbor (m : ℕ) (state : CanonicalJointState m) :
    PhaseState m :=
  indexedCyclicNeighbor (by norm_num [dyadicResolution]) state.phase
    (⟨⟨0, by omega⟩, true⟩ : Fin (2 * m + 2) × Bool)

theorem directWitnessNeighbor_isMove (m : ℕ)
    (state : CanonicalJointState m) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase
      (directWitnessNeighbor m state) := by
  exact indexedCyclicNeighbor_allowed
    (by norm_num [dyadicResolution]) state.phase
      (⟨⟨0, by omega⟩, true⟩ : Fin (2 * m + 2) × Bool)

theorem directWitnessNeighbor_rate_positive {m : ℕ}
    {state : CanonicalJointState m} (hactive : ¬ state.history.Terminal) :
    0 < directPhaseProposalRate m state (directWitnessNeighbor m state) := by
  rw [directPhaseProposalRate, if_neg hactive]
  exact physicalRate_positive_of_move
    (preCoupling (jointLaw m) state) (directWitnessNeighbor_isMove m state)

theorem directPhaseExit_positive {m : ℕ}
    {state : CanonicalJointState m} (hactive : ¬ state.history.Terminal) :
    0 < ∑ nextPhase, directPhaseProposalRate m state nextPhase := by
  have hsingle : directPhaseProposalRate m state
      (directWitnessNeighbor m state) ≤
      ∑ nextPhase, directPhaseProposalRate m state nextPhase :=
    Finset.single_le_sum
      (fun nextPhase _ ↦ directPhaseProposalRate_nonnegative m state nextPhase)
      (Finset.mem_univ (directWitnessNeighbor m state))
  exact lt_of_lt_of_le (directWitnessNeighbor_rate_positive hactive) hsingle

/-! ## Direct stopped rate system and normalized jump row -/

noncomputable def directJointRateSystem (m : ℕ) :
    RateSystem (CanonicalJointState m) where
  rate := directPushedJointRate m
  stopped := fun state ↦ state.history.Terminal
  rate_nonnegative := directPushedJointRate_nonnegative m
  rate_self := directPushedJointRate_self m
  rate_stopped := fun state hstopped next ↦
    directPushedJointRate_stopped hstopped next
  active_exit_positive := by
    intro state hactive
    rw [sum_directPushedJointRate]
    exact directPhaseExit_positive hactive

abbrev directExitIntensity (m : ℕ) (state : CanonicalJointState m) : ℝ :=
  (directJointRateSystem m).exitIntensity state

abbrev directJumpRow (m : ℕ) (state : CanonicalJointState m) :
    PMF (CanonicalJointState m) :=
  (directJointRateSystem m).jumpRow state

theorem directExitIntensity_phase_sum (m : ℕ)
    (state : CanonicalJointState m) :
    directExitIntensity m state =
      ∑ nextPhase, directPhaseProposalRate m state nextPhase := by
  exact sum_directPushedJointRate m state

theorem directJumpRow_no_self {m : ℕ}
    {state : CanonicalJointState m} (hactive : ¬ state.history.Terminal) :
    directJumpRow m state state = 0 :=
  RateSystem.jumpRow_self_of_active (directJointRateSystem m) hactive

/-! ## Generator survives the pushforward exactly -/

theorem directRateGenerator_eq_phaseGenerator (m : ℕ)
    (observable : CanonicalJointState m → ℝ)
    (state : CanonicalJointState m) :
    (directJointRateSystem m).rateGenerator observable state =
      ∑ nextPhase,
        directPhaseProposalRate m state nextPhase *
          (observable
              (advance (jointLaw m) (policyAt (jointLaw m) state)
              state nextPhase) -
            observable state) := by
  classical
  change (∑ next ∈ Finset.univ,
      (∑ nextPhase ∈ Finset.univ,
        if advance (jointLaw m) (policyAt (jointLaw m) state)
            state nextPhase = next
        then directPhaseProposalRate m state nextPhase
        else 0) * (observable next - observable state)) =
    ∑ nextPhase ∈ Finset.univ,
      directPhaseProposalRate m state nextPhase *
        (observable
            (advance (jointLaw m) (policyAt (jointLaw m) state)
              state nextPhase) -
          observable state)
  have distributeAt (next : CanonicalJointState m) :
      (∑ nextPhase,
        if advance (jointLaw m) (policyAt (jointLaw m) state)
            state nextPhase = next
        then directPhaseProposalRate m state nextPhase
        else 0) * (observable next - observable state) =
      ∑ nextPhase,
        (if advance (jointLaw m) (policyAt (jointLaw m) state)
            state nextPhase = next
          then directPhaseProposalRate m state nextPhase
          else 0) * (observable next - observable state) := by
    exact Finset.sum_mul Finset.univ
      (fun nextPhase ↦
        if advance (jointLaw m) (policyAt (jointLaw m) state)
            state nextPhase = next
        then directPhaseProposalRate m state nextPhase
        else 0) (observable next - observable state)
  calc
    _ = ∑ next, ∑ nextPhase,
        (if advance (jointLaw m) (policyAt (jointLaw m) state)
            state nextPhase = next
          then directPhaseProposalRate m state nextPhase
          else 0) * (observable next - observable state) := by
      apply Finset.sum_congr rfl
      intro next _
      exact distributeAt next
    _ = ∑ nextPhase, ∑ next,
        (if advance (jointLaw m) (policyAt (jointLaw m) state)
            state nextPhase = next
          then directPhaseProposalRate m state nextPhase
          else 0) * (observable next - observable state) :=
      Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro nextPhase _
      simp only [ite_mul, zero_mul]
      rw [Finset.sum_ite_eq]
      simp

/-- Headline generator identity for the direct jump process: true exit
intensity times the no-self jump row equals the pushed physical phase-rate
generator. -/
theorem directJumpGenerator_eq_phaseGenerator (m : ℕ)
    (observable : CanonicalJointState m → ℝ)
    (state : CanonicalJointState m) :
    (directJointRateSystem m).jumpGenerator observable state =
      ∑ nextPhase,
        directPhaseProposalRate m state nextPhase *
          (observable
              (advance (jointLaw m) (policyAt (jointLaw m) state)
                state nextPhase) -
            observable state) := by
  rw [RateSystem.jumpGenerator_eq_rateGenerator,
    directRateGenerator_eq_phaseGenerator]

def sizeParametricStarChainDirectJumpScope : String :=
  "fixed-m direct stopped jump construction; genuine physical phase rates pushed through the policy-selected joint advance map; collision-summed off-diagonal joint rates; true exit intensity; normalized active jump row with zero self mass; exact pushed physical generator identity; proposal-epoch uniformization remains separate; continuous holding law, all-time path, nonexplosion, physical completion expectation, cadlag, semigroup, strong-Markov, cross-m, and runtime claims not yet included"

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0

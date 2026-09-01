/-
Rung 0 -- the genuine direct jump process for the phase-local star-chain law.

This module keeps proposal clocks and physical jumps separate.  It pushes the
complete sparse phase-rate row through the deterministic local-law advance
map, sums collisions on the joint carrier, and normalizes only by the true
off-diagonal exit intensity.  The actual-field invariant is used only after
the primitive law has been defined.

The quantitative point is local in the literal graph-theoretic sense.  Every
supported phase edge changes one oscillator coordinate, every site of the
star-chain support has degree at most three, and hence only at most three
reciprocal bonds can change their cosine contribution.  The resulting
energy-increment and rate envelopes contain no hidden dependence on the
record budget.
-/
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcess
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocal
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessAsymptotics

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal

namespace SizeParametricStarChainJointAdaptiveProcess

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization
open FiniteOscillatorFluctuationTheorem
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open DyadicKuramotoLocalCharacteristics
open CLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteRecordBudgetAdaptiveProcess
open FinitePushedRateJumpProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics

noncomputable section

/-! ## Physical proposals and their collision-summed pushforward -/

/-- Genuine phase-proposal rate for the local law.  Terminal histories emit
no proposal. -/
def localDirectPhaseProposalRate (m : ℕ) (state : LocalJointState m)
    (nextPhase : PhaseState m) : ℝ := by
  classical
  exact if state.history.Terminal then 0
    else
      (physicalRates (preCoupling (localJointLaw m) state)).rate
        state.phase nextPhase

theorem localDirectPhaseProposalRate_nonnegative (m : ℕ)
    (state : LocalJointState m) (nextPhase : PhaseState m) :
    0 ≤ localDirectPhaseProposalRate m state nextPhase := by
  unfold localDirectPhaseProposalRate
  split_ifs
  · exact le_rfl
  · exact (physicalRates
      (preCoupling (localJointLaw m) state)).nonnegative state.phase nextPhase

theorem localDirectPhaseProposalRate_self (m : ℕ)
    (state : LocalJointState m) :
    localDirectPhaseProposalRate m state state.phase = 0 := by
  unfold localDirectPhaseProposalRate
  split_ifs
  · rfl
  · exact (physicalRates
      (preCoupling (localJointLaw m) state)).diagonal_zero state.phase

theorem localDirectPhaseProposalRate_stopped {m : ℕ}
    {state : LocalJointState m} (hstopped : state.history.Terminal)
    (nextPhase : PhaseState m) :
    localDirectPhaseProposalRate m state nextPhase = 0 := by
  simp [localDirectPhaseProposalRate, hstopped]

/-- Push every genuine phase rate through the deterministic local-law update.
The finite sum deliberately aggregates distinct phase proposals that collide
at the same joint successor. -/
def localDirectPushedJointRate (m : ℕ)
    (state next : LocalJointState m) : ℝ :=
  ∑ nextPhase : PhaseState m,
    if advance (localJointLaw m) (policyAt (localJointLaw m) state)
        state nextPhase = next
    then localDirectPhaseProposalRate m state nextPhase
    else 0

theorem localDirectPushedJointRate_nonnegative (m : ℕ)
    (state next : LocalJointState m) :
    0 ≤ localDirectPushedJointRate m state next := by
  unfold localDirectPushedJointRate
  exact Finset.sum_nonneg fun nextPhase _ ↦ by
    split_ifs
    · exact localDirectPhaseProposalRate_nonnegative m state nextPhase
    · exact le_rfl

theorem localDirectPushedJointRate_stopped {m : ℕ}
    {state : LocalJointState m} (hstopped : state.history.Terminal)
    (next : LocalJointState m) :
    localDirectPushedJointRate m state next = 0 := by
  unfold localDirectPushedJointRate
  apply Finset.sum_eq_zero
  intro nextPhase _
  split_ifs
  · exact localDirectPhaseProposalRate_stopped hstopped nextPhase
  · rfl

theorem localDirectPushedJointRate_self (m : ℕ)
    (state : LocalJointState m) :
    localDirectPushedJointRate m state state = 0 := by
  classical
  by_cases hstopped : state.history.Terminal
  · exact localDirectPushedJointRate_stopped hstopped state
  · unfold localDirectPushedJointRate
    apply Finset.sum_eq_zero
    intro nextPhase _
    split_ifs with heq
    · have hphase := congrArg JointState.phase heq
      have hnextPhase : nextPhase = state.phase := by
        simpa [advance_phase_of_not_terminal (localJointLaw m)
          (policyAt (localJointLaw m) state) state nextPhase hstopped] using
          hphase
      subst nextPhase
      exact localDirectPhaseProposalRate_self m state
    · rfl

theorem sum_localDirectPushedJointRate (m : ℕ)
    (state : LocalJointState m) :
    (∑ next, localDirectPushedJointRate m state next) =
      ∑ nextPhase, localDirectPhaseProposalRate m state nextPhase := by
  classical
  unfold localDirectPushedJointRate
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro nextPhase _
  rw [Finset.sum_ite_eq]
  simp

/-! ## Active exit and the stopped rate system -/

def localDirectWitnessNeighbor (m : ℕ) (state : LocalJointState m) :
    PhaseState m :=
  indexedCyclicNeighbor (by norm_num [dyadicResolution]) state.phase
    (⟨⟨0, by omega⟩, true⟩ : Fin (2 * m + 2) × Bool)

theorem localDirectWitnessNeighbor_isMove (m : ℕ)
    (state : LocalJointState m) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase
      (localDirectWitnessNeighbor m state) := by
  exact indexedCyclicNeighbor_allowed
    (by norm_num [dyadicResolution]) state.phase
      (⟨⟨0, by omega⟩, true⟩ : Fin (2 * m + 2) × Bool)

theorem localDirectWitnessNeighbor_rate_positive {m : ℕ}
    {state : LocalJointState m} (hactive : ¬ state.history.Terminal) :
    0 < localDirectPhaseProposalRate m state
      (localDirectWitnessNeighbor m state) := by
  rw [localDirectPhaseProposalRate, if_neg hactive]
  exact physicalRate_positive_of_move
    (preCoupling (localJointLaw m) state)
    (localDirectWitnessNeighbor_isMove m state)

theorem localDirectPhaseExit_positive {m : ℕ}
    {state : LocalJointState m} (hactive : ¬ state.history.Terminal) :
    0 < ∑ nextPhase, localDirectPhaseProposalRate m state nextPhase := by
  have hsingle : localDirectPhaseProposalRate m state
      (localDirectWitnessNeighbor m state) ≤
      ∑ nextPhase, localDirectPhaseProposalRate m state nextPhase :=
    Finset.single_le_sum
      (fun nextPhase _ ↦
        localDirectPhaseProposalRate_nonnegative m state nextPhase)
      (Finset.mem_univ (localDirectWitnessNeighbor m state))
  exact lt_of_lt_of_le
    (localDirectWitnessNeighbor_rate_positive hactive) hsingle

noncomputable def localDirectJointRateSystem (m : ℕ) :
    RateSystem (LocalJointState m) where
  rate := localDirectPushedJointRate m
  stopped := fun state ↦ state.history.Terminal
  rate_nonnegative := localDirectPushedJointRate_nonnegative m
  rate_self := localDirectPushedJointRate_self m
  rate_stopped := fun state hstopped next ↦
    localDirectPushedJointRate_stopped hstopped next
  active_exit_positive := by
    intro state hactive
    rw [sum_localDirectPushedJointRate]
    exact localDirectPhaseExit_positive hactive

abbrev localDirectExitIntensity (m : ℕ) (state : LocalJointState m) : ℝ :=
  (localDirectJointRateSystem m).exitIntensity state

abbrev localDirectJumpRow (m : ℕ) (state : LocalJointState m) :
    PMF (LocalJointState m) :=
  (localDirectJointRateSystem m).jumpRow state

theorem localDirectExitIntensity_phase_sum (m : ℕ)
    (state : LocalJointState m) :
    localDirectExitIntensity m state =
      ∑ nextPhase, localDirectPhaseProposalRate m state nextPhase := by
  exact sum_localDirectPushedJointRate m state

/-- An active direct jump is never a virtual self ring. -/
theorem localDirectJumpRow_no_self {m : ℕ}
    {state : LocalJointState m} (hactive : ¬ state.history.Terminal) :
    localDirectJumpRow m state state = 0 :=
  RateSystem.jumpRow_self_of_active (localDirectJointRateSystem m) hactive

/-! ## Exact pushed generator -/

theorem localDirectRateGenerator_eq_phaseGenerator (m : ℕ)
    (observable : LocalJointState m → ℝ) (state : LocalJointState m) :
    (localDirectJointRateSystem m).rateGenerator observable state =
      ∑ nextPhase,
        localDirectPhaseProposalRate m state nextPhase *
          (observable
              (advance (localJointLaw m) (policyAt (localJointLaw m) state)
                state nextPhase) -
            observable state) := by
  classical
  change (∑ next ∈ Finset.univ,
      (∑ nextPhase ∈ Finset.univ,
        if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
        then localDirectPhaseProposalRate m state nextPhase
        else 0) * (observable next - observable state)) =
    ∑ nextPhase ∈ Finset.univ,
      localDirectPhaseProposalRate m state nextPhase *
        (observable
            (advance (localJointLaw m) (policyAt (localJointLaw m) state)
              state nextPhase) -
          observable state)
  have distributeAt (next : LocalJointState m) :
      (∑ nextPhase,
        if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
        then localDirectPhaseProposalRate m state nextPhase
        else 0) * (observable next - observable state) =
      ∑ nextPhase,
        (if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
          then localDirectPhaseProposalRate m state nextPhase
          else 0) * (observable next - observable state) := by
    exact Finset.sum_mul Finset.univ
      (fun nextPhase ↦
        if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
        then localDirectPhaseProposalRate m state nextPhase
        else 0) (observable next - observable state)
  calc
    _ = ∑ next, ∑ nextPhase,
        (if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
          then localDirectPhaseProposalRate m state nextPhase
          else 0) * (observable next - observable state) := by
      apply Finset.sum_congr rfl
      intro next _
      exact distributeAt next
    _ = ∑ nextPhase, ∑ next,
        (if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
          then localDirectPhaseProposalRate m state nextPhase
          else 0) * (observable next - observable state) :=
      Finset.sum_comm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro nextPhase _
      simp only [ite_mul, zero_mul]
      rw [Finset.sum_ite_eq]
      simp

theorem localDirectJumpGenerator_eq_phaseGenerator (m : ℕ)
    (observable : LocalJointState m → ℝ) (state : LocalJointState m) :
    (localDirectJointRateSystem m).jumpGenerator observable state =
      ∑ nextPhase,
        localDirectPhaseProposalRate m state nextPhase *
          (observable
              (advance (localJointLaw m) (policyAt (localJointLaw m) state)
                state nextPhase) -
            observable state) := by
  rw [RateSystem.jumpGenerator_eq_rateGenerator,
    localDirectRateGenerator_eq_phaseGenerator]

/-! ## Support-derived closure of the actual-field domain -/

theorem localActualFieldAdapted_directJumpRow_closed {m : ℕ}
    {state next : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hpositive : 0 < localDirectJumpRow m state next) :
    LocalActualFieldAdapted m next := by
  classical
  by_cases hterminal : state.history.Terminal
  · change 0 < (localDirectJointRateSystem m).jumpRow state next at hpositive
    rw [RateSystem.jumpRow_stopped
      (localDirectJointRateSystem m) hterminal] at hpositive
    have heq : next = state := by
      by_contra hne
      simp [PMF.pure_apply, hne] at hpositive
    simpa [heq] using hadapted
  · change 0 < (localDirectJointRateSystem m).jumpRow state next at hpositive
    rw [RateSystem.jumpRow_apply_of_active
      (localDirectJointRateSystem m) hterminal] at hpositive
    have hratio : 0 < localDirectPushedJointRate m state next /
        localDirectExitIntensity m state := ENNReal.ofReal_pos.mp hpositive
    have hpushed : 0 < localDirectPushedJointRate m state next := by
      have hexit :=
        (localDirectJointRateSystem m).exitIntensity_positive hterminal
      by_contra hnot
      have hnonpositive : localDirectPushedJointRate m state next /
          localDirectExitIntensity m state ≤ 0 :=
        div_nonpos_of_nonpos_of_nonneg (le_of_not_gt hnot) hexit.le
      exact (not_lt_of_ge hnonpositive) hratio
    unfold localDirectPushedJointRate at hpushed
    have htermNonnegative : ∀ nextPhase ∈
        (Finset.univ : Finset (PhaseState m)),
        0 ≤ if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
          then localDirectPhaseProposalRate m state nextPhase else 0 := by
      intro nextPhase _
      split_ifs
      · exact localDirectPhaseProposalRate_nonnegative m state nextPhase
      · exact le_rfl
    obtain ⟨nextPhase, _hmember, hnextPhasePositive⟩ :=
      (Finset.sum_pos_iff_of_nonneg htermNonnegative).mp hpushed
    have heq : advance (localJointLaw m) (policyAt (localJointLaw m) state)
        state nextPhase = next := by
      split at hnextPhasePositive <;> rename_i h
      · exact h
      · exact False.elim (lt_irrefl 0 hnextPhasePositive)
    rw [← heq]
    exact localActualFieldAdapted_advance hadapted nextPhase

/-! ## Exact maximum degree of the physical support -/

theorem supportGraph_leftBoundary_adj_iff {m : ℕ} (x : Site m) :
    (supportGraph m).Adj (leftBoundary m) x ↔
      x = connectorRight (0 : Connector m) := by
  constructor
  · rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
    rintro ⟨⟨code, hcode⟩, _⟩
    rcases code with j | k
    · change s(connectorLeft j, connectorRight j) =
          s(leftBoundary m, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · have hval := congrArg Fin.val h.1
        have hj : j = 0 := by
          apply Fin.ext
          change j.val = 0
          simp only [connectorLeft, leftBoundary] at hval
          omega
        subst j
        exact h.2.symm
      · have hval := congrArg Fin.val h.2
        simp only [connectorRight, leftBoundary] at hval
        omega
    · change s(center k, spoke k) = s(leftBoundary m, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · have hval := congrArg Fin.val h.1
        simp only [DegreeThreeStarChain.center, leftBoundary] at hval
        omega
      · have hval := congrArg Fin.val h.2
        simp only [spoke, leftBoundary] at hval
        omega
  · rintro rfl
    simpa using connector_adj (0 : Connector m)

theorem supportGraph_rightBoundary_adj_iff {m : ℕ} (x : Site m) :
    (supportGraph m).Adj (rightBoundary m) x ↔
      x = connectorLeft (Fin.last m : Connector m) := by
  constructor
  · rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
    rintro ⟨⟨code, hcode⟩, _⟩
    rcases code with j | k
    · change s(connectorLeft j, connectorRight j) =
          s(rightBoundary m, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · have hval := congrArg Fin.val h.1
        simp only [connectorLeft, rightBoundary] at hval
        omega
      · have hval := congrArg Fin.val h.2
        have hj : j = Fin.last m := by
          apply Fin.ext
          change j.val = m
          simp only [connectorRight, rightBoundary] at hval
          omega
        subst j
        exact h.1.symm
    · change s(center k, spoke k) = s(rightBoundary m, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · have hval := congrArg Fin.val h.1
        simp only [DegreeThreeStarChain.center, rightBoundary] at hval
        omega
      · have hval := congrArg Fin.val h.2
        simp only [spoke, rightBoundary] at hval
        omega
  · rintro rfl
    simpa using (connector_adj (Fin.last m : Connector m)).symm

theorem supportGraph_spoke_adj_iff {m : ℕ} (k : Task m) (x : Site m) :
    (supportGraph m).Adj (spoke k) x ↔ x = center k := by
  constructor
  · rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
    rintro ⟨⟨code, hcode⟩, _⟩
    rcases code with j | i
    · change s(connectorLeft j, connectorRight j) = s(spoke k, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · have hval := congrArg Fin.val h.1
        simp only [connectorLeft, spoke] at hval
        omega
      · have hval := congrArg Fin.val h.2
        simp only [connectorRight, spoke] at hval
        omega
    · change s(center i, spoke i) = s(spoke k, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · have hval := congrArg Fin.val h.1
        simp only [DegreeThreeStarChain.center, spoke] at hval
        omega
      · have hi : i = k := by
          apply Fin.ext
          have hval := congrArg Fin.val h.2
          simpa [spoke] using hval
        subst i
        exact h.1.symm
  · rintro rfl
    exact (spoke_adj k).symm

theorem supportGraph_degree_le_three {m : ℕ} (site : Site m) :
    (supportGraph m).degree site ≤ 3 := by
  classical
  rcases site_cases site with rfl | ⟨k, rfl⟩ | ⟨k, rfl⟩ | rfl
  · unfold SimpleGraph.degree
    calc
      _ ≤ ({connectorRight (0 : Connector m)} : Finset (Site m)).card :=
        Finset.card_le_card (by
          intro x hx
          rw [SimpleGraph.mem_neighborFinset] at hx
          simpa using (supportGraph_leftBoundary_adj_iff x).mp hx)
      _ ≤ 3 := by simp
  · rw [center_degree]
  · unfold SimpleGraph.degree
    calc
      _ ≤ ({DegreeThreeStarChain.center k} : Finset (Site m)).card :=
        Finset.card_le_card (by
          intro x hx
          rw [SimpleGraph.mem_neighborFinset] at hx
          simpa using (supportGraph_spoke_adj_iff k x).mp hx)
      _ ≤ 3 := by simp
  · unfold SimpleGraph.degree
    calc
      _ ≤ ({connectorLeft (Fin.last m : Connector m)} : Finset (Site m)).card :=
        Finset.card_le_card (by
          intro x hx
          rw [SimpleGraph.mem_neighborFinset] at hx
          simpa using (supportGraph_rightBoundary_adj_iff x).mp hx)
      _ ≤ 3 := by simp

/-! ## A local row/column bound and one-coordinate energy increments -/

theorem abs_scheduledField_le_b {m : ℕ} (stage : Stage m)
    (i j : Site m) : |scheduledField stage i j| ≤ b := by
  unfold scheduledField edgeField
  cases hcode : edgeCodeAt s(i, j) with
  | none => simpa [hcode] using b_positive.le
  | some code => simpa [hcode] using abs_scheduledEdgeLevel_le_b stage code

theorem scheduledField_row_abs_sum_le_three_b {m : ℕ}
    (stage : Stage m) (site : Site m) :
    (∑ other : Site m, |scheduledField stage site other|) ≤ 3 * b := by
  classical
  have hcard : ((supportGraph m).neighborFinset site).card ≤ 3 := by
    rcases site_cases site with rfl | ⟨k, rfl⟩ | ⟨k, rfl⟩ | rfl
    · calc
        _ ≤ ({connectorRight (0 : Connector m)} : Finset (Site m)).card :=
          Finset.card_le_card (by
            intro x hx
            rw [SimpleGraph.mem_neighborFinset] at hx
            simpa using (supportGraph_leftBoundary_adj_iff x).mp hx)
        _ ≤ 3 := by simp
    · calc
        _ ≤ ({leftArm k, spoke k, rightArm k} :
              Finset (Site m)).card :=
          Finset.card_le_card (by
            intro x hx
            rw [SimpleGraph.mem_neighborFinset] at hx
            rcases (center_adj_iff k x).mp hx with h | h | h
            · simp [h]
            · simp [h]
            · simp [h])
        _ ≤ 3 := Finset.card_le_three
    · calc
        _ ≤ ({DegreeThreeStarChain.center k} : Finset (Site m)).card :=
          Finset.card_le_card (by
            intro x hx
            rw [SimpleGraph.mem_neighborFinset] at hx
            simpa using (supportGraph_spoke_adj_iff k x).mp hx)
        _ ≤ 3 := by simp
    · calc
        _ ≤ ({connectorLeft (Fin.last m : Connector m)} : Finset (Site m)).card :=
          Finset.card_le_card (by
            intro x hx
            rw [SimpleGraph.mem_neighborFinset] at hx
            simpa using (supportGraph_rightBoundary_adj_iff x).mp hx)
        _ ≤ 3 := by simp
  calc
    (∑ other : Site m, |scheduledField stage site other|) =
        ∑ other ∈ (supportGraph m).neighborFinset site,
          |scheduledField stage site other| := by
      symm
      apply Finset.sum_subset (Finset.subset_univ _)
      intro other _hother hnotmem
      have hnotadj : ¬ (supportGraph m).Adj site other := by
        simpa using hnotmem
      simp [scheduledField, edgeField_eq_zero_of_not_adj
        (scheduledEdgeLevel stage) site other hnotadj]
    _ ≤ ∑ _other ∈ (supportGraph m).neighborFinset site, b := by
      apply Finset.sum_le_sum
      intro other _hother
      exact abs_scheduledField_le_b stage site other
    _ = (((supportGraph m).neighborFinset site).card : ℝ) * b := by
      simp only [Finset.sum_const, nsmul_eq_mul]
    _ ≤ 3 * b := by
      exact mul_le_mul_of_nonneg_right
        (by exact_mod_cast hcard) b_positive.le

theorem scheduledField_column_abs_sum_le_three_b {m : ℕ}
    (stage : Stage m) (site : Site m) :
    (∑ other : Site m, |scheduledField stage other site|) ≤ 3 * b := by
  calc
    (∑ other : Site m, |scheduledField stage other site|) =
        ∑ other : Site m, |scheduledField stage site other| := by
      apply Finset.sum_congr rfl
      intro other _
      rw [scheduledField_symmetric]
    _ ≤ 3 * b := scheduledField_row_abs_sum_le_three_b stage site

/-- The ordered-pair coupling mass touching one selected site. -/
def kuramotoIncidentL1 {sites : ℕ} (K : Fin sites → Fin sites → ℝ)
    (site : Fin sites) : ℝ :=
  ∑ i : Fin sites, ∑ j : Fin sites,
    if i = site ∨ j = site then |K i j| else 0

theorem kuramotoIncidentL1_le_row_add_column {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) (site : Fin sites) :
    kuramotoIncidentL1 K site ≤
      (∑ j, |K site j|) + ∑ i, |K i site| := by
  classical
  unfold kuramotoIncidentL1
  calc
    (∑ i : Fin sites, ∑ j : Fin sites,
        if i = site ∨ j = site then |K i j| else 0) ≤
        ∑ i : Fin sites, ∑ j : Fin sites,
          ((if i = site then |K i j| else 0) +
            if j = site then |K i j| else 0) := by
      apply Finset.sum_le_sum
      intro i _hi
      apply Finset.sum_le_sum
      intro j _hj
      by_cases hi : i = site
      · subst i
        simp only [true_or, if_true]
        apply le_add_of_nonneg_right
        split_ifs <;> positivity
      · by_cases hj : j = site
        · simp [hi, hj]
        · simp [hi, hj]
    _ = (∑ j, |K site j|) + ∑ i, |K i site| := by
      simp [Finset.sum_add_distrib, Finset.sum_ite_eq']

theorem abs_cos_sub_cos_le_two (x y : ℝ) :
    |Real.cos x - Real.cos y| ≤ 2 := by
  calc
    |Real.cos x - Real.cos y| ≤ |Real.cos x| + |Real.cos y| :=
      abs_sub _ _
    _ ≤ 1 + 1 := add_le_add (Real.abs_cos_le_one x)
      (Real.abs_cos_le_one y)
    _ = 2 := by norm_num

/-- Changing one coordinate of a finite phase word changes only ordered
Kuramoto summands whose row or column touches that coordinate. -/
theorem abs_finiteKuramotoEnergy_sub_le_incident
    {sites phaseCount : ℕ} (K : Fin sites → Fin sites → ℝ)
    (phaseValue : Fin phaseCount → ℝ)
    (before after : FinitePhaseConfiguration sites phaseCount)
    (site : Fin sites)
    (hother : ∀ other, other ≠ site → before other = after other) :
    |finiteKuramotoEnergy K phaseValue after -
        finiteKuramotoEnergy K phaseValue before| ≤
      2 * kuramotoIncidentL1 K site := by
  classical
  let phaseBefore := finitePhaseVector phaseValue before
  let phaseAfter := finitePhaseVector phaseValue after
  have hterm (i j : Fin sites) :
      |K i j * Real.cos (phaseAfter i - phaseAfter j) -
          K i j * Real.cos (phaseBefore i - phaseBefore j)| ≤
        2 * (if i = site ∨ j = site then |K i j| else 0) := by
    by_cases hincident : i = site ∨ j = site
    · rw [if_pos hincident, ← mul_sub, abs_mul]
      calc
        |K i j| *
            |Real.cos (phaseAfter i - phaseAfter j) -
              Real.cos (phaseBefore i - phaseBefore j)| ≤
            |K i j| * 2 :=
          mul_le_mul_of_nonneg_left
            (abs_cos_sub_cos_le_two _ _) (abs_nonneg _)
        _ = 2 * |K i j| := by ring
    · rw [if_neg hincident]
      rcases not_or.mp hincident with ⟨hi, hj⟩
      have hi' := hother i hi
      have hj' := hother j hj
      simp [phaseBefore, phaseAfter, finitePhaseVector, hi', hj']
  unfold finiteKuramotoEnergy kuramotoEnergy
  change |-(∑ i : Fin sites, ∑ j : Fin sites,
      K i j * Real.cos (phaseAfter i - phaseAfter j)) -
      -(∑ i : Fin sites, ∑ j : Fin sites,
        K i j * Real.cos (phaseBefore i - phaseBefore j))| ≤ _
  rw [neg_sub_neg, abs_sub_comm, ← Finset.sum_sub_distrib]
  calc
    |∑ i : Fin sites,
        ((∑ j : Fin sites,
            K i j * Real.cos (phaseAfter i - phaseAfter j)) -
          ∑ j : Fin sites,
            K i j * Real.cos (phaseBefore i - phaseBefore j))| ≤
        ∑ i : Fin sites,
          |(∑ j : Fin sites,
              K i j * Real.cos (phaseAfter i - phaseAfter j)) -
            ∑ j : Fin sites,
              K i j * Real.cos (phaseBefore i - phaseBefore j)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i : Fin sites, ∑ j : Fin sites,
        |K i j * Real.cos (phaseAfter i - phaseAfter j) -
          K i j * Real.cos (phaseBefore i - phaseBefore j)| := by
      apply Finset.sum_le_sum
      intro i _hi
      rw [← Finset.sum_sub_distrib]
      exact Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ i : Fin sites, ∑ j : Fin sites,
        2 * (if i = site ∨ j = site then |K i j| else 0) := by
      apply Finset.sum_le_sum
      intro i _hi
      apply Finset.sum_le_sum
      intro j _hj
      exact hterm i j
    _ = 2 * kuramotoIncidentL1 K site := by
      simp [kuramotoIncidentL1, Finset.mul_sum]

theorem scheduledField_incidentL1_le_six_b {m : ℕ}
    (stage : Stage m) (site : Site m) :
    kuramotoIncidentL1 (scheduledField stage) site ≤ 6 * b := by
  calc
    kuramotoIncidentL1 (scheduledField stage) site ≤
        (∑ j, |scheduledField stage site j|) +
          ∑ i, |scheduledField stage i site| :=
      kuramotoIncidentL1_le_row_add_column _ _
    _ ≤ 3 * b + 3 * b := add_le_add
      (scheduledField_row_abs_sum_le_three_b stage site)
      (scheduledField_column_abs_sum_le_three_b stage site)
    _ = 6 * b := by ring

/-- Safe local energy envelope.  It covers every one-coordinate successor,
not only the nominated alignment route. -/
theorem abs_scheduledField_energy_sub_le_twelve_b {m : ℕ}
    (stage : Stage m) {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    |finiteKuramotoEnergy (scheduledField stage)
        (cyclicPhaseValue (dyadicResolution 0)) after -
      finiteKuramotoEnergy (scheduledField stage)
        (cyclicPhaseValue (dyadicResolution 0)) before| ≤ 12 * b := by
  rcases hmove with ⟨site, _hne, _hletter, hother⟩
  calc
    |finiteKuramotoEnergy (scheduledField stage)
          (cyclicPhaseValue (dyadicResolution 0)) after -
        finiteKuramotoEnergy (scheduledField stage)
          (cyclicPhaseValue (dyadicResolution 0)) before| ≤
        2 * kuramotoIncidentL1 (scheduledField stage) site :=
      abs_finiteKuramotoEnergy_sub_le_incident _ _ _ _ _ hother
    _ ≤ 2 * (6 * b) := mul_le_mul_of_nonneg_left
      (scheduledField_incidentL1_le_six_b stage site) (by norm_num)
    _ = 12 * b := by ring

theorem localActualFieldAdapted_energy_sub_le_twelve_b {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    |finiteKuramotoEnergy (preCoupling (localJointLaw m) state)
        (cyclicPhaseValue (dyadicResolution 0)) after -
      finiteKuramotoEnergy (preCoupling (localJointLaw m) state)
        (cyclicPhaseValue (dyadicResolution 0)) before| ≤ 12 * b := by
  rw [hadapted, actualField_eq_scheduledField_nat
    (ExactHistory.count_le_budget state.history)]
  exact abs_scheduledField_energy_sub_le_twelve_b _ hmove

/-! ## Budget-independent edge rates -/

noncomputable def localDirectRateLower : ℝ :=
  phaseRatePrefactor * Real.exp (-6 * b)

noncomputable def localDirectRateUpper : ℝ :=
  phaseRatePrefactor * Real.exp (6 * b)

theorem localDirectRateLower_positive : 0 < localDirectRateLower := by
  unfold localDirectRateLower
  exact mul_pos phaseRatePrefactor_positive (Real.exp_pos _)

theorem localDirectRateUpper_positive : 0 < localDirectRateUpper := by
  unfold localDirectRateUpper
  exact mul_pos phaseRatePrefactor_positive (Real.exp_pos _)

theorem localPhysicalRate_lower_of_move {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    localDirectRateLower ≤
      (physicalRates (preCoupling (localJointLaw m) state)).rate
        before after := by
  rw [physicalRates,
    cyclicGridSparseKuramotoRate_eq_thermalEdgeRate 1 1
      (preCoupling (localJointLaw m) state) (by norm_num) (by norm_num)
      (by simpa using hmove)]
  unfold finiteGridKuramotoEdgeRate thermalEdgeRate localDirectRateLower
    phaseRatePrefactor
  let energy := finiteKuramotoEnergy
    (preCoupling (localJointLaw m) state)
    (cyclicPhaseValue (dyadicResolution 0))
  have hdiff := localActualFieldAdapted_energy_sub_le_twelve_b
    hadapted hmove
  have hdiffUpper : energy after - energy before ≤ 12 * b := by
    exact (abs_le.mp hdiff).2
  have hexponent : -6 * b ≤
      -(1 / 2 : ℝ) * (energy after - energy before) := by
    linarith
  have hexp := Real.exp_le_exp.mpr hexponent
  have hprefactor :
      0 ≤ (cyclicPhaseMesh (dyadicResolution 0) ^ 2)⁻¹ := by
    positivity
  simpa [energy, div_eq_mul_inv, mul_assoc] using
    mul_le_mul_of_nonneg_left hexp hprefactor

theorem localPhysicalRate_upper_of_move {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    (physicalRates (preCoupling (localJointLaw m) state)).rate before after ≤
      localDirectRateUpper := by
  rw [physicalRates,
    cyclicGridSparseKuramotoRate_eq_thermalEdgeRate 1 1
      (preCoupling (localJointLaw m) state) (by norm_num) (by norm_num)
      (by simpa using hmove)]
  unfold finiteGridKuramotoEdgeRate thermalEdgeRate localDirectRateUpper
    phaseRatePrefactor
  let energy := finiteKuramotoEnergy
    (preCoupling (localJointLaw m) state)
    (cyclicPhaseValue (dyadicResolution 0))
  have hdiff := localActualFieldAdapted_energy_sub_le_twelve_b
    hadapted hmove
  have hdiffLower : -(12 * b) ≤ energy after - energy before := by
    simpa [energy] using (abs_le.mp hdiff).1
  have hexponent :
      -(1 / 2 : ℝ) * (energy after - energy before) ≤ 6 * b := by
    linarith
  have hexp := Real.exp_le_exp.mpr hexponent
  have hprefactor :
      0 ≤ (cyclicPhaseMesh (dyadicResolution 0) ^ 2)⁻¹ := by
    positivity
  simpa [energy, div_eq_mul_inv, mul_assoc] using
    mul_le_mul_of_nonneg_left hexp hprefactor

theorem localDirectPhaseProposalRate_lower_of_move {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) {nextPhase : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    localDirectRateLower ≤
      localDirectPhaseProposalRate m state nextPhase := by
  rw [localDirectPhaseProposalRate, if_neg hactive]
  exact localPhysicalRate_lower_of_move hadapted hmove

theorem localDirectPhaseProposalRate_upper_of_move {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) {nextPhase : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    localDirectPhaseProposalRate m state nextPhase ≤
      localDirectRateUpper := by
  rw [localDirectPhaseProposalRate, if_neg hactive]
  exact localPhysicalRate_upper_of_move hadapted hmove

/-! ## Exact linear exit-intensity envelope -/

theorem localDirectExitIntensity_eq_indexedNeighbors {m : ℕ}
    {state : LocalJointState m} (hactive : ¬ state.history.Terminal) :
    localDirectExitIntensity m state =
      ∑ index : Fin (2 * m + 2) × Bool,
        (physicalRates (preCoupling (localJointLaw m) state)).rate state.phase
          (indexedCyclicNeighbor (dyadicResolution_positive 0)
            state.phase index) := by
  rw [localDirectExitIntensity_phase_sum]
  simp only [localDirectPhaseProposalRate, if_neg hactive]
  change outgoingRate
      (physicalRates (preCoupling (localJointLaw m) state)) state.phase = _
  rw [physicalRates]
  exact cyclicSparseOutgoingRate_eq_indexedNeighbors
    (by norm_num [dyadicResolution]) 1 1
    (preCoupling (localJointLaw m) state) (by norm_num) (by norm_num)
    state.phase

theorem localDirectExitIntensity_lower {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    4 * (m + 1 : ℝ) * localDirectRateLower ≤
      localDirectExitIntensity m state := by
  rw [localDirectExitIntensity_eq_indexedNeighbors hactive]
  calc
    4 * (m + 1 : ℝ) * localDirectRateLower =
        ∑ _index : Fin (2 * m + 2) × Bool,
          localDirectRateLower := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ]
      simp only [Fintype.card_prod, Fintype.card_fin, Fintype.card_bool]
      push_cast
      ring
    _ ≤ ∑ index : Fin (2 * m + 2) × Bool,
        (physicalRates (preCoupling (localJointLaw m) state)).rate state.phase
          (indexedCyclicNeighbor (dyadicResolution_positive 0)
            state.phase index) := by
      apply Finset.sum_le_sum
      intro index _hindex
      exact localPhysicalRate_lower_of_move hadapted
        (indexedCyclicNeighbor_allowed
          (by norm_num [dyadicResolution]) state.phase index)

theorem localDirectExitIntensity_upper {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    localDirectExitIntensity m state ≤
      4 * (m + 1 : ℝ) * localDirectRateUpper := by
  rw [localDirectExitIntensity_eq_indexedNeighbors hactive]
  calc
    (∑ index : Fin (2 * m + 2) × Bool,
        (physicalRates (preCoupling (localJointLaw m) state)).rate state.phase
          (indexedCyclicNeighbor (dyadicResolution_positive 0)
            state.phase index)) ≤
        ∑ _index : Fin (2 * m + 2) × Bool,
          localDirectRateUpper := by
      apply Finset.sum_le_sum
      intro index _hindex
      exact localPhysicalRate_upper_of_move hadapted
        (indexedCyclicNeighbor_allowed
          (by norm_num [dyadicResolution]) state.phase index)
    _ = 4 * (m + 1 : ℝ) * localDirectRateUpper := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ]
      simp only [Fintype.card_prod, Fintype.card_fin, Fintype.card_bool]
      push_cast
      ring

/-! ## A direct successor atom of order `1/(m+1)` -/

/-- The budget-independent numerator in the direct atom floor. -/
noncomputable def localDirectKappa : ℝ :=
  localDirectRateLower / (4 * localDirectRateUpper)

theorem localDirectKappa_positive : 0 < localDirectKappa := by
  unfold localDirectKappa
  exact div_pos localDirectRateLower_positive
    (mul_pos (by norm_num) localDirectRateUpper_positive)

noncomputable def localDirectAtomMinorant (m : ℕ) : ℝ≥0∞ :=
  ENNReal.ofReal (localDirectKappa / (m + 1 : ℝ))

theorem localDirectAtomMinorant_positive (m : ℕ) :
    0 < localDirectAtomMinorant m := by
  unfold localDirectAtomMinorant
  exact ENNReal.ofReal_pos.mpr
    (div_pos localDirectKappa_positive (by positivity))

theorem localDirectPhaseProposalRate_le_pushed_advance {m : ℕ}
    (state : LocalJointState m) (nextPhase : PhaseState m) :
    localDirectPhaseProposalRate m state nextPhase ≤
      localDirectPushedJointRate m state
        (advance (localJointLaw m) (policyAt (localJointLaw m) state)
          state nextPhase) := by
  unfold localDirectPushedJointRate
  have hsingle := Finset.single_le_sum (s := Finset.univ)
    (f := fun candidate : PhaseState m ↦
      if advance (localJointLaw m) (policyAt (localJointLaw m) state)
          state candidate =
          advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase
      then localDirectPhaseProposalRate m state candidate else 0)
    (fun candidate _ ↦ by
      split_ifs
      · exact localDirectPhaseProposalRate_nonnegative m state candidate
      · exact le_rfl)
    (Finset.mem_univ nextPhase)
  simpa using hsingle

/-- Every supported phase edge of every active adapted state has a named
direct joint successor with atom at least `kappa/(m+1)`. -/
theorem localDirectAtomMinorant_le_jumpRow_advance {m : ℕ}
    {state : LocalJointState m}
    (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) {nextPhase : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    localDirectAtomMinorant m ≤
      localDirectJumpRow m state
        (advance (localJointLaw m) (policyAt (localJointLaw m) state)
          state nextPhase) := by
  rw [RateSystem.jumpRow_apply_of_active
    (localDirectJointRateSystem m) hactive]
  unfold localDirectAtomMinorant
  apply ENNReal.ofReal_le_ofReal
  have hexitPositive :=
    (localDirectJointRateSystem m).exitIntensity_positive hactive
  apply (div_le_div_iff₀ (by positivity : (0 : ℝ) < m + 1)
    hexitPositive).2
  have hconstant :
      localDirectKappa * localDirectExitIntensity m state ≤
        (m + 1 : ℝ) *
          localDirectPushedJointRate m state
            (advance (localJointLaw m) (policyAt (localJointLaw m) state)
              state nextPhase) := by
    calc
      localDirectKappa * localDirectExitIntensity m state ≤
          localDirectKappa *
            (4 * (m + 1 : ℝ) * localDirectRateUpper) :=
        mul_le_mul_of_nonneg_left
          (localDirectExitIntensity_upper hadapted hactive)
          localDirectKappa_positive.le
      _ = (m + 1 : ℝ) * localDirectRateLower := by
        unfold localDirectKappa
        field_simp [ne_of_gt localDirectRateUpper_positive]
      _ ≤ (m + 1 : ℝ) *
          localDirectPushedJointRate m state
            (advance (localJointLaw m) (policyAt (localJointLaw m) state)
              state nextPhase) := by
        apply mul_le_mul_of_nonneg_left _ (by positivity)
        exact (localDirectPhaseProposalRate_lower_of_move
            hadapted hactive hmove).trans
          (localDirectPhaseProposalRate_le_pushed_advance state nextPhase)
  change localDirectKappa * localDirectExitIntensity m state ≤
    localDirectPushedJointRate m state
        (advance (localJointLaw m) (policyAt (localJointLaw m) state)
          state nextPhase) * (m + 1 : ℝ)
  calc
    _ ≤ (m + 1 : ℝ) *
        localDirectPushedJointRate m state
          (advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase) := hconstant
    _ = _ := by ring

def sizeParametricStarChainLocalDirectJumpScope : String :=
  "fixed finite record budget; phase-local sibling law; collision-summed pushed physical rates; stopped direct RateSystem and no-self jump row; exact pushed generator; support-derived actual-field closure; maximum physical degree three; every adapted one-coordinate energy increment bounded by 12*b; budget-independent edge-rate envelopes; true active exit intensity between 4*(m+1)*rLower and 4*(m+1)*rUpper; every named supported direct successor has atom at least kappa/(m+1) for budget-independent positive kappa; no ranked absorption, physical completion-time, cadlag, semigroup, strong-Markov, cross-budget, continuum, optimality, or runtime claim"

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0

/-
Rung 0 -- quantitative absorption for a finite homogeneous PMF row.

This module keeps sampled clock time distinct from every application-specific
progress counter.  It assumes a preserved good domain and a uniform positive
chance of reaching an absorbing predicate during one fixed block.  From those
data it derives a geometric block tail, almost-sure eventual absorption, and
an explicit finite tail-sum bound.

The progress premise is deliberately a full-block premise.  A single positive
finite cylinder is not enough: the same minorization must hold after every
positive-mass good successor.  Concrete users are expected to derive the
minorization from their transition atoms rather than postulate eventuality.
-/
import Foundation.Rung0_Substrate.FiniteRecordBudgetAdaptiveProcess
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Data.Real.ENatENNReal
import Mathlib.MeasureTheory.Integral.Lebesgue.Add
import Mathlib.Probability.Process.HittingTime

namespace Foundation.Rung0

open MeasureTheory Set
open scoped BigOperators ENNReal

namespace FiniteBlockAbsorption

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## Independently iterated state marginals -/

/-- `iteratePMF row initial steps` is the state marginal after exactly
`steps` sampled applications of `row`. -/
def iteratePMF (row : State → PMF State) (initial : State) : ℕ → PMF State
  | 0 => PMF.pure initial
  | steps + 1 => (iteratePMF row initial steps).bind row

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem iteratePMF_zero (row : State → PMF State) (initial : State) :
    iteratePMF row initial 0 = PMF.pure initial := rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem iteratePMF_succ (row : State → PMF State) (initial : State)
    (steps : ℕ) :
    iteratePMF row initial (steps + 1) =
      (iteratePMF row initial steps).bind row := rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The independently iterated marginals form a semigroup. -/
theorem iteratePMF_add (row : State → PMF State) (initial : State)
    (first second : ℕ) :
    iteratePMF row initial (first + second) =
      (iteratePMF row initial first).bind
        (fun middle ↦ iteratePMF row middle second) := by
  induction second with
  | zero => simp [iteratePMF]
  | succ second ih =>
      rw [Nat.add_succ, iteratePMF_succ, ih]
      simp only [iteratePMF_succ, PMF.bind_bind]

/-- Mass of a predicate under a finite PMF. -/
noncomputable def predicateMass (predicate : State → Prop)
    (distribution : PMF State) : ℝ≥0∞ :=
  distribution.toMeasure {state | predicate state}

omit [Nonempty State] [DecidableEq State] in
theorem predicateMass_add_compl (predicate : State → Prop)
    (distribution : PMF State) :
    predicateMass predicate distribution +
        predicateMass (fun state ↦ ¬ predicate state) distribution = 1 := by
  have hmeasurable : MeasurableSet {state : State | predicate state} :=
    (Set.to_countable {state : State | predicate state}).measurableSet
  have hcomplement : {state : State | ¬ predicate state} =
      {state : State | predicate state}ᶜ := by
    ext state
    simp
  rw [predicateMass, predicateMass, hcomplement]
  exact prob_add_prob_compl hmeasurable

omit [Nonempty State] [DecidableEq State] in
theorem predicateMass_le_one (predicate : State → Prop)
    (distribution : PMF State) :
    predicateMass predicate distribution ≤ 1 := by
  have h := predicateMass_add_compl predicate distribution
  exact (self_le_add_right (predicateMass predicate distribution)
    (predicateMass (fun state ↦ ¬ predicate state) distribution)).trans_eq h

omit [Nonempty State] [DecidableEq State] in
theorem predicateMass_pure_of {predicate : State → Prop} {state : State}
    (hpredicate : predicate state) :
    predicateMass predicate (PMF.pure state) = 1 := by
  classical
  have hmeasurable : MeasurableSet {candidate : State | predicate candidate} :=
    (Set.to_countable {candidate : State | predicate candidate}).measurableSet
  rw [predicateMass, PMF.toMeasure_pure_apply state _ hmeasurable]
  simp [hpredicate]

omit [Nonempty State] [DecidableEq State] in
theorem predicateMass_pure_of_not {predicate : State → Prop} {state : State}
    (hpredicate : ¬ predicate state) :
    predicateMass predicate (PMF.pure state) = 0 := by
  classical
  have hmeasurable : MeasurableSet {candidate : State | predicate candidate} :=
    (Set.to_countable {candidate : State | predicate candidate}).measurableSet
  rw [predicateMass, PMF.toMeasure_pure_apply state _ hmeasurable]
  simp [hpredicate]

/-! ## Honest finite-block progress data -/

/-- A uniform full-block absorption certificate on a preserved domain.

`epsilon` is a probability, not a raw transition rate.  In a concrete finite
chain it can be obtained by lower-bounding every atom of one exact terminal
path and multiplying those atom bounds through `blockLength` steps. -/
structure Certificate (row : State → PMF State)
    (Good Terminal : State → Prop) where
  blockLength : ℕ
  blockLength_pos : 0 < blockLength
  epsilon : ℝ≥0∞
  epsilon_pos : 0 < epsilon
  epsilon_le_one : epsilon ≤ 1
  terminal_absorbing : ∀ state, Terminal state → row state = PMF.pure state
  good_closed : ∀ {state next},
    Good state → 0 < row state next → Good next
  block_success : ∀ state,
    Good state → ¬ Terminal state →
      epsilon ≤ predicateMass Terminal
        (iteratePMF row state blockLength)

namespace Certificate

variable {row : State → PMF State} {Good Terminal : State → Prop}
    (certificate : Certificate row Good Terminal)

/-- Failure ratio for one certified block. -/
def failureRatio : ℝ≥0∞ := 1 - certificate.epsilon

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem failureRatio_lt_one : certificate.failureRatio < 1 := by
  unfold failureRatio
  exact ENNReal.sub_lt_self (by simp) (by simp)
    certificate.epsilon_pos.ne'

include certificate in
omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem iteratePMF_terminal (state : State) (hterminal : Terminal state) :
    ∀ steps, iteratePMF row state steps = PMF.pure state := by
  intro steps
  induction steps with
  | zero => rfl
  | succ steps ih =>
      rw [iteratePMF_succ, ih, PMF.pure_bind,
        Certificate.terminal_absorbing certificate state hterminal]

include certificate in
omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem row_zero_of_good_of_not_good {state next : State}
    (hgood : Good state) (hnext : ¬ Good next) :
    row state next = 0 := by
  by_contra hne
  exact hnext (Certificate.good_closed certificate hgood
    (pos_iff_ne_zero.mpr hne))

include certificate in
omit [Fintype State] [Nonempty State]
    [MeasurableSingletonClass State] in
theorem iteratePMF_zero_of_good_of_not_good {state : State}
    (hgood : Good state) :
    ∀ steps next, ¬ Good next → iteratePMF row state steps next = 0 := by
  intro steps
  induction steps with
  | zero =>
      intro next hnext
      by_cases hEq : next = state
      · exact False.elim (hnext (hEq ▸ hgood))
      · simp [iteratePMF, PMF.pure_apply, hEq]
  | succ steps ih =>
      intro next hnext
      rw [iteratePMF_succ, PMF.bind_apply]
      rw [ENNReal.tsum_eq_zero]
      intro middle
      by_cases hmiddle : Good middle
      · rw [row_zero_of_good_of_not_good certificate hmiddle hnext]
        simp
      · rw [ih middle hmiddle]
        simp

omit [Nonempty State] [DecidableEq State] in
theorem block_survival_le_failureRatio (state : State)
    (hgood : Good state) :
    predicateMass (fun next ↦ ¬ Terminal next)
        (iteratePMF row state certificate.blockLength) ≤
      certificate.failureRatio := by
  by_cases hterminal : Terminal state
  · rw [iteratePMF_terminal certificate state hterminal]
    have hnot : ¬ (fun next ↦ ¬ Terminal next) state :=
      not_not_intro hterminal
    have hpure : predicateMass (fun next ↦ ¬ Terminal next)
        (PMF.pure state) = 0 :=
      predicateMass_pure_of_not (State := State) hnot
    rw [hpure]
    exact bot_le
  · apply ENNReal.le_sub_of_add_le_left
      (ne_of_lt (lt_of_le_of_lt certificate.epsilon_le_one ENNReal.one_lt_top))
    calc
      certificate.epsilon +
          predicateMass (fun next ↦ ¬ Terminal next)
            (iteratePMF row state certificate.blockLength) ≤
          predicateMass Terminal
              (iteratePMF row state certificate.blockLength) +
            predicateMass (fun next ↦ ¬ Terminal next)
              (iteratePMF row state certificate.blockLength) :=
        add_le_add
          (Certificate.block_success certificate state hgood hterminal) le_rfl
      _ = 1 := predicateMass_add_compl Terminal _

omit [Nonempty State] in
/-- One certified block contracts nonterminal mass for every good-supported
distribution. -/
theorem predicateMass_bind_block_le
    (distribution : PMF State)
    (hsupport : ∀ state, ¬ Good state → distribution state = 0) :
    predicateMass (fun next ↦ ¬ Terminal next)
        (distribution.bind
          (fun state ↦ iteratePMF row state certificate.blockLength)) ≤
      predicateMass (fun state ↦ ¬ Terminal state) distribution *
        certificate.failureRatio := by
  classical
  unfold predicateMass
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq, PMF.bind_apply, tsum_fintype]
  calc
    ∑ next : State,
        (if ¬ Terminal next then
          ∑ state : State,
            distribution state *
              iteratePMF row state certificate.blockLength next else 0) =
        ∑ next : State,
          ∑ state : State,
            (if ¬ Terminal next then
              distribution state *
                iteratePMF row state certificate.blockLength next else 0) := by
          apply Finset.sum_congr rfl
          intro next _
          by_cases hnext : Terminal next <;> simp [hnext]
    _ = ∑ state : State,
        ∑ next : State,
          (if ¬ Terminal next then
            distribution state *
              iteratePMF row state certificate.blockLength next else 0) :=
      Finset.sum_comm
    _ ≤ ∑ state : State,
          (if ¬ Terminal state then
            distribution state * certificate.failureRatio else 0) := by
          apply Finset.sum_le_sum
          intro state _
          by_cases hgood : Good state
          · by_cases hterminal : Terminal state
            · simp only [hterminal, not_true_eq_false, if_false]
              rw [iteratePMF_terminal certificate state hterminal]
              have hzero :
                  (∑ next : State,
                    if ¬ Terminal next then
                      distribution state * PMF.pure state next else 0) = 0 := by
                apply Finset.sum_eq_zero
                intro next _
                by_cases heq : next = state
                · subst next
                  simp [hterminal]
                · simp [heq]
              rw [hzero]
            · simp only [hterminal, not_false_eq_true, if_true]
              calc
                ∑ next : State,
                    (if ¬ Terminal next then
                      distribution state *
                        iteratePMF row state certificate.blockLength next else 0) =
                    distribution state *
                      predicateMass (fun next ↦ ¬ Terminal next)
                        (iteratePMF row state certificate.blockLength) := by
                          rw [predicateMass, PMF.toMeasure_apply_fintype,
                            Finset.mul_sum]
                          simp only [Set.indicator_apply, Set.mem_setOf_eq]
                          apply Finset.sum_congr rfl
                          intro next _
                          by_cases hnext : Terminal next <;> simp [hnext]
                _ ≤ distribution state * certificate.failureRatio :=
                  mul_le_mul_right
                    (block_survival_le_failureRatio certificate state hgood) _
          · rw [hsupport state hgood]
            simp
    _ = (∑ state : State,
          if ¬ Terminal state then distribution state else 0) *
          certificate.failureRatio := by
            rw [Finset.sum_mul]
            apply Finset.sum_congr rfl
            intro state _
            by_cases hterminal : Terminal state <;> simp [hterminal]

include certificate in
omit [Fintype State] [Nonempty State]
    [MeasurableSingletonClass State] in
theorem iteratePMF_good_support {initial : State} (hgood : Good initial) :
    ∀ steps state, ¬ Good state →
      iteratePMF row initial steps state = 0 := by
  intro steps state hstate
  exact iteratePMF_zero_of_good_of_not_good certificate hgood steps state hstate

include certificate in
omit [Nonempty State] in
/-- Survival mass cannot increase after any number of additional sampled
steps, because terminal states are absorbing. -/
theorem survival_antitone_steps {initial : State}
    (first extra : ℕ) :
    predicateMass (fun state ↦ ¬ Terminal state)
        (iteratePMF row initial (first + extra)) ≤
      predicateMass (fun state ↦ ¬ Terminal state)
        (iteratePMF row initial first) := by
  classical
  rw [iteratePMF_add]
  unfold predicateMass
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq, PMF.bind_apply, tsum_fintype]
  calc
    ∑ next : State,
        (if ¬ Terminal next then
          ∑ state : State,
            iteratePMF row initial first state *
              iteratePMF row state extra next else 0) =
        ∑ next : State,
          ∑ state : State,
            (if ¬ Terminal next then
              iteratePMF row initial first state *
                iteratePMF row state extra next else 0) := by
          apply Finset.sum_congr rfl
          intro next _
          by_cases hnext : Terminal next <;> simp [hnext]
    _ = ∑ state : State,
        ∑ next : State,
          (if ¬ Terminal next then
            iteratePMF row initial first state *
              iteratePMF row state extra next else 0) := Finset.sum_comm
    _ ≤ ∑ state : State,
          (if ¬ Terminal state then
            iteratePMF row initial first state else 0) := by
          apply Finset.sum_le_sum
          intro state _
          by_cases hterminal : Terminal state
          · simp only [hterminal, not_true_eq_false, if_false]
            rw [iteratePMF_terminal certificate state hterminal]
            have hzero :
                (∑ next : State,
                  if ¬ Terminal next then
                    iteratePMF row initial first state *
                      PMF.pure state next else 0) = 0 := by
              apply Finset.sum_eq_zero
              intro next _
              by_cases heq : next = state
              · subst next
                simp [hterminal]
              · simp [heq]
            rw [hzero]
          · simp only [hterminal, not_false_eq_true, if_true]
            calc
              ∑ next : State,
                  (if ¬ Terminal next then
                    iteratePMF row initial first state *
                      iteratePMF row state extra next else 0) =
                  iteratePMF row initial first state *
                    predicateMass (fun next ↦ ¬ Terminal next)
                      (iteratePMF row state extra) := by
                        rw [predicateMass, PMF.toMeasure_apply_fintype,
                          Finset.mul_sum]
                        simp only [Set.indicator_apply, Set.mem_setOf_eq]
                        apply Finset.sum_congr rfl
                        intro next _
                        by_cases hnext : Terminal next <;> simp [hnext]
              _ ≤ iteratePMF row initial first state * 1 :=
                mul_le_mul_right (predicateMass_le_one _ _) _
              _ = iteratePMF row initial first state := mul_one _
    _ = _ := rfl

omit [Nonempty State] in
/-- Every certified block multiplies survival by at most `failureRatio`. -/
theorem survival_add_block_le {initial : State} (hgood : Good initial)
    (steps : ℕ) :
    predicateMass (fun state ↦ ¬ Terminal state)
        (iteratePMF row initial (steps + certificate.blockLength)) ≤
      predicateMass (fun state ↦ ¬ Terminal state)
          (iteratePMF row initial steps) * certificate.failureRatio := by
  rw [iteratePMF_add]
  apply predicateMass_bind_block_le certificate
  exact iteratePMF_good_support certificate hgood steps

omit [Nonempty State] in
/-- Geometric failure tail at exact block boundaries. -/
theorem survival_blocks_le_pow {initial : State} (hgood : Good initial)
    (blocks : ℕ) :
    predicateMass (fun state ↦ ¬ Terminal state)
        (iteratePMF row initial (blocks * certificate.blockLength)) ≤
      certificate.failureRatio ^ blocks := by
  induction blocks with
  | zero =>
      simpa [iteratePMF] using
        (predicateMass_le_one (fun state ↦ ¬ Terminal state)
          (PMF.pure initial))
  | succ blocks ih =>
      rw [Nat.succ_mul]
      exact (survival_add_block_le certificate hgood
        (blocks * certificate.blockLength)).trans
          (mul_le_mul_left ih certificate.failureRatio) |>.trans_eq
            (pow_succ certificate.failureRatio blocks).symm

omit [Nonempty State] in
/-- Tail at every sampled clock time.  Division here is Euclidean division by
the positive block length, not raw-record count. -/
theorem survival_le_pow_div {initial : State} (hgood : Good initial)
    (steps : ℕ) :
    predicateMass (fun state ↦ ¬ Terminal state)
        (iteratePMF row initial steps) ≤
      certificate.failureRatio ^ (steps / certificate.blockLength) := by
  let blocks := steps / certificate.blockLength
  let remainder := steps % certificate.blockLength
  have hdecomp : steps = blocks * certificate.blockLength + remainder := by
    simpa [blocks, remainder, Nat.add_comm, Nat.mul_comm] using
      (Nat.mod_add_div steps certificate.blockLength).symm
  calc
    predicateMass (fun state ↦ ¬ Terminal state)
        (iteratePMF row initial steps) =
        predicateMass (fun state ↦ ¬ Terminal state)
          (iteratePMF row initial
            (blocks * certificate.blockLength + remainder)) := by rw [hdecomp]
    _ ≤ predicateMass (fun state ↦ ¬ Terminal state)
          (iteratePMF row initial (blocks * certificate.blockLength)) :=
      survival_antitone_steps certificate
        (blocks * certificate.blockLength) remainder
    _ ≤ certificate.failureRatio ^ blocks :=
      survival_blocks_le_pow certificate hgood blocks
    _ = certificate.failureRatio ^ (steps / certificate.blockLength) := rfl

/-- Tail-sum expectation of the absorption clock.  The concrete trajectory
bridge below identifies this as an upper bound for the true hitting-time
lintegral. -/
def expectedClockTail (initial : State) : ℝ≥0∞ :=
  ∑' steps : ℕ,
    predicateMass (fun state ↦ ¬ Terminal state)
      (iteratePMF row initial steps)

omit [Nonempty State] in
/-- Explicit expected sampled-clock bound. -/
theorem expectedClockTail_le {initial : State} (hgood : Good initial) :
    expectedClockTail (row := row) (Terminal := Terminal) initial ≤
      (certificate.blockLength : ℝ≥0∞) *
        (1 - certificate.failureRatio)⁻¹ := by
  letI : NeZero certificate.blockLength :=
    ⟨Nat.ne_of_gt certificate.blockLength_pos⟩
  calc
    expectedClockTail (row := row) (Terminal := Terminal) initial ≤
        ∑' steps : ℕ,
          certificate.failureRatio ^
            (steps / certificate.blockLength) := by
              exact ENNReal.tsum_le_tsum fun steps ↦
                survival_le_pow_div certificate hgood steps
    _ = ∑' pair : ℕ × Fin certificate.blockLength,
          certificate.failureRatio ^ pair.1 := by
            rw [← (Nat.divModEquiv certificate.blockLength).tsum_eq]
            rfl
    _ = ∑' blocks : ℕ,
          ∑' remainder : Fin certificate.blockLength,
            certificate.failureRatio ^ blocks := by
              exact ENNReal.tsum_prod'
    _ = ∑' blocks : ℕ,
          ∑ remainder : Fin certificate.blockLength,
            certificate.failureRatio ^ blocks := by
              congr 1
              funext blocks
              rw [tsum_fintype]
    _ = ∑' blocks : ℕ,
          (certificate.blockLength : ℝ≥0∞) *
            certificate.failureRatio ^ blocks := by
              congr 1
              funext blocks
              simp
    _ = (certificate.blockLength : ℝ≥0∞) *
          ∑' blocks : ℕ, certificate.failureRatio ^ blocks := by
            rw [ENNReal.tsum_mul_left]
    _ = (certificate.blockLength : ℝ≥0∞) *
          (1 - certificate.failureRatio)⁻¹ := by
            rw [ENNReal.tsum_geometric]

include certificate in
omit [Nonempty State] in
theorem expectedClockTail_lt_top {initial : State} (hgood : Good initial) :
    expectedClockTail (row := row) (Terminal := Terminal) initial < ∞ := by
  refine lt_of_le_of_lt (expectedClockTail_le certificate hgood) ?_
  apply ENNReal.mul_lt_top
  · simp
  · exact ENNReal.inv_lt_top.mpr
      (tsub_pos_iff_lt.mpr (failureRatio_lt_one certificate))

end Certificate

/-! ## Fixed-budget adaptive-process trajectory bridge -/

open FiniteRecordBudgetAdaptiveProcess
open FiniteOscillatorFluctuationTheorem

variable {Phase Action Coupling : Type*}
variable [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
variable [Fintype Action] [DecidableEq Action]

instance jointStateNonempty (budget : ℕ) :
    Nonempty (JointState Phase Action budget) :=
  ⟨{ history := ExactHistory.root
     phase := Classical.choice (inferInstance : Nonempty Phase) }⟩

abbrev AdaptiveState (Phase Action : Type*) (budget : ℕ) :=
  JointState Phase Action budget

/-- State marginal of the policy row after a sampled clock horizon. -/
noncomputable def adaptiveStatePMF {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : AdaptiveState Phase Action budget) (steps : ℕ) :
    PMF (AdaptiveState Phase Action budget) :=
  iteratePMF (policyRow law) initial steps

theorem adaptiveFinitePathPMF_map_terminalState {budget steps : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : AdaptiveState Phase Action budget) :
    (adaptiveFinitePathPMF law initial steps).map terminalState =
      adaptiveStatePMF law initial steps := by
  induction steps with
  | zero =>
      rw [adaptiveFinitePathPMF, finitePathPMF, PMF.pure_map,
        adaptiveStatePMF, iteratePMF]
      rfl
  | succ steps ih =>
      rw [adaptiveFinitePathPMF, finitePathPMF, PMF.map_bind,
        adaptiveStatePMF, iteratePMF_succ]
      calc
        (finitePathPMF (policyRow law) initial steps).bind
            (fun path ↦
              ((policyRow law (terminalState path)).map
                (snocPath path)).map terminalState) =
            (finitePathPMF (policyRow law) initial steps).bind
              (fun path ↦ policyRow law (terminalState path)) := by
                apply congrArg
                funext path
                rw [PMF.map_comp]
                have hcomp : terminalState ∘ snocPath path = id := by
                  funext next
                  exact terminalState_snocPath path next
                rw [hcomp, PMF.map_id]
        _ = ((finitePathPMF (policyRow law) initial steps).map
              terminalState).bind (policyRow law) := by
                rw [PMF.bind_map]
                rfl
        _ = (iteratePMF (policyRow law) initial steps).bind
              (policyRow law) := by
                have hih :
                    (finitePathPMF (policyRow law) initial steps).map
                        terminalState =
                      iteratePMF (policyRow law) initial steps := by
                  simpa [adaptiveFinitePathPMF, adaptiveStatePMF] using ih
                rw [hih]

/-- Exact coordinate marginal of the fixed-budget Ionescu--Tulcea skeleton. -/
theorem trajectoryMeasure_map_coordinate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : AdaptiveState Phase Action budget) (steps : ℕ) :
    Measure.map (fun skeleton ↦ skeleton steps)
        (trajectoryMeasure law initial) =
      (adaptiveStatePMF law initial steps).toMeasure := by
  have hpref := trajectoryMeasure_map_finiteSkeletonPrefix law initial steps
  have hterminal :
      (fun skeleton : ℕ → AdaptiveState Phase Action budget ↦ skeleton steps) =
        terminalState ∘ finiteSkeletonPrefix steps := by
    funext skeleton
    rfl
  have hterminalMeasurable : Measurable
      (terminalState : FinitePath (AdaptiveState Phase Action budget) steps →
        AdaptiveState Phase Action budget) :=
    measurable_pi_apply (Fin.last steps)
  rw [hterminal]
  rw [← Measure.map_map hterminalMeasurable
    (measurable_finiteSkeletonPrefix steps)]
  rw [hpref]
  calc
    Measure.map terminalState
        (adaptiveFinitePathPMF law initial steps).toMeasure =
        ((adaptiveFinitePathPMF law initial steps).map terminalState).toMeasure :=
      by
        ext measurableSet hmeasurableSet : 1
        rw [PMF.toMeasure_map_apply _ _ _ hterminalMeasurable hmeasurableSet,
          Measure.map_apply hterminalMeasurable hmeasurableSet]
    _ = (adaptiveStatePMF law initial steps).toMeasure :=
      congrArg PMF.toMeasure
        (adaptiveFinitePathPMF_map_terminalState law initial)

/-- Nonterminal coordinate probability equals the independently iterated
survival mass. -/
theorem trajectory_nonterminal_coordinate_exact {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : AdaptiveState Phase Action budget) (steps : ℕ) :
    trajectoryMeasure law initial
        {skeleton | ¬ (skeleton steps).history.Terminal} =
      predicateMass (fun state : AdaptiveState Phase Action budget ↦
          ¬ state.history.Terminal)
        (adaptiveStatePMF law initial steps) := by
  have hmap := trajectoryMeasure_map_coordinate law initial steps
  have hmeas : MeasurableSet
      {state : AdaptiveState Phase Action budget | ¬ state.history.Terminal} :=
    MeasurableSet.of_discrete
  have := congrArg
    (fun measure : Measure (AdaptiveState Phase Action budget) ↦
      measure {state | ¬ state.history.Terminal}) hmap
  rw [Measure.map_apply (measurable_pi_apply steps) hmeas] at this
  simpa only [predicateMass, Set.preimage_setOf_eq] using this

/-- True first terminal hitting clock of the all-time discrete skeleton. -/
noncomputable def completionClock {budget : ℕ}
    (skeleton : ℕ → AdaptiveState Phase Action budget) : ℕ∞ :=
  hittingAfter (fun steps path ↦ path steps)
    {state | state.history.Terminal} 0 skeleton

omit [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
    [Fintype Action] [DecidableEq Action] in
/-- The first-completion clock is a genuine extended-natural random variable
on the discrete skeleton path space. -/
theorem measurable_completionClock {budget : ℕ} : Measurable
    (completionClock : (ℕ → AdaptiveState Phase Action budget) → ℕ∞) := by
  let filtration : Filtration ℕ
      (inferInstance : MeasurableSpace
        (ℕ → AdaptiveState Phase Action budget)) :=
    Filtration.const ℕ
      (inferInstance : MeasurableSpace
        (ℕ → AdaptiveState Phase Action budget)) le_rfl
  have hadapted : Adapted filtration
      (fun steps (skeleton : ℕ → AdaptiveState Phase Action budget) ↦
        skeleton steps) := by
    intro steps
    change Measurable
      (fun skeleton : ℕ → AdaptiveState Phase Action budget ↦ skeleton steps)
    exact measurable_pi_apply steps
  have hterminal : MeasurableSet
      {state : AdaptiveState Phase Action budget |
        state.history.Terminal} := MeasurableSet.of_discrete
  have hstopping := hadapted.isStoppingTime_hittingAfter (n := 0) hterminal
  rw [ENat.measurable_iff]
  intro steps
  change MeasurableSet
    {skeleton : ℕ → AdaptiveState Phase Action budget |
      completionClock skeleton = (steps : ℕ∞)}
  have heq := hstopping.measurableSet_eq steps
  have hambient := filtration.le steps _ heq
  convert hambient using 1

omit [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
    [Fintype Action] [DecidableEq Action] in
/-- Coercing the measurable completion clock to `ENNReal` preserves
measurability, so its lintegral is formally an expectation of a random
variable. -/
theorem measurable_completionClock_toENNReal {budget : ℕ} : Measurable
    (fun skeleton : ℕ → AdaptiveState Phase Action budget ↦
      (completionClock skeleton : ℝ≥0∞)) :=
  (Measurable.of_discrete : Measurable (fun clock : ℕ∞ ↦ (clock : ℝ≥0∞))).comp
    measurable_completionClock

omit [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
    [Fintype Action] [DecidableEq Action] in
/-- Missing terminality by time `steps` implies that the coordinate at
`steps` is nonterminal.  This is pointwise and needs no support claim. -/
theorem completionClock_gt_subset_nonterminal {budget steps : ℕ} :
    {skeleton : ℕ → AdaptiveState Phase Action budget |
        (steps : ℕ∞) < completionClock skeleton} ⊆
      {skeleton | ¬ (skeleton steps).history.Terminal} := by
  intro skeleton hclock hterminal
  exact notMem_of_lt_hittingAfter hclock (Nat.zero_le steps) hterminal

/-- One unit of sampled-clock occupation when the named coordinate remains
nonterminal.  The internal classical choice is sealed behind this definition
so theorem statements do not carry accidental `DecidablePred` parameters. -/
noncomputable def nonterminalClockIndicator {budget : ℕ} (steps : ℕ)
    (skeleton : ℕ → AdaptiveState Phase Action budget) : ℝ≥0∞ := by
  classical
  exact if ¬ (skeleton steps).history.Terminal then 1 else 0

omit [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
    [Fintype Action] [DecidableEq Action] in
/-- Pointwise occupation bound for the true first terminal clock.  The right
side counts sampled clock coordinates, not available record slots. -/
theorem completionClock_toENNReal_le_nonterminal_tsum {budget : ℕ}
    (skeleton : ℕ → AdaptiveState Phase Action budget) :
    (completionClock skeleton : ℝ≥0∞) ≤
      ∑' steps : ℕ, nonterminalClockIndicator steps skeleton := by
  classical
  by_cases htop : completionClock skeleton = ⊤
  · have hall (steps : ℕ) : ¬ (skeleton steps).history.Terminal := by
      change hittingAfter (fun steps path ↦ path steps)
        {state : AdaptiveState Phase Action budget | state.history.Terminal}
          0 skeleton = ⊤ at htop
      exact (hittingAfter_eq_top_iff.mp htop) steps (Nat.zero_le steps)
    have hfunctions :
        (fun steps : ℕ ↦ nonterminalClockIndicator steps skeleton) =
          fun _ : ℕ ↦ (1 : ℝ≥0∞) := by
      funext steps
      simp [nonterminalClockIndicator, hall steps]
    rw [htop, ENat.toENNReal_top, hfunctions,
      ENNReal.tsum_const_eq_top_of_ne_zero one_ne_zero]
  · obtain ⟨clock, hclock⟩ := ENat.ne_top_iff_exists.mp htop
    calc
      (completionClock skeleton : ℝ≥0∞) = (clock : ℝ≥0∞) := by
        rw [← hclock]
        simp
      _ = ∑ steps ∈ Finset.range clock, (1 : ℝ≥0∞) := by simp
      _ = ∑ steps ∈ Finset.range clock,
          nonterminalClockIndicator steps skeleton := by
            apply Finset.sum_congr rfl
            intro steps hsteps
            have hltNat : steps < clock := Finset.mem_range.mp hsteps
            have hlt : (steps : ℕ∞) < completionClock skeleton := by
              rw [← hclock]
              exact_mod_cast hltNat
            have hnonterminal : ¬ (skeleton steps).history.Terminal :=
              completionClock_gt_subset_nonterminal hlt
            simp only [nonterminalClockIndicator, hnonterminal,
              not_false_eq_true, if_true]
      _ ≤ ∑' steps : ℕ, nonterminalClockIndicator steps skeleton :=
        ENNReal.sum_le_tsum (Finset.range clock)

/-- The actual completion-clock lintegral is bounded by the independently
iterated nonterminal occupation sum.  This is the semantic bridge that makes
`expectedClockTail` an honest expected-time certificate. -/
theorem completionClock_lintegral_le_expectedClockTail {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : AdaptiveState Phase Action budget) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞) ∂trajectoryMeasure law initial ≤
      Certificate.expectedClockTail (row := policyRow law)
        (Terminal := fun state : AdaptiveState Phase Action budget ↦
          state.history.Terminal) initial := by
  classical
  have hmeasurable (steps : ℕ) :
      Measurable (nonterminalClockIndicator (Phase := Phase) (Action := Action)
        (budget := budget) steps) := by
    change Measurable (fun skeleton : ℕ → AdaptiveState Phase Action budget ↦
      if ¬ (skeleton steps).history.Terminal then (1 : ℝ≥0∞) else 0)
    exact (Measurable.of_discrete : Measurable
      (fun state : AdaptiveState Phase Action budget ↦
        if ¬ state.history.Terminal then (1 : ℝ≥0∞) else 0)).comp
          (measurable_pi_apply steps)
  have hset (steps : ℕ) : MeasurableSet
      {skeleton : ℕ → AdaptiveState Phase Action budget |
        ¬ (skeleton steps).history.Terminal} :=
    (MeasurableSet.of_discrete : MeasurableSet
      {state : AdaptiveState Phase Action budget |
        ¬ state.history.Terminal}).preimage (measurable_pi_apply steps)
  calc
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞) ∂trajectoryMeasure law initial ≤
        ∫⁻ skeleton, ∑' steps : ℕ,
          nonterminalClockIndicator steps skeleton
            ∂trajectoryMeasure law initial :=
      lintegral_mono completionClock_toENNReal_le_nonterminal_tsum
    _ = ∑' steps : ℕ,
        ∫⁻ skeleton, nonterminalClockIndicator steps skeleton
          ∂trajectoryMeasure law initial :=
      lintegral_tsum fun steps ↦ (hmeasurable steps).aemeasurable
    _ = ∑' steps : ℕ,
        trajectoryMeasure law initial {skeleton |
          ¬ (skeleton steps).history.Terminal} := by
      congr 1
      funext steps
      have hindicator : nonterminalClockIndicator (budget := budget) steps =
          {skeleton : ℕ → AdaptiveState Phase Action budget |
            ¬ (skeleton steps).history.Terminal}.indicator 1 := by
        funext skeleton
        by_cases hterminal : (skeleton steps).history.Terminal <;>
          simp [nonterminalClockIndicator, hterminal]
      rw [hindicator, lintegral_indicator_one (hset steps)]
    _ = Certificate.expectedClockTail (row := policyRow law)
        (Terminal := fun state : AdaptiveState Phase Action budget ↦
          state.history.Terminal) initial := by
      unfold Certificate.expectedClockTail
      congr 1
      funext steps
      exact trajectory_nonterminal_coordinate_exact law initial steps

/-- A quantitative true expected-clock bound for every certified adaptive row. -/
theorem completionClock_lintegral_le_of_certificate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal))
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞) ∂trajectoryMeasure law initial ≤
      (certificate.blockLength : ℝ≥0∞) *
        (1 - certificate.failureRatio)⁻¹ :=
  (completionClock_lintegral_le_expectedClockTail law initial).trans
    (Certificate.expectedClockTail_le certificate hgood)

/-- In particular, the true completion clock has finite expectation. -/
theorem completionClock_lintegral_lt_top_of_certificate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal))
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞) ∂trajectoryMeasure law initial < ∞ :=
  lt_of_le_of_lt (completionClock_lintegral_le_expectedClockTail law initial)
    (Certificate.expectedClockTail_lt_top certificate hgood)

/-- A certified fixed-budget row reaches full raw-record capacity almost
surely from every nominated good initial state. -/
theorem trajectory_eventually_terminal_of_certificate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal))
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial) :
    trajectoryMeasure law initial
      {skeleton | completionClock skeleton = ⊤} = 0 := by
  let never := {skeleton : ℕ → AdaptiveState Phase Action budget |
    completionClock skeleton = ⊤}
  have hle (blocks : ℕ) :
      trajectoryMeasure law initial never ≤
        certificate.failureRatio ^ blocks := by
    calc
      trajectoryMeasure law initial never ≤
          trajectoryMeasure law initial
            {skeleton |
              ¬ (skeleton (blocks * certificate.blockLength)).history.Terminal} := by
                apply measure_mono
                intro skeleton hnever
                apply completionClock_gt_subset_nonterminal
                change completionClock skeleton = ⊤ at hnever
                change (blocks * certificate.blockLength : ℕ∞) <
                  completionClock skeleton
                rw [hnever]
                exact WithTop.mul_lt_top (ENat.coe_lt_top _)
                  (ENat.coe_lt_top _)
      _ = predicateMass
          (fun state : AdaptiveState Phase Action budget ↦
            ¬ state.history.Terminal)
          (adaptiveStatePMF law initial
            (blocks * certificate.blockLength)) :=
              trajectory_nonterminal_coordinate_exact law initial _
      _ ≤ certificate.failureRatio ^ blocks :=
        Certificate.survival_blocks_le_pow certificate hgood blocks
  change trajectoryMeasure law initial never = 0
  apply le_antisymm ?_ bot_le
  have htend := ENNReal.tendsto_pow_atTop_nhds_zero_of_lt_one
    (Certificate.failureRatio_lt_one certificate)
  have hzero : trajectoryMeasure law initial never ≤ 0 :=
    le_of_tendsto_of_tendsto' tendsto_const_nhds htend hle
  exact hzero

def finiteBlockAbsorptionScope : String :=
  "finite homogeneous PMF row; independently iterated state marginals; preserved good domain; explicit positive full-block terminal minorization; geometric nonterminal tail at block boundaries and at every sampled clock time; explicit finite tail-sum bound blockLength/(1-failureRatio); fixed-budget adaptive-process coordinate marginals identified with the existing Ionescu--Tulcea trajectory; true first-terminal clock is finite almost surely; sampled discrete clock steps remain distinct from application progress counters; no claim that a single positive cylinder implies recurrence, no all-raw-state progress, cross-budget projectivity, continuous physical time, nonexplosion, or runtime conformance"

end

end FiniteBlockAbsorption

end Foundation.Rung0

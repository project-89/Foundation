/-
Rung 0 -- quantitative absorption from ranked local progress.

This module replaces a one-shot terminal minorization by a weaker and more
useful hypothesis: on a preserved good domain, a natural-valued rank never
increases, rank zero is exactly terminal, and every nonterminal state has a
uniform positive chance of strictly decreasing rank during one fixed block.

The proof does not multiply the progress probabilities for all remaining
ranks.  It derives a one-block rank drift inequality, telescopes that drift,
and only then passes from block boundaries to every sampled clock time.  The
resulting expected completion bound is linear in the initial rank and in the
block length, and inverse-linear in the progress probability.
-/
import Foundation.Rung0_Substrate.FiniteBlockAbsorption

namespace Foundation.Rung0

open MeasureTheory Set
open scoped BigOperators ENNReal

namespace FiniteRankedProgressAbsorption

noncomputable section

open FiniteBlockAbsorption

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## Ranked progress data -/

/-- A fixed-block ranked-progress certificate.

`progressProbability` is a probability for a strict decrease of `rank` by
the end of one block.  It is not a raw rate and it is not a probability of
reaching the final terminal state.  Concrete clients should derive it from
an explicit local route. -/
structure Certificate (row : State → PMF State)
    (Good Terminal : State → Prop) (rank : State → ℕ) where
  blockLength : ℕ
  blockLength_pos : 0 < blockLength
  progressProbability : ℝ≥0∞
  progressProbability_pos : 0 < progressProbability
  progressProbability_le_one : progressProbability ≤ 1
  terminal_absorbing : ∀ state, Terminal state → row state = PMF.pure state
  good_closed : ∀ {state next},
    Good state → 0 < row state next → Good next
  rank_nonincrease : ∀ {state next},
    Good state → 0 < row state next → rank next ≤ rank state
  rank_zero_iff_terminal : ∀ {state},
    Good state → (rank state = 0 ↔ Terminal state)
  block_progress : ∀ state,
    Good state → ¬ Terminal state →
      progressProbability ≤
        predicateMass (fun next ↦ rank next < rank state)
          (iteratePMF row state blockLength)

namespace Certificate

variable {row : State → PMF State} {Good Terminal : State → Prop}
  {rank : State → ℕ}
  (certificate : Certificate row Good Terminal rank)

/-- Failure probability for one opportunity to decrease the current rank. -/
def failureRatio : ℝ≥0∞ := 1 - certificate.progressProbability

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem failureRatio_lt_one : certificate.failureRatio < 1 := by
  unfold failureRatio
  exact ENNReal.sub_lt_self (by simp) (by simp)
    certificate.progressProbability_pos.ne'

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
        certificate.terminal_absorbing state hterminal]

include certificate in
omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem row_zero_of_good_of_not_good {state next : State}
    (hgood : Good state) (hnext : ¬ Good next) :
    row state next = 0 := by
  by_contra hne
  exact hnext (certificate.good_closed hgood (pos_iff_ne_zero.mpr hne))

include certificate in
omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem row_zero_of_good_of_rank_lt {state next : State}
    (hgood : Good state) (hrank : rank state < rank next) :
    row state next = 0 := by
  by_contra hne
  exact (not_le_of_gt hrank)
    (certificate.rank_nonincrease hgood (pos_iff_ne_zero.mpr hne))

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
      by_cases heq : next = state
      · exact False.elim (hnext (heq ▸ hgood))
      · simp [iteratePMF, PMF.pure_apply, heq]
  | succ steps ih =>
      intro next hnext
      rw [iteratePMF_succ, PMF.bind_apply, ENNReal.tsum_eq_zero]
      intro middle
      by_cases hmiddle : Good middle
      · rw [row_zero_of_good_of_not_good certificate hmiddle hnext]
        simp
      · rw [ih middle hmiddle]
        simp

include certificate in
omit [Fintype State] [Nonempty State]
    [MeasurableSingletonClass State] in
/-- Positive iterated successors remain below their starting rank. -/
theorem iteratePMF_zero_of_good_of_rank_lt {state : State}
    (hgood : Good state) :
    ∀ steps next, rank state < rank next →
      iteratePMF row state steps next = 0 := by
  intro steps
  induction steps with
  | zero =>
      intro next hrank
      have hne : next ≠ state := by
        intro heq
        subst next
        exact (Nat.lt_irrefl _ hrank)
      simp [iteratePMF, PMF.pure_apply, hne]
  | succ steps ih =>
      intro next hnext
      rw [iteratePMF_succ, PMF.bind_apply, ENNReal.tsum_eq_zero]
      intro middle
      by_cases hmiddleGood : Good middle
      · by_cases hmiddleRank : rank middle ≤ rank state
        · have hlt : rank middle < rank next :=
            lt_of_le_of_lt hmiddleRank hnext
          rw [row_zero_of_good_of_rank_lt certificate hmiddleGood hlt]
          simp
        · have hlt : rank state < rank middle := Nat.lt_of_not_ge hmiddleRank
          rw [ih middle hlt]
          simp
      · rw [iteratePMF_zero_of_good_of_not_good certificate hgood
          steps middle hmiddleGood]
        simp

include certificate in
omit [Fintype State] [Nonempty State]
    [MeasurableSingletonClass State] in
theorem iteratePMF_good_support {initial : State} (hgood : Good initial) :
    ∀ steps state, ¬ Good state →
      iteratePMF row initial steps state = 0 :=
  iteratePMF_zero_of_good_of_not_good certificate hgood

/-! ## Rank moment and one-block drift -/

/-- Expected natural rank under a finite PMF, kept in `ENNReal` so it can be
compared directly with the completion-clock lintegral. -/
def rankMoment (distribution : PMF State) : ℝ≥0∞ :=
  ∑ state : State, distribution state * (rank state : ℝ≥0∞)

omit [Nonempty State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
@[simp]
theorem rankMoment_pure (state : State) :
    rankMoment (rank := rank) (PMF.pure state) = (rank state : ℝ≥0∞) := by
  classical
  simp [rankMoment, PMF.pure_apply]

omit [Nonempty State] [DecidableEq State] [MeasurableSpace State]
    [MeasurableSingletonClass State] in
/-- Tower identity for the rank moment of a PMF bind. -/
theorem rankMoment_bind (distribution : PMF State) (kernel : State → PMF State) :
    rankMoment (rank := rank) (distribution.bind kernel) =
      ∑ state : State,
        distribution state * rankMoment (rank := rank) (kernel state) := by
  classical
  unfold rankMoment
  simp only [PMF.bind_apply, tsum_fintype]
  calc
    ∑ next : State,
        (∑ state : State, distribution state * kernel state next) *
          (rank next : ℝ≥0∞) =
        ∑ next : State, ∑ state : State,
          (distribution state * kernel state next) *
            (rank next : ℝ≥0∞) := by
              apply Finset.sum_congr rfl
              intro next _
              rw [Finset.sum_mul]
    _ = ∑ state : State, ∑ next : State,
          (distribution state * kernel state next) *
            (rank next : ℝ≥0∞) := Finset.sum_comm
    _ = ∑ state : State,
          distribution state *
            ∑ next : State,
              kernel state next * (rank next : ℝ≥0∞) := by
              apply Finset.sum_congr rfl
              intro state _
              rw [Finset.mul_sum]
              apply Finset.sum_congr rfl
              intro next _
              rw [mul_assoc]

include certificate in
omit [Nonempty State] in
/-- At any horizon, the rank moment plus the probability of having strictly
decreased from the starting rank is at most that starting rank. -/
theorem rankMoment_add_strictMass_le (state : State) (hgood : Good state)
    (steps : ℕ) :
    rankMoment (rank := rank) (iteratePMF row state steps) +
        predicateMass (fun next ↦ rank next < rank state)
          (iteratePMF row state steps) ≤
      (rank state : ℝ≥0∞) := by
  classical
  unfold rankMoment predicateMass
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq]
  rw [← Finset.sum_add_distrib]
  calc
    ∑ next : State,
        (iteratePMF row state steps next * (rank next : ℝ≥0∞) +
          if rank next < rank state then
            iteratePMF row state steps next else 0) ≤
        ∑ next : State,
          iteratePMF row state steps next * (rank state : ℝ≥0∞) := by
            apply Finset.sum_le_sum
            intro next _
            by_cases hmass : iteratePMF row state steps next = 0
            · simp [hmass]
            · have hrank : rank next ≤ rank state := by
                by_contra hnot
                have hlt : rank state < rank next := Nat.lt_of_not_ge hnot
                exact hmass
                  (iteratePMF_zero_of_good_of_rank_lt certificate hgood
                    steps next hlt)
              by_cases hstrict : rank next < rank state
              · have hsucc : rank next + 1 ≤ rank state :=
                  Nat.succ_le_iff.mpr hstrict
                simp only [hstrict, if_true]
                calc
                  iteratePMF row state steps next * (rank next : ℝ≥0∞) +
                      iteratePMF row state steps next =
                      iteratePMF row state steps next *
                        ((rank next : ℝ≥0∞) + 1) := by
                          rw [mul_add, mul_one]
                  _ ≤ iteratePMF row state steps next *
                      (rank state : ℝ≥0∞) := by
                        apply mul_le_mul_right
                        exact_mod_cast hsucc
              · simp only [hstrict, if_false, add_zero]
                exact mul_le_mul_right (by exact_mod_cast hrank) _
    _ = (∑ next : State, iteratePMF row state steps next) *
          (rank state : ℝ≥0∞) := by rw [Finset.sum_mul]
    _ = (rank state : ℝ≥0∞) := by
      have htotal :
          (∑ next : State, iteratePMF row state steps next) = 1 := by
        simpa only [tsum_fintype] using
          (PMF.tsum_coe (iteratePMF row state steps))
      rw [htotal, one_mul]

omit [Nonempty State] in
/-- The certificate's progress probability produces an additive rank drift
for every good nonterminal starting state. -/
theorem state_block_drift (state : State) (hgood : Good state)
    (hnonterminal : ¬ Terminal state) :
    rankMoment (rank := rank)
          (iteratePMF row state certificate.blockLength) +
        certificate.progressProbability ≤
      (rank state : ℝ≥0∞) := by
  calc
    rankMoment (rank := rank)
          (iteratePMF row state certificate.blockLength) +
        certificate.progressProbability ≤
      rankMoment (rank := rank)
          (iteratePMF row state certificate.blockLength) +
        predicateMass (fun next ↦ rank next < rank state)
          (iteratePMF row state certificate.blockLength) :=
      add_le_add_right
        (certificate.block_progress state hgood hnonterminal) _
    _ ≤ (rank state : ℝ≥0∞) :=
      rankMoment_add_strictMass_le certificate state hgood _

omit [Nonempty State] in
/-- Averaging the pointwise drift over a good-supported distribution. -/
theorem rankMoment_bind_block_add_progress_le
    (distribution : PMF State)
    (hsupport : ∀ state, ¬ Good state → distribution state = 0) :
    rankMoment (rank := rank)
          (distribution.bind
            (fun state ↦ iteratePMF row state certificate.blockLength)) +
        certificate.progressProbability *
          predicateMass (fun state ↦ ¬ Terminal state) distribution ≤
      rankMoment (rank := rank) distribution := by
  classical
  rw [rankMoment_bind]
  unfold predicateMass rankMoment
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq]
  calc
    (∑ state : State,
        distribution state *
          rankMoment (rank := rank)
            (iteratePMF row state certificate.blockLength)) +
        certificate.progressProbability *
          (∑ state : State,
            if ¬ Terminal state then distribution state else 0) =
      ∑ state : State,
        (distribution state *
            rankMoment (rank := rank)
              (iteratePMF row state certificate.blockLength) +
          distribution state *
            (if ¬ Terminal state then
              certificate.progressProbability else 0)) := by
                rw [Finset.mul_sum, ← Finset.sum_add_distrib]
                apply Finset.sum_congr rfl
                intro state _
                by_cases hterminal : Terminal state <;>
                  simp [hterminal, mul_comm]
    _ ≤ ∑ state : State,
        distribution state * (rank state : ℝ≥0∞) := by
          apply Finset.sum_le_sum
          intro state _
          by_cases hgood : Good state
          · by_cases hterminal : Terminal state
            · have hrank : rank state = 0 :=
                (certificate.rank_zero_iff_terminal hgood).mpr hterminal
              rw [iteratePMF_terminal certificate state hterminal]
              simp [rankMoment, hterminal, hrank]
            · simp only [hterminal, not_false_eq_true, if_true]
              rw [← mul_add]
              exact mul_le_mul_right
                (state_block_drift certificate state hgood hterminal) _
          · rw [hsupport state hgood]
            simp

/-! ## A geometric wait at each fixed rank -/

omit [Nonempty State] [DecidableEq State] in
/-- One block started exactly at a positive rank leaves at most the failure
ratio on that same rank. -/
theorem sameRank_block_le_failureRatio (state : State) (hgood : Good state) :
    ¬ Terminal state →
    predicateMass (fun next ↦ rank next = rank state)
        (iteratePMF row state certificate.blockLength) ≤
      certificate.failureRatio := by
  intro hterminal
  have hprogress := certificate.block_progress state hgood hterminal
  have hcompl : predicateMass
        (fun next ↦ ¬ rank next < rank state)
        (iteratePMF row state certificate.blockLength) ≤
      certificate.failureRatio := by
    apply ENNReal.le_sub_of_add_le_left
      (ne_of_lt (lt_of_le_of_lt certificate.progressProbability_le_one
        ENNReal.one_lt_top))
    calc
      certificate.progressProbability +
          predicateMass (fun next ↦ ¬ rank next < rank state)
            (iteratePMF row state certificate.blockLength) ≤
        predicateMass (fun next ↦ rank next < rank state)
            (iteratePMF row state certificate.blockLength) +
          predicateMass (fun next ↦ ¬ rank next < rank state)
            (iteratePMF row state certificate.blockLength) :=
          add_le_add hprogress le_rfl
      _ = 1 := predicateMass_add_compl _ _
  exact (measure_mono (by
    intro next heq
    exact not_lt_of_ge (Nat.le_of_eq heq.symm))).trans hcompl

omit [Nonempty State] in
/-- A good-supported distribution which is already at or below `ceiling`
contracts its mass on exactly `ceiling` by one failure ratio per block. -/
theorem sameRankMass_bind_block_le (ceiling : ℕ) (hceiling : 0 < ceiling)
    (distribution : PMF State)
    (hgoodSupport : ∀ state, ¬ Good state → distribution state = 0)
    (hrankSupport : ∀ state, ceiling < rank state → distribution state = 0) :
    predicateMass (fun next ↦ rank next = ceiling)
        (distribution.bind
          (fun state ↦ iteratePMF row state certificate.blockLength)) ≤
      predicateMass (fun state ↦ rank state = ceiling) distribution *
        certificate.failureRatio := by
  classical
  unfold predicateMass
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq, PMF.bind_apply, tsum_fintype]
  calc
    ∑ next : State,
        (if rank next = ceiling then
          ∑ state : State,
            distribution state *
              iteratePMF row state certificate.blockLength next else 0) =
      ∑ next : State, ∑ state : State,
        (if rank next = ceiling then
          distribution state *
            iteratePMF row state certificate.blockLength next else 0) := by
              apply Finset.sum_congr rfl
              intro next _
              by_cases hnext : rank next = ceiling <;> simp [hnext]
    _ = ∑ state : State, ∑ next : State,
        (if rank next = ceiling then
          distribution state *
            iteratePMF row state certificate.blockLength next else 0) :=
      Finset.sum_comm
    _ ≤ ∑ state : State,
        (if rank state = ceiling then
          distribution state * certificate.failureRatio else 0) := by
            apply Finset.sum_le_sum
            intro state _
            by_cases hgood : Good state
            · rcases Nat.lt_trichotomy (rank state) ceiling with
                hbelow | heq | habove
              · simp only [ne_of_lt hbelow, if_false]
                have hsum :
                    (∑ next : State,
                      if rank next = ceiling then
                        distribution state *
                          iteratePMF row state certificate.blockLength next
                      else 0) = 0 := by
                  apply Finset.sum_eq_zero
                  intro next _
                  by_cases hnext : rank next = ceiling
                  · rw [if_pos hnext]
                    have hranklt : rank state < rank next := by
                      simpa [hnext] using hbelow
                    rw [iteratePMF_zero_of_good_of_rank_lt certificate hgood
                      certificate.blockLength next hranklt]
                    simp
                  · simp [hnext]
                rw [hsum]
              · have heq' : rank state = ceiling := heq
                simp only [heq', if_true]
                have hnonterminal : ¬ Terminal state := by
                  intro hterminal
                  have hzero : rank state = 0 :=
                    (certificate.rank_zero_iff_terminal hgood).mpr hterminal
                  omega
                calc
                  ∑ next : State,
                      (if rank next = ceiling then
                        distribution state *
                          iteratePMF row state certificate.blockLength next
                        else 0) =
                    distribution state *
                      predicateMass (fun next ↦ rank next = rank state)
                        (iteratePMF row state certificate.blockLength) := by
                          rw [predicateMass,
                            PMF.toMeasure_apply_fintype, Finset.mul_sum]
                          simp only [Set.indicator_apply,
                            Set.mem_setOf_eq, heq']
                          apply Finset.sum_congr rfl
                          intro next _
                          by_cases hnext : rank next = ceiling <;>
                            simp [hnext]
                  _ ≤ distribution state * certificate.failureRatio :=
                    mul_le_mul_right
                      (sameRank_block_le_failureRatio certificate state hgood
                        hnonterminal) _
              · rw [hrankSupport state habove]
                simp
            · rw [hgoodSupport state hgood]
              simp
    _ = (∑ state : State,
          if rank state = ceiling then distribution state else 0) *
          certificate.failureRatio := by
            rw [Finset.sum_mul]
            apply Finset.sum_congr rfl
            intro state _
            by_cases hstate : rank state = ceiling <;> simp [hstate]

omit [Nonempty State] in
/-- Geometric waiting at the current rank.  Because rank cannot increase,
remaining at the initial rank after `blocks` opportunities is exactly the
failure event for seeing any strict decrease during those opportunities. -/
theorem sameRank_blocks_le_pow {initial : State} (hgood : Good initial)
    (hnonterminal : ¬ Terminal initial) (blocks : ℕ) :
    predicateMass (fun state ↦ rank state = rank initial)
        (iteratePMF row initial (blocks * certificate.blockLength)) ≤
      certificate.failureRatio ^ blocks := by
  have hrankPos : 0 < rank initial := by
    exact Nat.pos_of_ne_zero fun hzero ↦
      hnonterminal ((certificate.rank_zero_iff_terminal hgood).mp hzero)
  induction blocks with
  | zero =>
      rw [Nat.zero_mul, iteratePMF_zero]
      simpa using
        (predicateMass_pure_of (State := State)
          (predicate := fun state ↦ rank state = rank initial)
          (state := initial) rfl).le
  | succ blocks ih =>
      rw [Nat.succ_mul, iteratePMF_add]
      exact (sameRankMass_bind_block_le certificate (rank initial) hrankPos _
        (iteratePMF_good_support certificate hgood _)
        (fun state hstate ↦
          iteratePMF_zero_of_good_of_rank_lt certificate hgood _ state
            hstate)).trans
        ((mul_le_mul_left ih certificate.failureRatio).trans_eq
          (pow_succ certificate.failureRatio blocks).symm)

/-! ## Telescoping the ranked drift -/

include certificate in
omit [Nonempty State] in
/-- Terminal mass is monotone because terminal states are absorbing. -/
theorem survival_antitone_steps {initial : State} (first extra : ℕ) :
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
      ∑ next : State, ∑ state : State,
        (if ¬ Terminal next then
          iteratePMF row initial first state *
            iteratePMF row state extra next else 0) := by
              apply Finset.sum_congr rfl
              intro next _
              by_cases hnext : Terminal next <;> simp [hnext]
    _ = ∑ state : State, ∑ next : State,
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
/-- One block-boundary drift inequality for the iterated PMF. -/
theorem block_boundary_drift {initial : State} (hgood : Good initial)
    (blocks : ℕ) :
    rankMoment (rank := rank)
          (iteratePMF row initial ((blocks + 1) * certificate.blockLength)) +
        certificate.progressProbability *
          predicateMass (fun state ↦ ¬ Terminal state)
            (iteratePMF row initial (blocks * certificate.blockLength)) ≤
      rankMoment (rank := rank)
        (iteratePMF row initial (blocks * certificate.blockLength)) := by
  rw [Nat.add_mul, one_mul, iteratePMF_add]
  exact rankMoment_bind_block_add_progress_le certificate _
    (iteratePMF_good_support certificate hgood _)

omit [Nonempty State] in
/-- Finite telescoping identity: charged nonterminal block mass plus the
remaining rank moment never exceeds the initial rank. -/
theorem finite_block_survival_charge_le {initial : State}
    (hgood : Good initial) (blocks : ℕ) :
    rankMoment (rank := rank)
          (iteratePMF row initial (blocks * certificate.blockLength)) +
        certificate.progressProbability *
          ∑ k ∈ Finset.range blocks,
            predicateMass (fun state ↦ ¬ Terminal state)
              (iteratePMF row initial (k * certificate.blockLength)) ≤
      (rank initial : ℝ≥0∞) := by
  induction blocks with
  | zero => simp
  | succ blocks ih =>
      have hstep := block_boundary_drift certificate hgood blocks
      calc
        rankMoment (rank := rank)
            (iteratePMF row initial
              ((Nat.succ blocks) * certificate.blockLength)) +
          certificate.progressProbability *
            ∑ k ∈ Finset.range (Nat.succ blocks),
              predicateMass (fun state ↦ ¬ Terminal state)
                (iteratePMF row initial (k * certificate.blockLength)) =
          (rankMoment (rank := rank)
              (iteratePMF row initial
                ((blocks + 1) * certificate.blockLength)) +
            certificate.progressProbability *
              predicateMass (fun state ↦ ¬ Terminal state)
                (iteratePMF row initial
                  (blocks * certificate.blockLength))) +
            certificate.progressProbability *
              ∑ k ∈ Finset.range blocks,
                predicateMass (fun state ↦ ¬ Terminal state)
                  (iteratePMF row initial
                    (k * certificate.blockLength)) := by
            simp only [Nat.succ_eq_add_one, Finset.sum_range_succ, mul_add]
            ac_rfl
        _ ≤ rankMoment (rank := rank)
              (iteratePMF row initial
                (blocks * certificate.blockLength)) +
            certificate.progressProbability *
              ∑ k ∈ Finset.range blocks,
                predicateMass (fun state ↦ ¬ Terminal state)
                  (iteratePMF row initial
                    (k * certificate.blockLength)) :=
          add_le_add_left hstep _
        _ ≤ (rank initial : ℝ≥0∞) := ih

omit [Nonempty State] in
/-- The sum of survival probabilities at block boundaries is bounded by the
initial rank divided by the one-block progress probability. -/
theorem block_boundary_survival_tsum_le {initial : State}
    (hgood : Good initial) :
    (∑' blocks : ℕ,
      predicateMass (fun state ↦ ¬ Terminal state)
        (iteratePMF row initial (blocks * certificate.blockLength))) ≤
      certificate.progressProbability⁻¹ * (rank initial : ℝ≥0∞) := by
  rw [ENNReal.tsum_eq_iSup_nat, iSup_le_iff]
  intro blocks
  apply (ENNReal.mul_le_iff_le_inv
    certificate.progressProbability_pos.ne'
    (ne_of_lt (lt_of_le_of_lt certificate.progressProbability_le_one
      ENNReal.one_lt_top))).mp
  exact (self_le_add_left
    (certificate.progressProbability *
      ∑ k ∈ Finset.range blocks,
        predicateMass (fun state ↦ ¬ Terminal state)
          (iteratePMF row initial (k * certificate.blockLength)))
    (rankMoment (rank := rank)
      (iteratePMF row initial
        (blocks * certificate.blockLength)))).trans
      (finite_block_survival_charge_le certificate hgood blocks)

/-- Tail-sum expectation of the terminal hitting clock, using the same
independently iterated marginals as `FiniteBlockAbsorption`. -/
abbrev expectedClockTail (initial : State) : ℝ≥0∞ :=
  FiniteBlockAbsorption.Certificate.expectedClockTail
    (row := row) (Terminal := Terminal) initial

omit [Nonempty State] in
/-- The ranked drift gives a linear-in-rank sampled-clock expectation. -/
theorem expectedClockTail_le {initial : State} (hgood : Good initial) :
    expectedClockTail (row := row) (Terminal := Terminal) initial ≤
      (rank initial : ℝ≥0∞) *
        (certificate.blockLength : ℝ≥0∞) *
          certificate.progressProbability⁻¹ := by
  letI : NeZero certificate.blockLength :=
    ⟨Nat.ne_of_gt certificate.blockLength_pos⟩
  calc
    expectedClockTail (row := row) (Terminal := Terminal) initial ≤
        ∑' steps : ℕ,
          predicateMass (fun state ↦ ¬ Terminal state)
            (iteratePMF row initial
              ((steps / certificate.blockLength) *
                certificate.blockLength)) := by
          exact ENNReal.tsum_le_tsum fun steps ↦ by
            let blocks := steps / certificate.blockLength
            let remainder := steps % certificate.blockLength
            have hdecomp : steps =
                blocks * certificate.blockLength + remainder := by
              simpa [blocks, remainder, Nat.add_comm, Nat.mul_comm] using
                (Nat.mod_add_div steps certificate.blockLength).symm
            calc
              predicateMass (fun state ↦ ¬ Terminal state)
                  (iteratePMF row initial steps) =
                predicateMass (fun state ↦ ¬ Terminal state)
                  (iteratePMF row initial
                    (blocks * certificate.blockLength + remainder)) := by
                      rw [hdecomp]
              _ ≤ predicateMass (fun state ↦ ¬ Terminal state)
                    (iteratePMF row initial
                      (blocks * certificate.blockLength)) :=
                survival_antitone_steps certificate
                  (blocks * certificate.blockLength) remainder
    _ = ∑' pair : ℕ × Fin certificate.blockLength,
          predicateMass (fun state ↦ ¬ Terminal state)
            (iteratePMF row initial
              (pair.1 * certificate.blockLength)) := by
          rw [← (Nat.divModEquiv certificate.blockLength).tsum_eq]
          rfl
    _ = ∑' blocks : ℕ,
          ∑' _remainder : Fin certificate.blockLength,
            predicateMass (fun state ↦ ¬ Terminal state)
              (iteratePMF row initial
                (blocks * certificate.blockLength)) := ENNReal.tsum_prod'
    _ = ∑' blocks : ℕ,
          (certificate.blockLength : ℝ≥0∞) *
            predicateMass (fun state ↦ ¬ Terminal state)
              (iteratePMF row initial
                (blocks * certificate.blockLength)) := by
          congr 1
          funext blocks
          rw [tsum_fintype]
          simp
    _ = (certificate.blockLength : ℝ≥0∞) *
          ∑' blocks : ℕ,
            predicateMass (fun state ↦ ¬ Terminal state)
              (iteratePMF row initial
                (blocks * certificate.blockLength)) := by
          rw [ENNReal.tsum_mul_left]
    _ ≤ (certificate.blockLength : ℝ≥0∞) *
          (certificate.progressProbability⁻¹ *
            (rank initial : ℝ≥0∞)) :=
      mul_le_mul_right
        (block_boundary_survival_tsum_le certificate hgood) _
    _ = (rank initial : ℝ≥0∞) *
          (certificate.blockLength : ℝ≥0∞) *
            certificate.progressProbability⁻¹ := by ac_rfl

include certificate in
omit [Nonempty State] in
theorem expectedClockTail_lt_top {initial : State} (hgood : Good initial) :
    expectedClockTail (row := row) (Terminal := Terminal) initial < ∞ := by
  refine (expectedClockTail_le certificate hgood).trans_lt ?_
  apply ENNReal.mul_lt_top
  · apply ENNReal.mul_lt_top <;> simp
  · exact ENNReal.inv_lt_top.mpr certificate.progressProbability_pos

include certificate in
omit [Nonempty State] in
/-- Rank zero has exactly zero tail expectation, not merely a vacuous finite
bound. -/
theorem expectedClockTail_eq_zero_of_rank_eq_zero {initial : State}
    (hgood : Good initial) (hrank : rank initial = 0) :
    expectedClockTail (row := row) (Terminal := Terminal) initial = 0 := by
  apply le_antisymm ?_ bot_le
  simpa [hrank] using expectedClockTail_le certificate hgood

end Certificate

/-! ## True fixed-budget Ionescu--Tulcea completion clock -/

open FiniteRecordBudgetAdaptiveProcess
open FiniteOscillatorFluctuationTheorem

variable {Phase Action Coupling : Type*}
variable [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
variable [Fintype Action] [DecidableEq Action]

abbrev AdaptiveState (Phase Action : Type*) (budget : ℕ) :=
  JointState Phase Action budget

/-- The true ENat hitting clock inherits the linear ranked tail bound through
the exact coordinate-marginal bridge. -/
theorem completionClock_lintegral_le_of_ranked_certificate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (rank : AdaptiveState Phase Action budget → ℕ)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal) rank)
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial) :
    ∫⁻ skeleton,
        (FiniteBlockAbsorption.completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure law initial ≤
      (rank initial : ℝ≥0∞) *
        (certificate.blockLength : ℝ≥0∞) *
          certificate.progressProbability⁻¹ :=
  (FiniteBlockAbsorption.completionClock_lintegral_le_expectedClockTail
    law initial).trans (Certificate.expectedClockTail_le certificate hgood)

/-- In particular, the true ENat completion clock has finite expectation. -/
theorem completionClock_lintegral_lt_top_of_ranked_certificate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (rank : AdaptiveState Phase Action budget → ℕ)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal) rank)
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial) :
    ∫⁻ skeleton,
        (FiniteBlockAbsorption.completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure law initial < ∞ := by
  refine (completionClock_lintegral_le_of_ranked_certificate
    law Good rank certificate initial hgood).trans_lt ?_
  apply ENNReal.mul_lt_top
  · apply ENNReal.mul_lt_top <;> simp
  · exact ENNReal.inv_lt_top.mpr certificate.progressProbability_pos

/-- Ranked local progress reaches the terminal set almost surely. -/
theorem completionClock_ne_top_ae_of_ranked_certificate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (rank : AdaptiveState Phase Action budget → ℕ)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal) rank)
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial) :
    ∀ᵐ skeleton ∂trajectoryMeasure law initial,
      FiniteBlockAbsorption.completionClock skeleton ≠ ⊤ := by
  have hfinite := ae_lt_top
    (FiniteBlockAbsorption.measurable_completionClock_toENNReal
      (Phase := Phase) (Action := Action) (budget := budget))
    (completionClock_lintegral_lt_top_of_ranked_certificate
      law Good rank certificate initial hgood).ne
  exact hfinite.mono fun skeleton hlt htop ↦ by
    rw [htop, ENat.toENNReal_top] at hlt
    exact (lt_irrefl ∞ hlt)

/-- Event-form almost-sure absorption statement. -/
theorem trajectory_eventually_terminal_of_ranked_certificate {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (rank : AdaptiveState Phase Action budget → ℕ)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal) rank)
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial) :
    trajectoryMeasure law initial
      {skeleton | FiniteBlockAbsorption.completionClock skeleton = ⊤} = 0 := by
  have hae := completionClock_ne_top_ae_of_ranked_certificate
    law Good rank certificate initial hgood
  have hzero := (mem_ae_iff.mp hae)
  simpa only [Set.compl_setOf, not_ne_iff] using hzero

/-- Coordinate zero of the adaptive trajectory is the supplied state almost
surely. -/
theorem trajectory_zero_eq_initial_ae {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : AdaptiveState Phase Action budget) :
    ∀ᵐ skeleton ∂trajectoryMeasure law initial,
      skeleton 0 = initial := by
  let event : Set (ℕ → AdaptiveState Phase Action budget) :=
    {skeleton | skeleton 0 = initial}
  have hevent : MeasurableSet event :=
    (MeasurableSet.singleton initial).preimage (measurable_pi_apply 0)
  apply (mem_ae_iff_prob_eq_one hevent).mpr
  have hmap := FiniteBlockAbsorption.trajectoryMeasure_map_coordinate
    law initial 0
  have hvalue := congrArg
    (fun measure : Measure (AdaptiveState Phase Action budget) ↦
      measure {initial}) hmap
  rw [Measure.map_apply (measurable_pi_apply 0)
    (MeasurableSet.singleton initial)] at hvalue
  have heventEq : event =
      (fun skeleton : ℕ → AdaptiveState Phase Action budget ↦
        skeleton 0) ⁻¹' {initial} := by
    ext skeleton
    simp [event]
  rw [heventEq]
  exact hvalue.trans (by simp [FiniteBlockAbsorption.adaptiveStatePMF,
    iteratePMF])

/-- Exact rank-zero boundary: a good rank-zero initial state has completion
clock zero almost surely. -/
theorem completionClock_eq_zero_ae_of_rank_eq_zero {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (Good : AdaptiveState Phase Action budget → Prop)
    (rank : AdaptiveState Phase Action budget → ℕ)
    (certificate : Certificate (policyRow law) Good
      (fun state ↦ state.history.Terminal) rank)
    (initial : AdaptiveState Phase Action budget) (hgood : Good initial)
    (hrank : rank initial = 0) :
    ∀ᵐ skeleton ∂trajectoryMeasure law initial,
      FiniteBlockAbsorption.completionClock skeleton = 0 := by
  have hterminal : initial.history.Terminal :=
    (certificate.rank_zero_iff_terminal hgood).mp hrank
  filter_upwards [trajectory_zero_eq_initial_ae law initial] with skeleton hzero
  change hittingAfter
      (fun steps (path : ℕ → AdaptiveState Phase Action budget) ↦ path steps)
      {state : AdaptiveState Phase Action budget | state.history.Terminal}
      0 skeleton = 0
  apply le_antisymm
  · apply hittingAfter_le_of_mem
      (u := fun steps (path : ℕ → AdaptiveState Phase Action budget) ↦
        path steps)
      (s := {state : AdaptiveState Phase Action budget |
        state.history.Terminal}) (n := 0) (i := 0)
    · exact le_rfl
    · simpa [hzero] using hterminal
  · exact le_hittingAfter skeleton

def finiteRankedProgressAbsorptionScope : String :=
  "finite homogeneous PMF row; preserved good support; natural-valued rank nonincrease on every positive successor; rank zero exactly terminal on the good domain; explicit positive fixed-block probability of strict rank decrease; geometric wait at a fixed rank; telescoped additive rank drift; true ENat completion-clock expectation at most initialRank*blockLength/progressProbability; almost-sure terminal hitting; exact rank-zero clock; no terminal-path probability product, optional stopping, Wald identity, cross-budget projectivity, continuous physical time, or runtime conformance"

end

end FiniteRankedProgressAbsorption

end Foundation.Rung0

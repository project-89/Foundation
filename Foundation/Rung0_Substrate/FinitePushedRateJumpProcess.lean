/-
Rung 0 -- direct finite-state jump rows obtained from pushed physical rates.

This layer starts with rates on the state carrier itself.  The diagonal is
zero, stopped states have zero rates, and every active state has positive
finite exit intensity.  Normalizing by that true exit intensity produces the
jump-destination PMF.  There is no uniformization self-loop in this row: one
application is one actual state change until the stopped set is reached.
-/
import Mathlib.Probability.Distributions.Exponential
import Mathlib.Probability.ProbabilityMassFunction.Constructions

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory
open scoped BigOperators ENNReal

namespace FinitePushedRateJumpProcess

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
  [MeasurableSpace State] [MeasurableSingletonClass State]

/-- A stopped finite rate matrix with a genuine positive exit intensity at
every active state. -/
structure RateSystem (State : Type*) [Fintype State] [DecidableEq State] where
  rate : State → State → ℝ
  stopped : State → Prop
  rate_nonnegative : ∀ state next, 0 ≤ rate state next
  rate_self : ∀ state, rate state state = 0
  rate_stopped : ∀ state, stopped state → ∀ next, rate state next = 0
  active_exit_positive : ∀ state, ¬ stopped state → 0 < ∑ next, rate state next

namespace RateSystem

variable (system : RateSystem State)

/-- The true state-change intensity.  Since the diagonal rate is zero, this
is the sum of precisely the rates that leave `state`. -/
def exitIntensity (state : State) : ℝ := ∑ next, system.rate state next

theorem exitIntensity_nonnegative (state : State) :
    0 ≤ system.exitIntensity state := by
  unfold exitIntensity
  exact Finset.sum_nonneg fun next _ ↦ system.rate_nonnegative state next

theorem exitIntensity_positive {state : State} (hactive : ¬ system.stopped state) :
    0 < system.exitIntensity state :=
  system.active_exit_positive state hactive

theorem exitIntensity_stopped {state : State} (hstopped : system.stopped state) :
    system.exitIntensity state = 0 := by
  unfold exitIntensity
  apply Finset.sum_eq_zero
  intro next _
  exact system.rate_stopped state hstopped next

/-- Direct jump destination row.  Active rows contain no self atom.  Stopped
rows are totalized by the absorbing point mass and carry no further jump. -/
noncomputable def jumpRow (state : State) : PMF State := by
  classical
  by_cases hstopped : system.stopped state
  · exact PMF.pure state
  · exact PMF.ofFintype
      (fun next ↦ ENNReal.ofReal
        (system.rate state next / system.exitIntensity state)) (by
        rw [← ENNReal.ofReal_sum_of_nonneg]
        · rw [← Finset.sum_div]
          change ENNReal.ofReal
            (system.exitIntensity state / system.exitIntensity state) = 1
          rw [div_self
            (ne_of_gt (system.exitIntensity_positive hstopped))]
          norm_num
        · intro next _
          exact div_nonneg (system.rate_nonnegative state next)
            (system.exitIntensity_nonnegative state))

theorem jumpRow_stopped {state : State} (hstopped : system.stopped state) :
    system.jumpRow state = PMF.pure state := by
  classical
  simp [jumpRow, hstopped]

theorem jumpRow_apply_of_active {state next : State}
    (hactive : ¬ system.stopped state) :
    system.jumpRow state next =
      ENNReal.ofReal
        (system.rate state next / system.exitIntensity state) := by
  classical
  simp [jumpRow, hactive]

theorem jumpRow_self_of_active {state : State}
    (hactive : ¬ system.stopped state) :
    system.jumpRow state state = 0 := by
  rw [jumpRow_apply_of_active system hactive, system.rate_self]
  simp

theorem jumpRow_next_ne_of_positive {state next : State}
    (hactive : ¬ system.stopped state)
    (hpositive : 0 < system.jumpRow state next) :
    next ≠ state := by
  intro heq
  subst next
  rw [jumpRow_self_of_active system hactive] at hpositive
  exact lt_irrefl 0 hpositive

/-- Generator written directly from the pushed rates. -/
def rateGenerator (observable : State → ℝ) (state : State) : ℝ :=
  ∑ next, system.rate state next * (observable next - observable state)

/-- Generator reconstructed from the exit clock and the normalized direct
jump row. -/
def jumpGenerator (observable : State → ℝ) (state : State) : ℝ :=
  system.exitIntensity state *
    ∑ next, (system.jumpRow state next).toReal *
      (observable next - observable state)

/-- Normalization by the true exit intensity loses no generator mass. -/
theorem jumpGenerator_eq_rateGenerator (observable : State → ℝ)
    (state : State) :
    system.jumpGenerator observable state =
      system.rateGenerator observable state := by
  classical
  by_cases hstopped : system.stopped state
  · unfold jumpGenerator rateGenerator
    rw [exitIntensity_stopped system hstopped]
    simp [
      system.rate_stopped state hstopped]
  · have hexit : 0 < system.exitIntensity state :=
      system.exitIntensity_positive hstopped
    unfold jumpGenerator rateGenerator
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro next _
    rw [jumpRow_apply_of_active system hstopped,
      ENNReal.toReal_ofReal]
    · field_simp
    · exact div_nonneg (system.rate_nonnegative state next) hexit.le

/-- On an active state, the holding law at the true exit intensity is a
genuine probability measure. -/
theorem exitHolding_isProbabilityMeasure {state : State}
    (hactive : ¬ system.stopped state) :
    IsProbabilityMeasure (expMeasure (system.exitIntensity state)) :=
  isProbabilityMeasure_expMeasure (system.exitIntensity_positive hactive)

def finitePushedRateJumpProcessScope : String :=
  "finite stopped direct rate matrix; true off-diagonal exit intensity; normalized no-self jump PMF on active states and absorbing totalization on stopped states; exact pushed-rate generator identity; no proposal-epoch self loops, path law, continuous-time carrier, nonexplosion, semigroup, or strong-Markov claim"

end RateSystem

end

end FinitePushedRateJumpProcess

end Foundation.Rung0

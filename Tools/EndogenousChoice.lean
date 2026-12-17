/-
Finite observations along a continuously sampled local drive, indexed by discrete
steps. The retention may change with time. The drive can be a function of the
entire evolving lattice, so a perturbation may change later inputs as well.

These are conditional readout and intervention results. They do not identify
future outcomes, show that a chemical system forecasts, or derive an accumulator
from a microscopic law. An event is defined by its full prefix, never solely by
the sign at an arbitrary terminal time.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

set_option autoImplicit false
noncomputable section
namespace EndogenousChoice

abbrev Signal := ℕ → ℝ

/-- Drive at step t arrives in state t+1. -/
def trace (a u : Signal) (x : ℝ) : Signal
  | 0 => x
  | t + 1 => a t * trace a u x t + u t

/-- Multiplier carried from the arrival of sample i up to time n.
Samples at i ≥ n have no contribution to this prefix. -/
def carry (a : Signal) (i : ℕ) : Signal
  | 0 => 0
  | n + 1 => if i = n then 1 else a n * carry a i n

variable {a u v d e : Signal} {x y : ℝ} {n : ℕ}

/-- Matched initial states remove the initial transient. The drive difference
at each step is multiplied by all retentions *after* that step. -/
theorem history (a u v : Signal) (x : ℝ) (n : ℕ) :
    trace a v x n - trace a u x n =
      ∑ i ∈ Finset.range n, carry a i n * (v i - u i) := by
  induction n with
  | zero => simp [trace]
  | succ n ih =>
    have earlier :
        (∑ i ∈ Finset.range n, carry a i (n + 1) * (v i - u i)) =
        a n * ∑ i ∈ Finset.range n, carry a i n * (v i - u i) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro i hi
      rw [carry, if_neg (Nat.ne_of_lt (Finset.mem_range.mp hi)), mul_assoc]
    rw [Finset.sum_range_succ, earlier, ← ih, trace, trace, carry, if_pos rfl]
    ring

/-- Adding a common offset to paired signals leaves their difference unchanged
when the retentions agree. The individual absolute levels may still change. -/
theorem common_shift (a u v b : Signal) (x y : ℝ) (n : ℕ) :
    trace a (fun j => u j + b j) x n - trace a (fun j => v j + b j) y n =
      trace a u x n - trace a v y n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [trace]
    linear_combination a n * ih

/-- Pointwise error in the perturbed drive relative to the intended increment
can include both indirect feedback and measurement error. -/
def Residual (u v d e : Signal) (n : ℕ) : Prop :=
  ∀ i < n, |v i - u i - d i| ≤ e i

theorem intervention_bound (ha : ∀ i < n, 0 ≤ a i) (h : Residual u v d e n) (x : ℝ) :
    |trace a v x n - trace a u x n - trace a d 0 n| ≤ trace a e 0 n := by
  induction n with
  | zero => simp [trace]
  | succ n ih =>
    have prev := ih (fun i hi => ha i (Nat.lt_succ_of_lt hi))
      (fun i hi => h i (Nat.lt_succ_of_lt hi))
    simp only [trace]
    rw [show a n * trace a v x n + v n - (a n * trace a u x n + u n) -
        (a n * trace a d 0 n + d n) =
        a n * (trace a v x n - trace a u x n - trace a d 0 n) + (v n - u n - d n) by ring]
    refine (abs_add_le _ _).trans (add_le_add ?_ (h n (Nat.lt_succ_self _)))
    rw [abs_mul, abs_of_nonneg (ha n (Nat.lt_succ_self _))]
    exact mul_le_mul_of_nonneg_left prev (ha n (Nat.lt_succ_self _))

/-- Simultaneous positive residuals attain the upper endpoint at every time.
The box of allowable errors is unrestricted by additional dynamics here. -/
theorem upper_attained (a u d e : Signal) (x : ℝ) (he : ∀ i, 0 ≤ e i) :
    ∃ v, ∀ n, Residual u v d e n ∧
      trace a v x n - trace a u x n - trace a d 0 n = trace a e 0 n := by
  refine ⟨fun i => u i + d i + e i, fun n => ⟨?_, ?_⟩⟩
  · intro i _
    dsimp
    rw [show u i + d i + e i - u i - d i = e i by ring, abs_of_nonneg (he i)]
  · induction n with
    | zero => simp [trace]
    | succ n ih =>
      simp only [trace]
      linear_combination a n * ih

/-- Either sign of the direct intervention is allowed. For attenuation of an
inhibitory channel the direct change is positive, whereas attenuation of an
excitatory one is negative. The same bound permits changed feedback. -/
theorem attenuate (ha : ∀ i < n, 0 ≤ a i)
    (base channel gain changed : Signal)
    (hr : ∀ i < n, |changed i - base i| ≤ e i) (x : ℝ) :
    |trace a (fun i => changed i + gain i * channel i) x n -
        trace a (fun i => base i + channel i) x n -
        trace a (fun i => (gain i - 1) * channel i) 0 n| ≤ trace a e 0 n := by
  apply intervention_bound ha
  intro i hi
  dsimp
  rw [show changed i + gain i * channel i - (base i + channel i) -
    (gain i - 1) * channel i = changed i - base i by ring]
  exact hr i hi

/-- Suppressing another channel can shift both unaffected drives by the
same amount through subtraction of a shared mean. Only the *difference*
in their other feedback responses can change their gap at a matched time.
The individual crossing times need not be preserved by that common shift. -/
theorem contrast_bound (ha : ∀ i < n, 0 ≤ a i)
    (u v common du dv : Signal) (x y : ℝ)
    (feedback : ∀ i < n, |du i - dv i| ≤ e i) :
    |(trace a (fun i => u i + common i + du i) x n -
        trace a (fun i => v i + common i + dv i) y n) -
        (trace a u x n - trace a v y n)| ≤ trace a e 0 n := by
  induction n with
  | zero => simp [trace]
  | succ n ih =>
    have prev := ih (fun i hi => ha i (Nat.lt_succ_of_lt hi))
      (fun i hi => feedback i (Nat.lt_succ_of_lt hi))
    have pos := ha n (Nat.lt_succ_self _)
    have step := mul_le_mul_of_nonneg_left prev pos
    conv_lhs at step => lhs; rw [← abs_of_nonneg pos]
    rw [← abs_mul] at step
    have total := add_le_add step (feedback n (Nat.lt_succ_self _))
    simp only [trace]
    refine le_trans ?_ total
    refine le_trans ?_ (abs_add_le _ _)
    apply le_of_eq
    congr 1
    ring

/-- A gap larger than the accumulated differential feedback radius cannot
reverse at that sample, regardless of the shared mean. -/
theorem strict_order (ha : ∀ i < n, 0 ≤ a i)
    (u v common du dv : Signal) (x y : ℝ)
    (feedback : ∀ i < n, |du i - dv i| ≤ e i)
    (lead : trace a e 0 n < trace a u x n - trace a v y n) :
    trace a (fun i => v i + common i + dv i) y n <
      trace a (fun i => u i + common i + du i) x n := by
  linarith only [lead, (abs_le.mp (contrast_bound ha u v common du dv x y feedback)).1]

/-- Simultaneous negative residuals attain the opposite endpoint. -/
theorem lower_attained (a u d e : Signal) (x : ℝ) (he : ∀ i, 0 ≤ e i) :
    ∃ v, ∀ n, Residual u v d e n ∧
      trace a v x n - trace a u x n - trace a d 0 n = -(trace a e 0 n) := by
  refine ⟨fun i => u i + d i - e i, fun n => ⟨?_, ?_⟩⟩
  · intro i _
    dsimp
    rw [show u i + d i - e i - u i - d i = -e i by ring, abs_neg, abs_of_nonneg (he i)]
  · induction n with
    | zero => simp [trace]
    | succ n ih =>
      simp only [trace]
      linear_combination a n * ih

section FirstPassage
variable {A : Type*} {u₀ v₀ d₀ e₀ : A → Signal} {init : A → ℝ} {θ : ℝ} {winner : A}

/-- All earlier values are below threshold. One channel alone reaches it
at n. Simultaneous hits count as unresolved, not a win by index. -/
def First (level : A → Signal) (θ : ℝ) (winner : A) (n : ℕ) : Prop :=
  (∀ i t, t < n → level i t < θ) ∧
  θ ≤ level winner n ∧
  ∀ i, i ≠ winner → level i n < θ

def levels (a : Signal) (u₀ : A → Signal) (init : A → ℝ) : A → Signal :=
  fun i => trace a (u₀ i) (init i)

/-- Center and radius of the reachable evidence at each observation time. -/
def center (a : Signal) (u₀ d₀ : A → Signal) (init : A → ℝ) (i : A) (t : ℕ) : ℝ :=
  levels a u₀ init i t + trace a (d₀ i) 0 t

/-- An exact certificate on a rectangular set of drive residuals. It checks
both the timing and the identity of the first unique crossing. An actual
feedback system can impose additional constraints on the residuals, in
which case the inequalities are sufficient but need not be necessary. -/
theorem robust_first_iff (ha : ∀ t < n, 0 ≤ a t) (he : ∀ i t, 0 ≤ e₀ i t) :
    (∀ changed : A → Signal, (∀ i, Residual (u₀ i) (changed i) (d₀ i) (e₀ i) n) →
      First (levels a changed init) θ winner n) ↔
    (∀ i t, t < n → center a u₀ d₀ init i t + trace a (e₀ i) 0 t < θ) ∧
    θ ≤ center a u₀ d₀ init winner n - trace a (e₀ winner) 0 n ∧
    ∀ i, i ≠ winner → center a u₀ d₀ init i n + trace a (e₀ i) 0 n < θ := by
  constructor
  · intro all
    choose high hu using fun i => upper_attained a (u₀ i) (d₀ i) (e₀ i) (init i) (he i)
    choose low hl using fun i => lower_attained a (u₀ i) (d₀ i) (e₀ i) (init i) (he i)
    obtain ⟨earlier, _, others⟩ := all high (fun i => (hu i n).1)
    have crossed := (all low (fun i => (hl i n).1)).2.1
    unfold levels at earlier others crossed
    unfold center levels
    refine ⟨fun i t ht => ?_, ?_, fun i hi => ?_⟩
    · linarith only [earlier i t ht, (hu i t).2]
    · linarith only [crossed, (hl winner n).2]
    · linarith only [others i hi, (hu i n).2]
  · rintro ⟨early, hit, other⟩ changed bound
    have radius (i : A) (t : ℕ) (ht : t ≤ n) :
        |trace a (changed i) (init i) t - trace a (u₀ i) (init i) t -
          trace a (d₀ i) 0 t| ≤ trace a (e₀ i) 0 t :=
      intervention_bound (fun j hj => ha j (lt_of_lt_of_le hj ht))
        (fun j hj => bound i j (lt_of_lt_of_le hj ht)) (init i)
    unfold center levels at early hit other
    unfold First levels
    refine ⟨fun i t ht => ?_, ?_, fun i hi => ?_⟩
    · linarith only [early i t ht, (abs_le.mp (radius i t ht.le)).2]
    · linarith only [hit, (abs_le.mp (radius winner n le_rfl)).1]
    · linarith only [other i hi, (abs_le.mp (radius i n le_rfl)).2]

/-- Reducing only a losing excitatory drive cannot change an uncoupled
first-threshold race. The crucial premise concerns realized drives throughout
the prefix. Lateral inhibition, changed retention or altered feedback may
break it. A change alone would not prove forecasting. -/
theorem suppression_null (ha : ∀ t < n, 0 ≤ a t)
    (first : First (levels a u₀ init) θ winner n)
    (unchanged : ∀ t < n, v₀ winner t = u₀ winner t)
    (reduced : ∀ i t, t < n → v₀ i t ≤ u₀ i t) :
    First (levels a v₀ init) θ winner n := by
  have mono (i : A) (t : ℕ) (ht : t ≤ n) : levels a v₀ init i t ≤ levels a u₀ init i t := by
    unfold levels
    induction t with
    | zero => exact le_rfl
    | succ t ih =>
      have htn : t < n := ht
      rw [trace, trace]
      exact add_le_add (mul_le_mul_of_nonneg_left (ih htn.le) (ha t htn)) (reduced i t htn)
  have eq : levels a v₀ init winner n = levels a u₀ init winner n := by
    unfold levels
    rw [← sub_eq_zero, history]
    exact Finset.sum_eq_zero fun i hi => by
      rw [unchanged i (Finset.mem_range.mp hi), sub_self, mul_zero]
  refine ⟨fun i t ht => lt_of_le_of_lt (mono i t ht.le) (first.1 i t ht), ?_,
    fun i hi => lt_of_le_of_lt (mono i n le_rfl) (first.2.2 i hi)⟩
  exact eq.symm ▸ first.2.1

end FirstPassage
end EndogenousChoice

open EndogenousChoice
#print axioms history
#print axioms common_shift
#print axioms intervention_bound
#print axioms upper_attained
#print axioms attenuate
#print axioms lower_attained
#print axioms contrast_bound
#print axioms strict_order
#print axioms robust_first_iff
#print axioms suppression_null

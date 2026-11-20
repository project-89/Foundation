import Mathlib
import Foundation.Meta

/-!
# Times in a medium slaved to its learner all go as one over the learning rate (DESIGN 11.327 item 5, 11.332)

If everything that moves is slaved to couplings that learn at rate `η`, the motion obeys `x' = η • f x` for one
field `f` that does not depend on `η`. Then the path at rate `η` is the path at rate one run `η` times as fast, and
every first-arrival time is the rate-one time divided by `η`. This is one-variable calculus and says nothing about
what `f` is. Its use: where the slaving holds, a measured law "time = constant / η" follows from it alone, so it
cannot tell one mechanism for the constant from another.

Where it does not reach. The slaving is an assumption of every statement here, not a result. In the hole test of
11.276 it holds only at the slow end of the rates (a bond relaxes in about 105/η steps, against a bare time of
about a thousand). The added bare time `τ₀` and the form `τ₀ + c / η` across the crossover are the content of the
series-drag model (`DressedDrag`), not of this file; `third_rate_forced` only says what such a form, once assumed,
leaves for a third rate to test. How `c` grows with the lattice's size is not touched here.
-/

namespace Foundation.Rung0.SlavedTimes

open Foundation.Meta

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- **THE PATH AT RATE `η` IS THE RATE-ONE PATH RUN `η` TIMES AS FAST.** If `x` solves `x' = f x`, then
`s ↦ x (η s)` solves `y' = η • f y`. -/
theorem rescaled_solution {f : E → E} {x : ℝ → E} (η : ℝ) (hx : ∀ t, HasDerivAt x (f (x t)) t) (s : ℝ) :
    HasDerivAt (fun u => x (η * u)) (η • f (x (η * s))) s := by
  have h1 : HasDerivAt (fun u : ℝ => η * u) η s := by
    simpa using (hasDerivAt_id s).const_mul η
  exact (hx (η * s)).scomp s h1

/-- **EVERY FIRST-ARRIVAL TIME IS DIVIDED BY THE RATE.** If the rate-one path first enters a set at time `τ`, the
path at rate `η > 0` first enters it at `τ / η`. -/
theorem first_arrival_scales {α : Type*} {x : ℝ → α} {S : Set α} {τ η : ℝ} (hη : 0 < η)
    (hin : x τ ∈ S) (hout : ∀ t, 0 ≤ t → t < τ → x t ∉ S) :
    x (η * (τ / η)) ∈ S ∧ ∀ s, 0 ≤ s → s < τ / η → x (η * s) ∉ S := by
  refine ⟨?_, fun s hs0 hs => ?_⟩
  · have : η * (τ / η) = τ := by field_simp
    rw [this]; exact hin
  · apply hout (η * s) (mul_nonneg hη.le hs0)
    have h2 : η * s < η * (τ / η) := mul_lt_mul_of_pos_left hs hη
    have h3 : η * (τ / η) = τ := by field_simp
    linarith

/-- **TIME TIMES RATE DOES NOT DEPEND ON THE RATE.** The arrival time at rate `η`, multiplied by `η`, is the
rate-one time: the "constant" of a law `time = c / η` is the rate-one arrival time, whatever sets it. -/
theorem arrival_times_rate {τ η : ℝ} (hη : 0 < η) : τ / η * η = τ := by
  field_simp

/-- **WITH A BARE TIME ADDED, TWO RATES FIX THE LAW AND A THIRD IS THEN FORCED.** If a time is `τ₀ + c / η` at
every rate, the time at any third rate is determined by the times at two others: a third rate landing on the fitted
line tests that the law has this form, and nothing beyond it. -/
theorem third_rate_forced {τ₀ c η₁ η₂ η₃ : ℝ} (h1 : 0 < η₁) (h2 : 0 < η₂) (hne : η₁ ≠ η₂) :
    τ₀ + c / η₃
      = (τ₀ + c / η₁) + ((τ₀ + c / η₂) - (τ₀ + c / η₁)) * ((1 / η₃ - 1 / η₁) / (1 / η₂ - 1 / η₁)) := by
  have hd : (1 / η₂ - 1 / η₁) ≠ 0 := by
    intro h
    have : 1 / η₂ = 1 / η₁ := by linarith
    have : η₁ = η₂ := by
      field_simp at this
      linarith
    exact hne this
  have e : (τ₀ + c / η₂) - (τ₀ + c / η₁) = c * (1 / η₂ - 1 / η₁) := by ring
  rw [e, mul_assoc, mul_div_cancel₀ _ hd]
  ring

/-! ### Registry records -/

def node_first_arrival_scales : NodeMeta :=
  { decl := ``first_arrival_scales, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the assumption, not derived here: everything that moves is slaved to couplings that learn at rate η, so the path at rate η is the rate-one path run η times as fast"],
    title := "EVERY FIRST-ARRIVAL TIME IS DIVIDED BY THE RATE: if a path first enters a set at τ, the same path run η > 0 times as fast first enters it at τ/η",
    paper := "this file (SlavedTimes.lean); rescaled_solution, arrival_times_rate; v15/DESIGN.md 11.327 item 5, 11.332" }

def node_third_rate_forced : NodeMeta :=
  { decl := ``third_rate_forced, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the assumed form, not derived here: a time τ₀ + c/η at every rate (the series-drag model of DressedDrag)"],
    title := "WITH A BARE TIME ADDED, TWO RATES FIX THE LAW AND A THIRD IS THEN FORCED: for η₁ ≠ η₂ the value of τ₀ + c/η at a third rate is the line in 1/η through its values at the two",
    paper := "this file (SlavedTimes.lean); v15/DESIGN.md 11.276, 11.332" }

end Foundation.Rung0.SlavedTimes

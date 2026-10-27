/-
Rung 0 (a substrate design, stated over its own representation) — THE EVIDENCE GATE'S SLOW VARIABLES AS UNITS: TWO
LINEAR UNITS PER MEMORY SLOT, DRIVEN BY THE OUTCOME BROADCAST FOR ONE UNIT OF CHANNEL TIME, CARRY OUT THE PROVEN
PER-TRIAL LAW EXACTLY. THE LAW IS THE UNITS' FLOW, NOT A CHOICE.

DESIGN 11.103 (organism.py, `evidence_address = "lit"`): confidence `c` and surprise `s` are two slow units of a memory
slot, reached through a lit-gated channel. While the channel is open (one unit of channel time) the outcome broadcast
`r` (1 reward, 0 failure) drives them:
    dc/dt = a (r - c);      on a failure  ds/dt = β c - λ s;      on a reward  ds/dt = -Λ s.
ConfidenceGate.lean's per-trial law is: on a failure `c' = A c`, `s' = ρ s + c` (the confidence before the failure);
on a reward `c' = A c + (1 - A)`, `s' = 0`. With `A = e^-a`, `ρ = e^-λ` and `β = (λ - a) / (e^-a - e^-λ)` the flow over
unit time IS that law (β absorbs the confidence's own decay during the window); the reward's `s' = 0` is the limit of a
fast discharge.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `confFail_hasDeriv`, `surpFail_hasDeriv`, `confReward_hasDeriv`, `surpReward_hasDeriv`: the closed forms solve the
  units' equations at every time.
* `confFail_unique`, `surpFail_unique`, `confReward_unique`: they are the only solutions from the same start among
  functions differentiable everywhere, so the per-trial map is the units' flow.
* `fail_window` (THE LAW ON A FAILURE): after one unit of time `c = e^-a c₀` and `s = e^-λ s₀ + c₀`.
* `reward_window`: `c = e^-a c₀ + (1 - e^-a)`; `reward_discharge`: for every `ε > 0` some discharge rate leaves at most
  `ε s₀` of the surprise.
* `beta_pos`: `β > 0` whenever `a ≠ λ`: the failure charges the surprise, it never drains it.
* `organism_law`: with `a = -log (7/10)` and `λ = -log (4/5)` (the organism's CONF_RATE 0.3 and SURPRISE_LEAK 0.8) a
  failure window gives `c = 7/10 c₀`, `s = 4/5 s₀ + c₀`, and a reward window `c = 7/10 c₀ + 3/10`: ConfidenceGate's law
  with the organism's constants.

SCOPE: the channel is a switch, open for one fixed unit of time while the slot is lit through the outcome window. A
slot lit for part of the window follows the same flow for less time; these theorems cover that only through their time
argument. The units' noise, which slots are lit, and the race are left to the experiments (d323, DESIGN 11.103).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.ConfidenceSurpriseUnits

open Real Foundation.Meta

noncomputable section

/-- Confidence through a failure window: `c(t) = c₀ e^{-a t}`. -/
def confFail (a c₀ : ℝ) (t : ℝ) : ℝ := c₀ * exp (-a * t)

/-- Surprise through a failure window, charged by the decaying confidence. -/
def surpFail (a lam β c₀ s₀ : ℝ) (t : ℝ) : ℝ :=
  s₀ * exp (-lam * t) + β * c₀ * (exp (-a * t) - exp (-lam * t)) / (lam - a)

/-- Confidence through a reward window: `c(t) = 1 - (1 - c₀) e^{-a t}`. -/
def confReward (a c₀ : ℝ) (t : ℝ) : ℝ := 1 - (1 - c₀) * exp (-a * t)

/-- Surprise through a reward window, discharged at rate `Λ`. -/
def surpReward (Λ s₀ : ℝ) (t : ℝ) : ℝ := s₀ * exp (-Λ * t)

/-! ## The closed forms solve the units' equations -/

theorem confFail_hasDeriv (a c₀ t : ℝ) : HasDerivAt (confFail a c₀) (-a * confFail a c₀ t) t := by
  have h : HasDerivAt (fun x => c₀ * exp (-a * x)) (c₀ * (exp (-a * t) * (-a * 1))) t :=
    (((hasDerivAt_id' t).const_mul (-a)).exp).const_mul c₀
  exact h.congr_deriv (by unfold confFail; ring)

theorem surpFail_hasDeriv (a lam β c₀ s₀ : ℝ) (hne : lam ≠ a) (t : ℝ) :
    HasDerivAt (surpFail a lam β c₀ s₀) (β * confFail a c₀ t - lam * surpFail a lam β c₀ s₀ t) t := by
  have h1 : HasDerivAt (fun x => s₀ * exp (-lam * x)) (s₀ * (exp (-lam * t) * (-lam * 1))) t :=
    (((hasDerivAt_id' t).const_mul (-lam)).exp).const_mul s₀
  have h2 : HasDerivAt (fun x => exp (-a * x)) (exp (-a * t) * (-a * 1)) t :=
    ((hasDerivAt_id' t).const_mul (-a)).exp
  have h3 : HasDerivAt (fun x => exp (-lam * x)) (exp (-lam * t) * (-lam * 1)) t :=
    ((hasDerivAt_id' t).const_mul (-lam)).exp
  have h4 := ((h2.sub h3).const_mul (β * c₀)).div_const (lam - a)
  have h := h1.add h4
  have hd : lam - a ≠ 0 := sub_ne_zero.mpr hne
  exact h.congr_deriv (by unfold confFail surpFail; field_simp; ring)

theorem confReward_hasDeriv (a c₀ t : ℝ) : HasDerivAt (confReward a c₀) (a * (1 - confReward a c₀ t)) t := by
  have h : HasDerivAt (fun x => 1 - (1 - c₀) * exp (-a * x)) (0 - (1 - c₀) * (exp (-a * t) * (-a * 1))) t :=
    (hasDerivAt_const t (1 : ℝ)).sub ((((hasDerivAt_id' t).const_mul (-a)).exp).const_mul (1 - c₀))
  exact h.congr_deriv (by unfold confReward; ring)

theorem surpReward_hasDeriv (Λ s₀ t : ℝ) : HasDerivAt (surpReward Λ s₀) (-Λ * surpReward Λ s₀ t) t :=
  confFail_hasDeriv Λ s₀ t

/-! ## They are the only solutions -/

/-- A function that decays at rate `a` everywhere is its start times `e^{-a t}`. -/
theorem confFail_unique (a c₀ : ℝ) (f : ℝ → ℝ) (hf : ∀ t, HasDerivAt f (-a * f t) t) (h0 : f 0 = c₀)
    (t : ℝ) : f t = confFail a c₀ t := by
  have hg : ∀ x, HasDerivAt (fun y => f y * exp (a * y)) 0 x := by
    intro x
    have h1 := (hf x).mul (((hasDerivAt_id' x).const_mul a).exp)
    exact h1.congr_deriv (by ring)
  have hconst := is_const_of_deriv_eq_zero (f := fun y => f y * exp (a * y))
    (fun x => (hg x).differentiableAt) (fun x => (hg x).deriv) t 0
  simp only [mul_zero, exp_zero, mul_one, h0] at hconst
  unfold confFail
  calc f t = f t * exp (a * t) * exp (-a * t) := by
        rw [mul_assoc, ← exp_add, show a * t + -a * t = 0 by ring, exp_zero, mul_one]
    _ = c₀ * exp (-a * t) := by rw [hconst]

theorem surpFail_unique (a lam β c₀ s₀ : ℝ) (hne : lam ≠ a) (f : ℝ → ℝ)
    (hf : ∀ t, HasDerivAt f (β * confFail a c₀ t - lam * f t) t) (h0 : f 0 = s₀) (t : ℝ) :
    f t = surpFail a lam β c₀ s₀ t := by
  have hd : ∀ x, HasDerivAt (fun y => f y - surpFail a lam β c₀ s₀ y)
      (-lam * (f x - surpFail a lam β c₀ s₀ x)) x := by
    intro x
    exact ((hf x).sub (surpFail_hasDeriv a lam β c₀ s₀ hne x)).congr_deriv (by ring)
  have hstart : f 0 - surpFail a lam β c₀ s₀ 0 = 0 := by simp [surpFail, h0]
  have := confFail_unique lam 0 (fun y => f y - surpFail a lam β c₀ s₀ y) hd hstart t
  simp only [confFail, zero_mul] at this
  linarith

theorem confReward_unique (a c₀ : ℝ) (f : ℝ → ℝ) (hf : ∀ t, HasDerivAt f (a * (1 - f t)) t) (h0 : f 0 = c₀)
    (t : ℝ) : f t = confReward a c₀ t := by
  have hd : ∀ x, HasDerivAt (fun y => f y - confReward a c₀ y) (-a * (f x - confReward a c₀ x)) x := by
    intro x
    exact ((hf x).sub (confReward_hasDeriv a c₀ x)).congr_deriv (by ring)
  have hstart : f 0 - confReward a c₀ 0 = 0 := by simp [confReward, h0]
  have := confFail_unique a 0 (fun y => f y - confReward a c₀ y) hd hstart t
  simp only [confFail, zero_mul] at this
  linarith

/-! ## One unit of channel time is the per-trial law -/

/-- **THE LAW ON A FAILURE.** With `β = (λ - a) / (e^-a - e^-λ)`, one unit of time leaves `c = e^-a c₀` and
`s = e^-λ s₀ + c₀` (the confidence before the failure). -/
theorem fail_window (a lam c₀ s₀ : ℝ) (hne : lam ≠ a) :
    confFail a c₀ 1 = exp (-a) * c₀ ∧
      surpFail a lam ((lam - a) / (exp (-a) - exp (-lam))) c₀ s₀ 1 = exp (-lam) * s₀ + c₀ := by
  have hd : lam - a ≠ 0 := sub_ne_zero.mpr hne
  have hD : exp (-a) - exp (-lam) ≠ 0 := by
    intro h
    have : -a = -lam := exp_injective (sub_eq_zero.mp h)
    exact hne (by linarith)
  refine ⟨by unfold confFail; rw [mul_one]; ring, ?_⟩
  unfold surpFail
  simp only [mul_one]
  field_simp

theorem reward_window (a c₀ : ℝ) : confReward a c₀ 1 = exp (-a) * c₀ + (1 - exp (-a)) := by
  unfold confReward; rw [mul_one]; ring

/-- The reward's `s' = 0` is a limit: a fast enough discharge leaves at most any fraction `ε` of the surprise. -/
theorem reward_discharge (ε : ℝ) (hε : 0 < ε) : ∃ Λ : ℝ, ∀ s₀ : ℝ, 0 ≤ s₀ → surpReward Λ s₀ 1 ≤ ε * s₀ := by
  refine ⟨|log ε|, fun s₀ hs => ?_⟩
  have hle : exp (-|log ε|) ≤ ε := by
    calc exp (-|log ε|) ≤ exp (log ε) := exp_le_exp.mpr (by linarith [neg_abs_le (log ε)])
      _ = ε := exp_log hε
  unfold surpReward
  rw [mul_one]
  nlinarith [mul_le_mul_of_nonneg_left hle hs]

/-- The failure CHARGES the surprise: `β > 0` whenever `a ≠ λ`. -/
theorem beta_pos (a lam : ℝ) (hne : a ≠ lam) : 0 < (lam - a) / (exp (-a) - exp (-lam)) := by
  rcases lt_or_gt_of_ne hne with h | h
  · have := exp_lt_exp.mpr (show -lam < -a by linarith)
    exact div_pos (by linarith) (by linarith)
  · have := exp_lt_exp.mpr (show -a < -lam by linarith)
    exact div_pos_of_neg_of_neg (by linarith) (by linarith)

/-- **THE ORGANISM'S LAW AS THE UNITS' FLOW.** With `a = -log (7/10)` and `λ = -log (4/5)`: a failure window gives
`c = 7/10 c₀` and `s = 4/5 s₀ + c₀`; a reward window gives `c = 7/10 c₀ + 3/10`. -/
theorem organism_law (c₀ s₀ : ℝ) :
    confFail (-log (7 / 10)) c₀ 1 = 7 / 10 * c₀ ∧
      surpFail (-log (7 / 10)) (-log (4 / 5))
          ((-log (4 / 5) - -log (7 / 10)) / (exp (-(-log (7 / 10))) - exp (-(-log (4 / 5))))) c₀ s₀ 1
        = 4 / 5 * s₀ + c₀ ∧
      confReward (-log (7 / 10)) c₀ 1 = 7 / 10 * c₀ + 3 / 10 := by
  have h7 : exp (-(-log (7 / 10 : ℝ))) = 7 / 10 := by rw [neg_neg, exp_log (by norm_num)]
  have h4 : exp (-(-log (4 / 5 : ℝ))) = 4 / 5 := by rw [neg_neg, exp_log (by norm_num)]
  have hlt : log (7 / 10 : ℝ) < log (4 / 5) := log_lt_log (by norm_num) (by norm_num)
  have hne : -log (4 / 5 : ℝ) ≠ -log (7 / 10) := by intro h; linarith
  obtain ⟨hc, hs⟩ := fail_window (-log (7 / 10)) (-log (4 / 5)) c₀ s₀ hne
  refine ⟨by rw [hc, h7], by rw [hs, h4], by rw [reward_window, h7]; ring⟩

end

/-! ## Bounded theorem-graph surface -/

def node_fail_window : NodeMeta :=
  { decl := ``fail_window, rung := 0, kind := .proven, root := .mathematics,
    title := "Two linear units driven for one unit of time by a failure give c' = e^-a c and s' = e^-lam s + c when beta = (lam - a)/(e^-a - e^-lam)",
    paper := "ConfidenceSurpriseUnits.lean" }

def node_surpFail_unique : NodeMeta :=
  { decl := ``surpFail_unique, rung := 0, kind := .proven, root := .mathematics,
    title := "The surprise unit's closed form is the only differentiable solution of ds/dt = beta c - lam s from its start",
    paper := "ConfidenceSurpriseUnits.lean" }

def node_organism_law : NodeMeta :=
  { decl := ``organism_law, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.103, evidence_address lit: the evidence gate's slow variables as units"],
    title := "With a = -log 0.7 and lam = -log 0.8 the slow units' flow over one window is the organism's evidence-gate law",
    paper := "ConfidenceSurpriseUnits.lean; ConfidenceGate.lean" }

end Foundation.Rung0.ConfidenceSurpriseUnits

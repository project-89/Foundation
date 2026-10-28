/-
Rung 0 (a substrate design, stated over its own representation) — HOME-GATED FAILURE: WHEN A FAILURE REACHES A SLOT'S
CONFIDENCE ONLY THROUGH ITS HOME GAIN, A SPECIALIST CROSSES AT ITS SECOND FOREIGN FAILURE, HOWEVER MANY CONTEXTS THERE
ARE.

DESIGN 11.114 (organism.py, `failure_home`). Each slot carries a confidence `c` and a surprise `s` (ConfidenceGate,
ConfidenceSurpriseUnits). On a reward `c' = (1 - η) c + η`, `s' = 0`. On a failure the surprise charges by the
confidence, `s' = λ s + c`, and a crossing (`s' ≥ θ`) splits or revises. Without the gate the failure also lowers the
confidence, `c' = (1 - η) c`, so a slot right in a few of many contexts has its confidence held near its global success
rate, and CrossingScaling.lean bounds its crossings by `20 p³` per trial. With the gate the failure reaches the
confidence through `h = 1 - min(excess, 1)` (the slot's held home gain): `c' = (1 - η h) c`. A foreign failure (`h = 0`)
leaves the confidence alone.

WHAT IS PROVEN (kernel-checked; Mathlib only):
* `foreign_keeps`, `home_is_ungated`: `h = 0` leaves the confidence; `h = 1` is the ungated law.
* `gated_never_falls` (THE SPECIALIST KEEPS ITS CONFIDENCE): through any outcomes in which every failure is foreign and
  every reward is a reward, the confidence never falls below its start (`0 ≤ c₀ ≤ 1`).
* `two_foreign_cross` (THE CROSSING): from no surprise, two foreign failures in a row charge the surprise to `(1 + λ) c`;
  `organism_two_cross`: with the organism's `λ = 4/5` and `θ = 6/5`, that crosses whenever `c ≥ 2/3`.
* `organism_specialist_crosses`: so a slot whose confidence is at least 2/3 and whose failures are all foreign crosses at
  the second of any two consecutive failures, a rate set by its own failures and not by the number of contexts or
  actions (compare CrossingScaling's `20 p³`).
* `gate_between`: for `0 ≤ h ≤ 1` the gated law lies between keeping the confidence and the ungated law.

SCOPE: trial-indexed; `h` is given (it is the held excess at the cue's onset, organism.py `_home`); which slot wins, the
answer write and the split's race are left to the experiments (d335, d336). The implementation's `(1 - η h) c` equals
the units' flow with the channel open for time `h` (`(1 - η)^h c`) at `h = 0` and `h = 1` and lies within `0.014 c` of it
between (for `η = 3/10`); this module states the implementation's law.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.HomeGatedFailure

open Foundation.Meta

/-- The confidence after a failure reached through the home gain `h`. -/
def failConf (η h c : ℝ) : ℝ := (1 - η * h) * c

/-- The confidence after a reward. -/
def rewardConf (η c : ℝ) : ℝ := (1 - η) * c + η

/-- The surprise after a failure (charged by the confidence before it). -/
def failSurp (lam s c : ℝ) : ℝ := lam * s + c

theorem foreign_keeps (η c : ℝ) : failConf η 0 c = c := by unfold failConf; ring

theorem home_is_ungated (η c : ℝ) : failConf η 1 c = (1 - η) * c := by unfold failConf; ring

/-- For `0 ≤ h ≤ 1` (and `0 ≤ η ≤ 1`, `0 ≤ c`) the gated law lies between the ungated law and keeping the confidence. -/
theorem gate_between (η h c : ℝ) (hη0 : 0 ≤ η) (hh0 : 0 ≤ h) (hh1 : h ≤ 1) (hc : 0 ≤ c) :
    (1 - η) * c ≤ failConf η h c ∧ failConf η h c ≤ c := by
  unfold failConf
  constructor
  · have : η * h ≤ η := by nlinarith
    nlinarith
  · have : 0 ≤ η * h := mul_nonneg hη0 hh0
    nlinarith

/-- Outcomes for a specialist: `true` a reward, `false` a foreign failure (`h = 0`). -/
def confAfter (η : ℝ) : ℝ → List Bool → ℝ
  | c, [] => c
  | c, true :: os => confAfter η (rewardConf η c) os
  | c, false :: os => confAfter η (failConf η 0 c) os

/-- **THE SPECIALIST KEEPS ITS CONFIDENCE.** Through rewards and foreign failures the confidence never falls below its
start, for `0 ≤ η ≤ 1` and `0 ≤ c₀ ≤ 1`. -/
theorem gated_never_falls (η : ℝ) (hη0 : 0 ≤ η) (hη1 : η ≤ 1) :
    ∀ (os : List Bool) (c₀ : ℝ), 0 ≤ c₀ → c₀ ≤ 1 → c₀ ≤ confAfter η c₀ os := by
  intro os
  induction os with
  | nil => intro c₀ _ _; simp [confAfter]
  | cons o os ih =>
    intro c₀ h0 h1
    cases o with
    | true =>
      have hr0 : c₀ ≤ rewardConf η c₀ := by unfold rewardConf; nlinarith
      have hr1 : rewardConf η c₀ ≤ 1 := by unfold rewardConf; nlinarith
      have := ih (rewardConf η c₀) (by linarith) hr1
      simp only [confAfter]
      linarith
    | false =>
      have := ih (failConf η 0 c₀) (by rw [foreign_keeps]; exact h0) (by rw [foreign_keeps]; exact h1)
      simp only [confAfter]
      rw [foreign_keeps] at this ⊢
      exact this

/-- **THE CROSSING.** From no surprise, two foreign failures in a row (the confidence kept at `c`) charge the surprise
to `(1 + λ) c`. -/
theorem two_foreign_cross (lam c : ℝ) :
    failSurp lam (failSurp lam 0 c) (failConf 0 0 c) = (1 + lam) * c := by
  unfold failSurp failConf; ring

/-- With the organism's `λ = 4/5` and crossing line `θ = 6/5`: two foreign failures cross whenever `c ≥ 2/3`. -/
theorem organism_two_cross (c : ℝ) (hc : 2 / 3 ≤ c) : 6 / 5 ≤ failSurp (4 / 5) (failSurp (4 / 5) 0 c) c := by
  unfold failSurp; nlinarith

/-- **THE SPECIALIST CROSSES, WHATEVER THE NUMBER OF CONTEXTS.** With the organism's constants (`η = 3/10`, `λ = 4/5`,
`θ = 6/5`), a slot whose confidence is at least `2/3`, after any rewards and foreign failures, still has confidence at
least `2/3`, so the second of any two consecutive foreign failures crosses: from surprise `s ≥ 0` (a reward resets it to
`0`), the first failure charges it to at least `c`, the second to at least `(4/5) c + c ≥ 6/5`. -/
theorem organism_specialist_crosses (os : List Bool) (c₀ s : ℝ) (hc0 : 2 / 3 ≤ c₀) (hc1 : c₀ ≤ 1) (hs : 0 ≤ s) :
    let c := confAfter (3 / 10) c₀ os
    6 / 5 ≤ failSurp (4 / 5) (failSurp (4 / 5) s c) (failConf (3 / 10) 0 c) := by
  intro c
  have hc : c₀ ≤ c := gated_never_falls (3 / 10) (by norm_num) (by norm_num) os c₀ (by linarith) hc1
  rw [foreign_keeps]
  unfold failSurp
  nlinarith

/-! ## Bounded theorem-graph surface -/

def node_gated_never_falls : NodeMeta :=
  { decl := ``gated_never_falls, rung := 0, kind := .proven, root := .mathematics,
    title := "With failures reaching confidence only through the home gain, a specialist's confidence never falls through rewards and foreign failures",
    paper := "HomeGatedFailure.lean" }

def node_organism_specialist_crosses : NodeMeta :=
  { decl := ``organism_specialist_crosses, rung := 0, kind := .proven, root := .mathematics,
    title := "With the organism's constants a specialist of confidence at least 2/3 crosses at the second of any two consecutive foreign failures, independent of the number of contexts",
    paper := "HomeGatedFailure.lean" }

end Foundation.Rung0.HomeGatedFailure

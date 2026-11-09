/-
Rung 0 (the recall's read) — THE HELD-OUT FILLERS AND THE MOUTH FORM A LOOP. BELOW UNIT GAIN IT CANNOT RUN AWAY, AND A
WHOLE POPULATION WHOSE BUDGETS HOLD AT THE CLOSED LOOP STAYS HELD OUT IN EVERY STEADY STATE.

MouthCapture certifies one slot unit at a time, with the mouth's norm a measured input. DESIGN 11.214's recall trace
saw wrong answers start below the lit threshold: the mouth and the unlit filler slots storing one action amplify each
other. Below the switching amplitude a unit still responds to its drive (MouthCapture.held_out_response), and through
its answer column it pushes the mouth back (MouthCapture.slotPush_norm_le). read_cert.py reports the population's size
as `filler_sum_sq_by_action`, on which the per-unit certificate is silent (DESIGN 11.215, H-READ). This file closes the
loop for a population, one action at a time.

THE MODEL (plain reals; the steady state's relations are hypotheses). Fix an action `b` with unit code `c_b`.
* The mouth's overlap with it, `ω = |c_b^H m|`, is at most an outside part `ω0` plus `γ` times the population's pushes.
  - `ω0` is the winner's own push and the cue.
  - Each push is at most `β_k r_k`. `β_k = |c_b^H A_k|` is unit `k`'s answer column's overlap with the action: at most
    the column's norm, so at most `κ` under the answer bound. `r_k` is the unit's amplitude.
  - `γ ≥ 0` is the mouth's response to a push.
* Each unit `k` is a DrivenLighting unit under inhibition `I > 1/4`. Its total drive has norm `d_k = phi_I(r_k)`, at most
  `H_k + β_k ω`, where `H_k` is its key current plus the mouth's drive through every other direction.

WHAT IS PROVEN (kernel-checked; Mathlib, DrivenLighting and MouthCapture):
* `phi_eq_linear_add`, `response_le`: `phi_I(r) = r (I - 1/20) + r (r² - 1/2)²`. So in EVERY steady state, lit or not,
  `r (I - 1/20) ≤ d`: a unit's gain is at most `1/(I - 1/20)` whatever its state.
* `loop_closure`: with responses `r_k J ≤ H_k + β_k ω` (`J > 0`) and gain `g = γ Σ β_k² / J < 1`, the overlap obeys
  `ω ≤ (ω0 + γ Σ β_k H_k / J) / (1 - g)`. The population multiplies the outside overlap by at most `1/(1 - g)`.
* `loop_unbounded` (SHARPNESS): at `g = 1`, with no outside part and no other drive, every `ω` is consistent with the
  model, with responses `r_k = β_k ω / J`. No bound holds at unit gain.
* `gain_le_count`, `gain_lt_of_count`: under an answer bound `κ` (every `β_k ≤ κ`), `Σ β_k² ≤ N κ²`. So the gain is
  below 1 when `N κ² < J` and `γ ≤ 1`.
* `population_held_out` (THE POPULATION CERTIFICATE): suppose `γ Σ β_k² < I - 1/20`, and every unit's budget at the
  closed-loop overlap `ω*` holds, `H_k + β_k ω* ≤ r_th I`. Then every unit of the population is at or below the
  switching amplitude in every steady state. No unit is assumed held out: the response bound holds lit or not.
* `count_line`: under the answer bound 2 with `γ ≤ 1`, against a lit winner of power `P` (`I = 8 (P - LIT)`), the gain
  is below 1 whenever the population has fewer than `2 (P - LIT) - 1/80` units.
* `organism_loop_gain`, at the soft arm's smoke 3 (DESIGN 11.215; FCXP0KS, D16, 48 per combination):
  - the fillers' summed squared overlap with any action is at most 24 (read_cert.py: 7.9, 15.4, 22.6 and 23.2);
  - the winner's power is at least 6.44 in 95% of recalls;
  - so with `γ ≤ 1` the loop gain is below 0.52, and the population at most multiplies the outside overlap by 2.1.

SCOPE:
* steady states only, one action at a time;
* the mouth's response `γ` is an input, not derived from the mouth's units' dynamics;
* the hidden units couple only through the mouth (their internal block is zero, organism/body.py's coupling rules);
* no noise and no transient race.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.DrivenLighting
import Foundation.Rung0_Substrate.MouthCapture

namespace Foundation.Rung0.FillerLoop

open Foundation.Meta Finset

/-- The steady drive is linear in the amplitude plus a nonnegative remainder: `phi_I(r) = r (I - 1/20) + r (r² - 1/2)²`. -/
theorem phi_eq_linear_add (I r : ℝ) :
    DrivenLighting.phi I r = r * (I - 1 / 20) + r * (r ^ 2 - 1 / 2) ^ 2 := by
  unfold DrivenLighting.phi
  ring

/-- **THE RESPONSE BOUND, LIT OR NOT.** In every steady state `d = phi_I(r)` with `r ≥ 0`, `r (I - 1/20) ≤ d`. -/
theorem response_le {I r d : ℝ} (hr : 0 ≤ r) (hss : d = DrivenLighting.phi I r) : r * (I - 1 / 20) ≤ d := by
  rw [hss, phi_eq_linear_add]
  have : 0 ≤ r * (r ^ 2 - 1 / 2) ^ 2 := mul_nonneg hr (sq_nonneg _)
  linarith

/-- **THE LOOP'S CLOSURE.** Units with responses `r_k J ≤ H_k + β_k ω` push the mouth's overlap `ω ≤ ω0 + γ Σ β_k r_k`.
Below unit gain, `γ Σ β_k² < J`, the overlap is at most `(ω0 + γ Σ β_k H_k / J) / (1 - γ Σ β_k² / J)`. -/
theorem loop_closure {ι : Type*} (s : Finset ι) {J γ ω ω0 : ℝ} (β r H : ι → ℝ) (hJ : 0 < J) (hγ : 0 ≤ γ)
    (hβ : ∀ k ∈ s, 0 ≤ β k) (hresp : ∀ k ∈ s, r k * J ≤ H k + β k * ω)
    (hmouth : ω ≤ ω0 + γ * ∑ k ∈ s, β k * r k) (hgain : γ * ∑ k ∈ s, β k ^ 2 < J) :
    ω ≤ (ω0 + γ * (∑ k ∈ s, β k * H k) / J) / (1 - γ * (∑ k ∈ s, β k ^ 2) / J) := by
  set A := ∑ k ∈ s, β k ^ 2 with hA
  set B := ∑ k ∈ s, β k * H k with hB
  have hpush : ∀ k ∈ s, β k * r k * J ≤ β k * H k + β k ^ 2 * ω := by
    intro k hk
    have h := mul_le_mul_of_nonneg_left (hresp k hk) (hβ k hk)
    nlinarith [h]
  have hsum : (∑ k ∈ s, β k * r k) * J ≤ B + A * ω := by
    rw [hA, hB, Finset.sum_mul, Finset.sum_mul, ← Finset.sum_add_distrib]
    exact Finset.sum_le_sum hpush
  have h1 : ω * J ≤ ω0 * J + γ * (B + A * ω) := by
    have hm := mul_le_mul_of_nonneg_right hmouth hJ.le
    have h2 : γ * (∑ k ∈ s, β k * r k) * J ≤ γ * (B + A * ω) := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left hsum hγ
    nlinarith [hm, h2]
  have hJA : 0 < J - γ * A := by linarith
  have key : (ω0 + γ * B / J) / (1 - γ * A / J) = (ω0 * J + γ * B) / (J - γ * A) := by
    have hJ0 : J ≠ 0 := hJ.ne'
    have hden : 1 - γ * A / J = (J - γ * A) / J := by field_simp
    rw [hden, div_div_eq_mul_div]
    field_simp
  rw [key, le_div_iff₀ hJA]
  nlinarith [h1]

/-- **SHARPNESS: AT UNIT GAIN NO BOUND HOLDS.** If `γ Σ β_k² = J`, with no outside part and no other drive, every `ω`
satisfies the model with the responses `r_k = β_k ω / J`. -/
theorem loop_unbounded {ι : Type*} (s : Finset ι) {J γ : ℝ} (β : ι → ℝ) (hJ : 0 < J)
    (hgain : γ * ∑ k ∈ s, β k ^ 2 = J) (ω : ℝ) :
    (∀ k ∈ s, (β k * ω / J) * J ≤ 0 + β k * ω) ∧ ω ≤ 0 + γ * ∑ k ∈ s, β k * (β k * ω / J) := by
  refine ⟨fun k _ => by rw [div_mul_cancel₀ _ hJ.ne']; simp, ?_⟩
  have hs : ∑ k ∈ s, β k * (β k * ω / J) = (∑ k ∈ s, β k ^ 2) * ω / J := by
    rw [Finset.sum_mul, Finset.sum_div]
    exact Finset.sum_congr rfl fun k _ => by ring
  have : γ * ∑ k ∈ s, β k * (β k * ω / J) = ω := by
    rw [hs, show γ * ((∑ k ∈ s, β k ^ 2) * ω / J) = (γ * ∑ k ∈ s, β k ^ 2) * ω / J by ring, hgain]
    field_simp
  linarith

/-- Under an answer bound `κ`, the population's summed squared overlaps are at most its size times `κ²`. -/
theorem gain_le_count {ι : Type*} (s : Finset ι) {κ : ℝ} (β : ι → ℝ) (hβ0 : ∀ k ∈ s, 0 ≤ β k)
    (hβ : ∀ k ∈ s, β k ≤ κ) : ∑ k ∈ s, β k ^ 2 ≤ s.card * κ ^ 2 := by
  have h := Finset.sum_le_card_nsmul s (fun k => β k ^ 2) (κ ^ 2)
    (fun k hk => pow_le_pow_left₀ (hβ0 k hk) (hβ k hk) 2)
  simpa [nsmul_eq_mul] using h

/-- With the mouth's response at most 1, a population of `N` units under the answer bound `κ` has gain below 1 when
`N κ² < J`. -/
theorem gain_lt_of_count {ι : Type*} (s : Finset ι) {κ γ J : ℝ} (β : ι → ℝ) (hγ : γ ≤ 1)
    (hβ0 : ∀ k ∈ s, 0 ≤ β k) (hβ : ∀ k ∈ s, β k ≤ κ) (hcount : (s.card : ℝ) * κ ^ 2 < J) :
    γ * ∑ k ∈ s, β k ^ 2 < J := by
  have h1 := gain_le_count s β hβ0 hβ
  have h0 : 0 ≤ ∑ k ∈ s, β k ^ 2 := Finset.sum_nonneg fun k _ => sq_nonneg _
  have h2 : γ * ∑ k ∈ s, β k ^ 2 ≤ ∑ k ∈ s, β k ^ 2 := by nlinarith
  linarith

/-- **THE POPULATION CERTIFICATE.** Every unit of a population coupled through the mouth is at or below the switching
amplitude in every steady state when the loop's gain is below 1 at `J = I - 1/20` and each unit's budget holds at the
closed-loop overlap `ω* = (ω0 + γ Σ β_j H_j / J) / (1 - γ Σ β_j² / J)`: `H_k + β_k ω* ≤ r_th I`. -/
theorem population_held_out {ι : Type*} (s : Finset ι) {I rt γ ω ω0 : ℝ} (β r H d : ι → ℝ)
    (hI : 1 / 4 < I) (hrt0 : 0 ≤ rt) (hrt : rt ^ 4 - rt ^ 2 + 1 / 5 = 0) (hγ : 0 ≤ γ)
    (hβ : ∀ k ∈ s, 0 ≤ β k) (hr : ∀ k ∈ s, 0 ≤ r k)
    (hss : ∀ k ∈ s, d k = DrivenLighting.phi I (r k)) (hdrive : ∀ k ∈ s, d k ≤ H k + β k * ω)
    (hmouth : ω ≤ ω0 + γ * ∑ k ∈ s, β k * r k) (hgain : γ * ∑ k ∈ s, β k ^ 2 < I - 1 / 20)
    (hbudget : ∀ k ∈ s, H k + β k * ((ω0 + γ * (∑ j ∈ s, β j * H j) / (I - 1 / 20)) /
        (1 - γ * (∑ j ∈ s, β j ^ 2) / (I - 1 / 20))) ≤ rt * I) :
    ∀ k ∈ s, r k ≤ rt := by
  have hJ : 0 < I - 1 / 20 := by linarith
  have hresp : ∀ k ∈ s, r k * (I - 1 / 20) ≤ H k + β k * ω := fun k hk =>
    (response_le (hr k hk) (hss k hk)).trans (hdrive k hk)
  have hω := loop_closure s β r H hJ hγ hβ hresp hmouth hgain
  intro k hk
  refine DrivenLighting.held_out_below hI hrt0 hrt (hr k hk) (hss k hk) ?_
  calc d k ≤ H k + β k * ω := hdrive k hk
    _ ≤ H k + β k * ((ω0 + γ * (∑ j ∈ s, β j * H j) / (I - 1 / 20)) /
        (1 - γ * (∑ j ∈ s, β j ^ 2) / (I - 1 / 20))) := by
        have := mul_le_mul_of_nonneg_left hω (hβ k hk)
        linarith
    _ ≤ rt * I := hbudget k hk

/-- **THE COUNT LINE.** Under the answer bound 2 with the mouth's response at most 1, against one lit winner of power
`P` (inhibition `8 (P - LIT)`, MouthCapture.winnerInhibition), the loop's gain is below 1 whenever the population has
fewer than `2 (P - LIT) - 1/80` units. -/
theorem count_line {ι : Type*} (s : Finset ι) {γ P lit : ℝ} (β : ι → ℝ) (hγ : γ ≤ 1)
    (hβ0 : ∀ k ∈ s, 0 ≤ β k) (hβ : ∀ k ∈ s, β k ≤ 2) (hN : (s.card : ℝ) < 2 * (P - lit) - 1 / 80) :
    γ * ∑ k ∈ s, β k ^ 2 < MouthCapture.winnerInhibition P lit - 1 / 20 := by
  refine gain_lt_of_count s β hγ hβ0 hβ ?_
  unfold MouthCapture.winnerInhibition
  nlinarith

/-- **THE SOFT ARM'S LOOP, IN THE ORGANISM'S NUMBERS** (receipts: DESIGN 11.215, smoke 3, FCXP0KS at D16 and 48 per
combination, read_cert.py on its trained organism: the fillers' summed squared overlaps with the four actions are 7.9,
15.4, 22.6 and 23.2; the winner's power is at least 6.44 in 95% of the 212 owner recalls). With the summed overlap at
most 24, the mouth's response at most 1 and `LIT = 2 · 0.526²`, the loop's gain is below 0.52. The population then at
most multiplies the outside overlap by 2.1. -/
theorem organism_loop_gain {A γ P : ℝ} (hA0 : 0 ≤ A) (hA : A ≤ 24) (hγ : γ ≤ 1)
    (hP : 644 / 100 ≤ P) :
    γ * A / (MouthCapture.winnerInhibition P (2 * (526 / 1000) ^ 2) - 1 / 20) < 52 / 100 ∧
      1 / (1 - γ * A / (MouthCapture.winnerInhibition P (2 * (526 / 1000) ^ 2) - 1 / 20)) < 21 / 10 := by
  have hJ : 47 ≤ MouthCapture.winnerInhibition P (2 * (526 / 1000) ^ 2) - 1 / 20 := by
    unfold MouthCapture.winnerInhibition; nlinarith
  have hJpos : 0 < MouthCapture.winnerInhibition P (2 * (526 / 1000) ^ 2) - 1 / 20 := by linarith
  have hgA : γ * A ≤ 24 := by nlinarith
  have hg : γ * A / (MouthCapture.winnerInhibition P (2 * (526 / 1000) ^ 2) - 1 / 20) < 52 / 100 := by
    rw [div_lt_iff₀ hJpos]
    nlinarith
  refine ⟨hg, ?_⟩
  rw [div_lt_iff₀ (by linarith)]
  linarith

/-! ## Bounded theorem-graph surface -/

def node_response_le : NodeMeta :=
  { decl := ``response_le, rung := 0, kind := .proven, root := .mathematics,
    title := "A driven bistable unit's steady amplitude r satisfies r (I - 1/20) <= its drive, lit or not: phi_I(r) = r (I - 1/20) + r (r^2 - 1/2)^2",
    paper := "FillerLoop.lean; DrivenLighting.lean" }

def node_loop_closure : NodeMeta :=
  { decl := ``loop_closure, rung := 0, kind := .proven, root := .mathematics,
    title := "Units that respond linearly to the mouth and push it back multiply the mouth's outside overlap with an action by at most 1/(1 - g), g = gamma sum beta_k^2 / J < 1",
    paper := "FillerLoop.lean" }

def node_loop_unbounded : NodeMeta :=
  { decl := ``loop_unbounded, rung := 0, kind := .proven, root := .mathematics,
    title := "At unit loop gain, with no outside part and no other drive, every mouth overlap is consistent with the loop: the gain condition is sharp",
    paper := "FillerLoop.lean" }

def node_gain_lt_of_count : NodeMeta :=
  { decl := ``gain_lt_of_count, rung := 0, kind := .proven, root := .mathematics,
    title := "Under an answer bound kappa and a mouth response at most 1, a population of N units has loop gain below 1 when N kappa^2 < J",
    paper := "FillerLoop.lean" }

def node_population_held_out : NodeMeta :=
  { decl := ``population_held_out, rung := 0, kind := .proven, root := .mathematics,
    title := "A population coupled through the mouth is held out in every steady state, lit or not assumed, when its loop gain is below 1 and each unit's budget holds at the closed-loop overlap",
    paper := "FillerLoop.lean; MouthCapture.lean; DrivenLighting.lean" }

def node_count_line : NodeMeta :=
  { decl := ``count_line, rung := 0, kind := .proven, root := .mathematics,
    title := "Under the answer bound 2 against a winner of power P, the mouth-filler loop's gain is below 1 whenever the population has fewer than 2 (P - LIT) - 1/80 units",
    paper := "FillerLoop.lean; MouthCapture.lean" }

def node_organism_loop_gain : NodeMeta :=
  { decl := ``organism_loop_gain, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.215 smoke 3 (FCXP0KS, D16, 48 per combination), read_cert.py: filler_sum_sq_by_action 7.9, 15.4, 22.6, 23.2; winner power at least 6.44 in 95% of 212 owner recalls",
                "assumption: the mouth's response to a slot's push is at most 1 (gamma <= 1), not measured"],
    title := "At the soft arm's measured fillers (summed squared overlap at most 24 per action, winner power at least 6.44), the mouth-filler loop's gain is below 0.52: the fillers at most double the mouth's outside overlap (factor 2.1)",
    paper := "FillerLoop.lean; v15/DESIGN.md 11.215" }

end Foundation.Rung0.FillerLoop

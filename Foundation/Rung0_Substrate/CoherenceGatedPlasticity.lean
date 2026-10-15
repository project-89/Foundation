/-
Rung 0 (substrate) — COHERENCE-GATED PLASTICITY: a LOCAL coupling rule that computes cross-experience consistency.

Empirical source: nursery physical-consistency dev D18–D19 (`experiments/lm_core/nursery_gate_v0/v09/DERIVATION_MAP.md`).
v0.9.1's rule organ was computed by a digital pass over the literal archive (Review b5d8e9cc P2-5). Here each organ
coupling is treated as a phase oscillator entrained by sleep replay. Each replayed stimulus (a noise-averaged
prototype replayed through the body) delivers a drive phasor u_b with weight w_b. The coupling keeps the integrators
Z = Σ w_b u_b (its phase locks to arg Z), W = Σ w_b and V = Σ w_b r_b (r_b = vote reliability). Its strength is the
rectified margin max(0, |Z| − ρ·V). Dev (8 seeds, G2 held-out): body-measured drives + this rule reach 0.928 rule-only
(min 0.903), matching the digital twin's rule organ, at the exact threshold ρ*(N_eff) of `ConsistencyThreshold`.

WHAT IS PROVEN (kernel-checked; Mathlib only; standard axioms):
* `projection_le_resultant`: any weighted projection of the votes onto a unit direction is ≤ the weighted resultant.
* `locked_projection`: at the locked phase arg Z the projected drive is exactly |Z|. A phase-locked coupling feels the
  full resultant, so its averaged strength drift is |Z| − ρ·V.
* `drift_pos_iff`: that drift is positive iff C = |Z|/W > ρ·C_max, with C_max = V/W. The local rule's growth sign IS
  the consistency criterion of `ConsistencyThreshold` (C_max = 1 for exact votes).
* `noisy_unanimous_resultant_ge`: noisy unanimous votes e^{iε_b} v build a resultant ≥ Σ w_b cos ε_b. This extends
  `ConsistencyThreshold`'s exact-vote scope to noisy votes.

SCOPE (do not round up):
- Averaged (cycle-mean) dynamics only. No convergence-rate, stochastic-approximation or finite-sleep statement.
- No statement on which entries carry the rule, or on how the body measures the drives.
- The dev finding that ρ must stay at the exact ρ* (a noise-lowered threshold admits training-consistent spurious
  entries, D18) is empirical, not proven here.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.CoherenceGatedPlasticity

open Complex

/-- Any weighted projection of the votes onto a unit direction is at most the weighted resultant. -/
theorem projection_le_resultant {ι : Type*} (s : Finset ι) (w : ι → ℝ) (u : ι → ℂ) (v : ℂ) (hv : ‖v‖ = 1) :
    ∑ b ∈ s, w b * (u b * (starRingEnd ℂ) v).re ≤ ‖∑ b ∈ s, (w b : ℂ) * u b‖ := by
  have h1 : ∑ b ∈ s, w b * (u b * (starRingEnd ℂ) v).re
      = ((∑ b ∈ s, (w b : ℂ) * u b) * (starRingEnd ℂ) v).re := by
    rw [Finset.sum_mul, Complex.re_sum]
    refine Finset.sum_congr rfl (fun b _ => ?_)
    rw [mul_assoc, Complex.re_ofReal_mul]
  rw [h1]
  calc _ ≤ ‖(∑ b ∈ s, (w b : ℂ) * u b) * (starRingEnd ℂ) v‖ := Complex.re_le_norm _
    _ = ‖∑ b ∈ s, (w b : ℂ) * u b‖ := by rw [norm_mul, Complex.norm_conj, hv, mul_one]

/-- At the locked phase (the coupling's phase = arg of its accumulated drive Z) the projected drive is the full
resultant |Z|. -/
theorem locked_projection (Z : ℂ) (hZ : Z ≠ 0) :
    (Z * (starRingEnd ℂ) (Z / (‖Z‖ : ℂ))).re = ‖Z‖ := by
  have hn : (‖Z‖ : ℝ) ≠ 0 := norm_ne_zero_iff.mpr hZ
  rw [map_div₀, Complex.conj_ofReal, ← mul_div_assoc, Complex.mul_conj, Complex.normSq_eq_norm_sq]
  rw [show ((‖Z‖ ^ 2 : ℝ) : ℂ) / (‖Z‖ : ℂ) = ((‖Z‖ ^ 2 / ‖Z‖ : ℝ) : ℂ) by push_cast; ring]
  rw [Complex.ofReal_re]
  field_simp

/-- The averaged strength drift of the rectified coherence-gated rule is |Z| − ρ·V (projection minus
reliability-scaled dissipation); with total weight W > 0 it is positive exactly when the consistency C = |Z|/W
exceeds ρ times the noise ceiling C_max = V/W. -/
theorem drift_pos_iff (Zn V ρ W : ℝ) (hW : 0 < W) : 0 < Zn - ρ * V ↔ ρ * (V / W) < Zn / W := by
  rw [sub_pos, mul_div_assoc', div_lt_div_iff_of_pos_right hW]

/-- Noisy unanimity: votes u_b = e^{i ε_b} v (one direction v, phase errors ε_b) build a resultant of at least
Σ w_b cos ε_b. With exact votes (ε = 0) this is the full weight W (`ConsistencyThreshold.unanimous_resultant`). -/
theorem noisy_unanimous_resultant_ge {ι : Type*} (s : Finset ι) (w : ι → ℝ) (ε : ι → ℝ) (v : ℂ) (hv : ‖v‖ = 1) :
    ∑ b ∈ s, w b * Real.cos (ε b) ≤ ‖∑ b ∈ s, (w b : ℂ) * (Complex.exp ((ε b : ℂ) * Complex.I) * v)‖ := by
  have hvv : v * (starRingEnd ℂ) v = 1 := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, hv]; norm_num
  have key : ∀ b, (Complex.exp ((ε b : ℂ) * Complex.I) * v * (starRingEnd ℂ) v).re = Real.cos (ε b) := by
    intro b; rw [mul_assoc, hvv, mul_one, Complex.exp_ofReal_mul_I_re]
  calc ∑ b ∈ s, w b * Real.cos (ε b)
      = ∑ b ∈ s, w b * (Complex.exp ((ε b : ℂ) * Complex.I) * v * (starRingEnd ℂ) v).re := by
        refine Finset.sum_congr rfl (fun b _ => ?_); rw [key]
    _ ≤ _ := projection_le_resultant s w (fun b => Complex.exp ((ε b : ℂ) * Complex.I) * v) v hv


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_drift_pos_iff : Foundation.Meta.NodeMeta :=
  { decl := ``drift_pos_iff, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: averaged (cycle-mean) coupling dynamics; the organism computes the organ in closed form digitally"],
    title := "The locked coupling's strength drift is positive iff the consistency C = |Z|/W exceeds ρ·C_max",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_noisy_unanimous_resultant_ge : Foundation.Meta.NodeMeta :=
  { decl := ``noisy_unanimous_resultant_ge, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "Noisy unanimous votes e^{iε_b}v build a resultant ≥ Σ w_b cos ε_b",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.CoherenceGatedPlasticity

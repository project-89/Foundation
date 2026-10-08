/-
Rung 0 (substrate) — RECIPROCAL BACK-ACTION: in an energy-based (gradient, EP-legal) memory the readout term also
torques its own input, and a stiffer input clamp bounds the resulting feature corruption.

Empirical source: nursery v0.9 dev C1–C4 (`experiments/lm_core/nursery_gate_v0/v09/DESIGN.md`). The triadic organ
H_T = −Re Σ T_{i,jk} conj(w_i) w_j w_k drives the output from sensory pair products AND pulls the sensory phases off
the cue (H_T is reciprocal). An implanted optimal T reaches its feature-space accuracy in the real organism only when
the cue clamp is stiff (×16: 0.98 / 0.91 at 12 / 24 cues; W1's clamp: 0.60 / 0.49), and larger T is worse.

WHAT IS PROVEN (elementary trigonometry; kernel-checked):
* `stationary_sin_le`: a sensory phase deviation δ from its cue at a stationary point of clamp torque `κ sin δ`
  against a back-action torque `τ` with `|τ| ≤ B` obeys `|sin δ| ≤ B / κ`.
* `near_cos_ge`: on the near-cue branch `|δ| ≤ π/2`, `|sin δ| ≤ r ≤ 1` gives `√(1 − r²) ≤ cos δ`.
* `pair_alignment_ge`: for two such sites the pair feature `e^{i(δ_j+δ_k)}` keeps alignment
  `cos(δ_j + δ_k) ≥ 1 − 2 r²`.
* `pair_fidelity_of_clamp`: combining them, at stationarity on the near branch with `B ≤ κ`, every pair feature the
  organ reads keeps alignment at least `1 − 2 (B/κ)²` — which tends to 1 as the clamp stiffens (`κ → ∞`).

SCOPE (do not round up). Single-site stationary balance with a supplied torque bound `B` (for the organ,
`B ≤ Σ |T_{i,jk}| |w_i| |w_k|`); no dynamics, noise, amplitude, or multi-site self-consistency is modeled, and the
far branch (|δ| > π/2) is excluded. It states the DIRECTION of the C4 mechanism (fidelity rises with clamp stiffness,
falls with back-action), not the organism's accuracy.
-/
import Mathlib

namespace Foundation.Rung0.ReciprocalBackAction

/-- Stationary balance of clamp torque against a bounded back-action torque bounds the phase deviation's sine. -/
theorem stationary_sin_le (κ B τ δ : ℝ) (hκ : 0 < κ) (hτ : |τ| ≤ B) (hstat : κ * Real.sin δ = τ) :
    |Real.sin δ| ≤ B / κ := by
  rw [le_div_iff₀ hκ]
  have h := congrArg abs hstat
  rw [abs_mul, abs_of_pos hκ] at h
  rw [mul_comm]
  linarith

/-- On the near-cue branch, a small sine forces a large cosine. -/
theorem near_cos_ge (δ r : ℝ) (hδ : |δ| ≤ Real.pi / 2) (hs : |Real.sin δ| ≤ r) :
    Real.sqrt (1 - r ^ 2) ≤ Real.cos δ := by
  have hcos : 0 ≤ Real.cos δ := Real.cos_nonneg_of_mem_Icc ⟨by linarith [abs_le.mp hδ], (abs_le.mp hδ).2⟩
  rw [Real.sqrt_le_left hcos]
  have h1 : Real.sin δ ^ 2 ≤ r ^ 2 := by
    have := sq_abs (Real.sin δ); nlinarith [abs_nonneg (Real.sin δ)]
  nlinarith [Real.sin_sq_add_cos_sq δ]

/-- Two near-cue sites with `|sin| ≤ r ≤ 1` keep their pair feature aligned to at least `1 − 2r²`. -/
theorem pair_alignment_ge (a b r : ℝ) (hr : r ≤ 1) (ha : |a| ≤ Real.pi / 2) (hb : |b| ≤ Real.pi / 2)
    (hsa : |Real.sin a| ≤ r) (hsb : |Real.sin b| ≤ r) : 1 - 2 * r ^ 2 ≤ Real.cos (a + b) := by
  have hr0 : 0 ≤ r := le_trans (abs_nonneg _) hsa
  have hca := near_cos_ge a r ha hsa
  have hcb := near_cos_ge b r hb hsb
  have hsq : Real.sqrt (1 - r ^ 2) ^ 2 = 1 - r ^ 2 := Real.sq_sqrt (by nlinarith)
  have hs0 : 0 ≤ Real.sqrt (1 - r ^ 2) := Real.sqrt_nonneg _
  have hprod : 1 - r ^ 2 ≤ Real.cos a * Real.cos b := by
    rw [← hsq, sq]; exact mul_le_mul hca hcb hs0 (le_trans hs0 hca)
  have hsin : Real.sin a * Real.sin b ≤ r ^ 2 := by
    calc Real.sin a * Real.sin b ≤ |Real.sin a * Real.sin b| := le_abs_self _
      _ = |Real.sin a| * |Real.sin b| := abs_mul _ _
      _ ≤ r * r := mul_le_mul hsa hsb (abs_nonneg _) hr0
      _ = r ^ 2 := (sq r).symm
  rw [Real.cos_add]; linarith

/-- **Clamp stiffness bounds back-action corruption**: at stationarity on the near-cue branch with back-action
torques bounded by `B ≤ κ`, every pair feature keeps alignment at least `1 − 2 (B/κ)²`. -/
theorem pair_fidelity_of_clamp (κ B τa τb a b : ℝ) (hκ : 0 < κ) (hBκ : B ≤ κ)
    (hτa : |τa| ≤ B) (hτb : |τb| ≤ B) (ha : |a| ≤ Real.pi / 2) (hb : |b| ≤ Real.pi / 2)
    (hsa : κ * Real.sin a = τa) (hsb : κ * Real.sin b = τb) :
    1 - 2 * (B / κ) ^ 2 ≤ Real.cos (a + b) :=
  pair_alignment_ge a b (B / κ) ((div_le_one hκ).mpr hBκ) ha hb
    (stationary_sin_le κ B τa a hκ hτa hsa) (stationary_sin_le κ B τb b hκ hτb hsb)

/-- The fidelity floor rises monotonically to 1 as the clamp stiffens. -/
theorem fidelity_floor_mono (B κ₁ κ₂ : ℝ) (hB : 0 ≤ B) (h₁ : 0 < κ₁) (h12 : κ₁ ≤ κ₂) :
    1 - 2 * (B / κ₁) ^ 2 ≤ 1 - 2 * (B / κ₂) ^ 2 := by
  have h₂ : 0 < κ₂ := lt_of_lt_of_le h₁ h12
  have hdiv : B / κ₂ ≤ B / κ₁ := div_le_div_of_nonneg_left hB h₁ h12
  have h0 : 0 ≤ B / κ₂ := div_nonneg hB h₂.le
  nlinarith

end Foundation.Rung0.ReciprocalBackAction

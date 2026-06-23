/-
Rung 0 (substrate) — the R₀(2/π) VALUE as a kernel-certified interval bound (the flagship
cert → derived task; OPEN_DERIVATIONS.md kind-A).

GOAL: `|R₀(2/π) − 0.30320246| < 10⁻⁹` as a Lean `theorem` resting only on the allowlist axioms —
promoting `certs/R0_value/r0_cert.py` (floating-point scipy) to a kernel-certified bound. This is
what makes the 0.2975 erratum a *compile* failure forever, not just a test failure.

ARCHITECTURE (lowest-first; this file builds it in stages):
  Stage 1 — WALLIS: W n := ∫₀^π cosⁿθ dθ.  W 0 = π, W 1 = 0, recursion W(n+2)=(n+1)/(n+2)·W n
            (the `integral_cos_pow` boundary term vanishes on [0,π] since sin 0 = sin π = 0)
            ⇒ odd powers vanish, even powers W(2j) = π·C(2j,j)/4ʲ.
  Stage 2 — BRIDGE: I₀(K)=∑ⱼ (K/2)^{2j}/(j!)², I₁(K)=∑ⱼ (K/2)^{2j+1}/(j!(j+1)!) via integral_tsum.
  Stage 3 — ENCLOSURE: partial sum + geometric tail (ratio ≤ (K/2)² < 1/9 at K=2/π).
  Stage 4 — DIVIDE: interval-divide I₁/I₀ ⇒ the R₀(2/π) bound.

This file is built INCREMENTALLY and kept green at every stage; nothing is claimed `proven` until
`#print axioms` is clean. (Companion: `Bessel.lean` defines I₀,I₁,R₀ via the von Mises integral.)
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory

/-! ### Stage 1 — Wallis integrals `∫₀^π cosⁿθ dθ` -/

/-- `W n = ∫₀^π cosⁿθ dθ` — the Wallis integral on the half-period `[0,π]`. -/
noncomputable def W (n : ℕ) : ℝ := ∫ θ in (0:ℝ)..π, Real.cos θ ^ n

/-- `W 0 = π` (∫₀^π 1 = π). -/
theorem W_zero : W 0 = π := by
  unfold W; simp

/-- `W 1 = 0` (∫₀^π cos = sin π − sin 0 = 0). -/
theorem W_one : W 1 = 0 := by
  unfold W; simp [integral_cos]

/-- **Wallis recursion** `W(n+2) = (n+1)/(n+2)·W n`. The `integral_cos_pow` boundary term
`(cosᵇ·sin b − cosᵃ·sin a)/(n+2)` vanishes on `[0,π]` since `sin 0 = sin π = 0`. -/
theorem W_rec (n : ℕ) : W (n + 2) = (n + 1) / (n + 2) * W n := by
  unfold W
  rw [integral_cos_pow]
  simp [Real.sin_pi, Real.sin_zero]

/-- Odd Wallis integrals vanish: `W(2j+1) = 0`. -/
theorem W_odd (j : ℕ) : W (2 * j + 1) = 0 := by
  induction j with
  | zero => simpa using W_one
  | succ k ih =>
    have h : 2 * (k + 1) + 1 = (2 * k + 1) + 2 := by ring
    rw [h, W_rec, ih, mul_zero]

/-- **Even Wallis integrals in closed form**: `W(2j) = π·C(2j,j)/4ʲ` (central binomial).
By induction from `W 0 = π` via the recursion and the central-binomial recurrence
`(k+1)·C(k+1) = 2(2k+1)·C(k)`. -/
theorem W_even (j : ℕ) : W (2 * j) = π * (Nat.centralBinom j : ℝ) / 4 ^ j := by
  induction j with
  | zero => simp [W_zero, Nat.centralBinom_zero]
  | succ k ih =>
    have e : 2 * (k + 1) = 2 * k + 2 := by ring
    have hrec : ((k : ℝ) + 1) * (Nat.centralBinom (k + 1) : ℝ)
        = 2 * (2 * (k : ℝ) + 1) * (Nat.centralBinom k : ℝ) := by
      exact_mod_cast Nat.succ_mul_centralBinom_succ k
    rw [e, W_rec, ih]
    have hk1 : (2 * (k : ℝ) + 2) ≠ 0 := by positivity
    have h4 : (4 : ℝ) ^ k ≠ 0 := by positivity
    push_cast
    rw [pow_succ]
    field_simp
    linear_combination (-2 : ℝ) * hrec

end Foundation.Bessel

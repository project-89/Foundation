/-
Rung 0 (substrate) — the GENERAL modified Bessel family `Iₙ` and its three-term recurrence,
built from scratch (no axiom) via the von Mises integral, continuing `Bessel.lean`.

  Iₙ(K) = (1/π) ∫₀^π e^{K cos θ} cos(nθ) dθ

This PROMOTES corpus **LT-57 Theorem 4.1** (the spectral-ratio recursion) from carried to proven:
`EntropySpectrum.lean` had to leave it carried because the tree only knew `I₀, I₁`. With the full
family the recursion `r_{n+2} = r_n − (2(n+1)/K)·r_{n+1}` for `rₙ = Iₙ/I₀` is a THEOREM
(`spectralRatio_recurrence`), so ALL spectral ratios are determined by the coherence `C = r₁ = R₀`
and the coupling `K` — e.g. `r₂ = 1 − 2C/K` now follows by computation.

Proof route (deliberately light — a single FTC in θ plus product-to-sum, NO differentiation
under the integral / dominated convergence needed):
  g(θ) := e^{K cos θ} sin((n+1)θ) has g(0) = g(π) = 0, so ∫₀^π g′ = 0 (FTC-2). Expanding g′ and
  splitting the integral gives (n+1)·∫ e^{K cosθ} cos((n+1)θ) = K·∫ e^{K cosθ} sinθ sin((n+1)θ);
  product-to-sum (2 sin x sin y = cos(x−y) − cos(x+y)) turns the right side into
  (K/2)·(∫ e^{K cosθ} cos(nθ) − ∫ e^{K cosθ} cos((n+2)θ)), i.e. the three-term recurrence
  (n+1)·Iₙ₊₁ = (K/2)·(Iₙ − Iₙ₊₂).

Compatibility `In_zero`/`In_one` ties the family to the existing kernel-certified `I0/I1/R0` tree.
The LT-53 transfer-matrix reading `λₙ = 2π·Iₙ(K)` stays CARRIED CONTEXT (as in EntropySpectrum):
here the ratios are DEFINED in their Bessel form, which is what the transfer matrix delivers —
the `2π` cancels in every ratio.

Cite corpus `57_entropy_spectrum_correspondence_theorem.md` Theorem 4.1 (with LT-53 for the
transfer-matrix origin of the spectrum).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel

namespace Foundation.Bessel
open Real intervalIntegral MeasureTheory Filter Topology Foundation.Meta

/-- The modified Bessel family via the von Mises integral:
`Iₙ(K) = (1/π) ∫₀^π e^{K cos θ} cos(nθ) dθ`. -/
noncomputable def In (n : ℕ) (K : ℝ) : ℝ :=
  (1 / π) * ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos (n * θ)

/-! ### Compatibility with the existing `I0/I1` tree -/

/-- `I₀` is the `n = 0` member of the family (`cos(0·θ) = 1`). -/
theorem In_zero (K : ℝ) : In 0 K = I0 K := by
  unfold In I0
  congr 1
  refine intervalIntegral.integral_congr fun θ _ => ?_
  simp

/-- `I₁` is the `n = 1` member of the family (`cos(1·θ) = cos θ`). -/
theorem In_one (K : ℝ) : In 1 K = I1 K := by
  unfold In I1
  congr 1
  refine intervalIntegral.integral_congr fun θ _ => ?_
  simp

/-! ### The three-term recurrence -/

/-- Product-to-sum: `sin θ · sin((a+1)θ) = (cos(aθ) − cos((a+2)θ))/2`
(from `2 sin x sin y = cos(x−y) − cos(x+y)` with `x = θ`, `y = (a+1)θ`). -/
private theorem sin_mul_sin_succ (a θ : ℝ) :
    Real.sin θ * Real.sin ((a + 1) * θ)
      = (Real.cos (a * θ) - Real.cos ((a + 2) * θ)) / 2 := by
  have h := Real.two_mul_sin_mul_sin θ ((a + 1) * θ)
  rw [show θ - (a + 1) * θ = -(a * θ) by ring, show θ + (a + 1) * θ = (a + 2) * θ by ring,
    Real.cos_neg] at h
  linear_combination h / 2

/-- **The modified-Bessel three-term recurrence** `(n+1)·Iₙ₊₁(K) = (K/2)·(Iₙ(K) − Iₙ₊₂(K))`,
proven from the von Mises integral by a single FTC in `θ` (the boundary function
`e^{K cos θ} sin((n+1)θ)` vanishes at `0` and `π`) plus product-to-sum. No differentiation under
the integral is needed. (Equivalent to the classical `Iₙ₋₁(K) − Iₙ₊₁(K) = (2n/K)·Iₙ(K)`, shifted
to an ℕ-safe, `K = 0`-safe form.) -/
theorem In_recurrence (n : ℕ) (K : ℝ) :
    ((n : ℝ) + 1) * In (n + 1) K = (K / 2) * (In n K - In (n + 2) K) := by
  -- Continuity of every integrand in sight.
  have hcont0 : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos ((n : ℝ) * θ) := by
    fun_prop
  have hcont2 : Continuous fun θ => Real.exp (K * Real.cos θ) * Real.cos (((n : ℝ) + 2) * θ) := by
    fun_prop
  have hIntA : IntervalIntegrable (fun θ =>
      Real.exp (K * Real.cos θ) * (K * -Real.sin θ) * Real.sin (((n : ℝ) + 1) * θ))
      volume 0 π :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (K * Real.cos θ) * (K * -Real.sin θ) * Real.sin (((n : ℝ) + 1) * θ)).intervalIntegrable _ _
  have hIntB : IntervalIntegrable (fun θ =>
      Real.exp (K * Real.cos θ) * (Real.cos (((n : ℝ) + 1) * θ) * ((n : ℝ) + 1)))
      volume 0 π :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (K * Real.cos θ) * (Real.cos (((n : ℝ) + 1) * θ) * ((n : ℝ) + 1))).intervalIntegrable _ _
  have hInt : IntervalIntegrable (fun θ =>
      Real.exp (K * Real.cos θ) * (K * -Real.sin θ) * Real.sin (((n : ℝ) + 1) * θ)
        + Real.exp (K * Real.cos θ) * (Real.cos (((n : ℝ) + 1) * θ) * ((n : ℝ) + 1)))
      volume 0 π := hIntA.add hIntB
  -- The boundary function g(θ) = e^{K cos θ} sin((n+1)θ) and its derivative (product rule).
  have hderiv : ∀ θ ∈ Set.uIcc (0:ℝ) π,
      HasDerivAt (fun y => Real.exp (K * Real.cos y) * Real.sin (((n : ℝ) + 1) * y))
        (Real.exp (K * Real.cos θ) * (K * -Real.sin θ) * Real.sin (((n : ℝ) + 1) * θ)
          + Real.exp (K * Real.cos θ) * (Real.cos (((n : ℝ) + 1) * θ) * ((n : ℝ) + 1))) θ := by
    intro θ _
    have h1 : HasDerivAt (fun y => Real.exp (K * Real.cos y))
        (Real.exp (K * Real.cos θ) * (K * -Real.sin θ)) θ :=
      ((Real.hasDerivAt_cos θ).const_mul K).exp
    have h2 : HasDerivAt (fun y => Real.sin (((n : ℝ) + 1) * y))
        (Real.cos (((n : ℝ) + 1) * θ) * ((n : ℝ) + 1)) θ := by
      simpa only [mul_one, id_eq] using (((hasDerivAt_id θ).const_mul ((n : ℝ) + 1)).sin)
    exact h1.mul h2
  -- sin((n+1)π) = 0: the boundary term at π vanishes.
  have hsinπ : Real.sin (((n : ℝ) + 1) * π) = 0 := by
    have h := Real.sin_nat_mul_pi (n + 1)
    push_cast at h
    exact h
  -- FTC-2: ∫₀^π g′ = g(π) − g(0) = 0.
  have hftc : (∫ θ in (0:ℝ)..π,
      (Real.exp (K * Real.cos θ) * (K * -Real.sin θ) * Real.sin (((n : ℝ) + 1) * θ)
        + Real.exp (K * Real.cos θ) * (Real.cos (((n : ℝ) + 1) * θ) * ((n : ℝ) + 1)))) = 0 := by
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hInt]
    simp [hsinπ]
  -- First summand: product-to-sum turns it into −(K/2)·(∫ cos(nθ)-integrand − ∫ cos((n+2)θ)-integrand).
  have hA : (∫ θ in (0:ℝ)..π,
        Real.exp (K * Real.cos θ) * (K * -Real.sin θ) * Real.sin (((n : ℝ) + 1) * θ))
      = -(K / 2) * ((∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos ((n : ℝ) * θ))
          - ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos (((n : ℝ) + 2) * θ)) := by
    rw [← intervalIntegral.integral_sub (hcont0.intervalIntegrable _ _)
      (hcont2.intervalIntegrable _ _), ← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun θ _ => ?_
    have hps := sin_mul_sin_succ (n : ℝ) θ
    linear_combination (-K * Real.exp (K * Real.cos θ)) * hps
  -- Second summand: pull the constant (n+1) out.
  have hB : (∫ θ in (0:ℝ)..π,
        Real.exp (K * Real.cos θ) * (Real.cos (((n : ℝ) + 1) * θ) * ((n : ℝ) + 1)))
      = ((n : ℝ) + 1) * ∫ θ in (0:ℝ)..π,
          Real.exp (K * Real.cos θ) * Real.cos (((n : ℝ) + 1) * θ) := by
    rw [← intervalIntegral.integral_const_mul]
    exact intervalIntegral.integral_congr fun θ _ => by ring
  rw [intervalIntegral.integral_add hIntA hIntB, hA, hB] at hftc
  -- The bare-integral recurrence, then divide by π (kept symmetric: multiply hkey by 1/π).
  have hkey : ((n : ℝ) + 1) * (∫ θ in (0:ℝ)..π,
        Real.exp (K * Real.cos θ) * Real.cos (((n : ℝ) + 1) * θ))
      = (K / 2) * ((∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos ((n : ℝ) * θ))
          - ∫ θ in (0:ℝ)..π, Real.exp (K * Real.cos θ) * Real.cos (((n : ℝ) + 2) * θ)) := by
    linear_combination hftc
  unfold In
  push_cast
  linear_combination (1 / π) * hkey

/-! ### The LT-57 payoff: the spectral-ratio recursion (Theorem 4.1), PROMOTED carried → proven -/

/-- Spectral ratios `rₙ = Iₙ/I₀` (= `λₙ/λ₀` of the LT-53 transfer matrix — the `2π` in
`λₙ = 2π·Iₙ` cancels; carried context). -/
noncomputable def spectralRatio (n : ℕ) (K : ℝ) : ℝ := In n K / I0 K

/-- `r₀ = 1` (needs `I₀ > 0`). -/
theorem spectralRatio_zero (K : ℝ) : spectralRatio 0 K = 1 := by
  unfold spectralRatio
  rw [In_zero]
  exact div_self (I0_pos K).ne'

/-- `r₁ = R₀ = C`: the first spectral ratio IS the von Mises order parameter / coherence. -/
theorem spectralRatio_one (K : ℝ) : spectralRatio 1 K = R0 K := by
  unfold spectralRatio R0
  rw [In_one]

/-- **LT-57 Theorem 4.1 (spectral-ratio recursion), PROMOTED carried → proven**:
`r_{n+2} = r_n − (2(n+1)/K)·r_{n+1}` — corpus form `r_{n+1} = r_{n−1} − (2n/β)·rₙ`, shifted to
the ℕ-safe index. With `spectralRatio_zero`/`spectralRatio_one` this determines EVERY spectral
ratio from the coherence `C = r₁ = R₀(K)` and the coupling `K` alone — e.g.
`r₂ = 1 − 2C/K` by one application. -/
theorem spectralRatio_recurrence (n : ℕ) (K : ℝ) (hK : K ≠ 0) :
    spectralRatio (n + 2) K
      = spectralRatio n K - (2 * ((n : ℝ) + 1) / K) * spectralRatio (n + 1) K := by
  have h := In_recurrence n K
  -- Clear the K-denominator form of the recurrence first…
  have hgoal : K * In (n + 2) K = K * In n K - 2 * ((n : ℝ) + 1) * In (n + 1) K := by
    linear_combination (2 : ℝ) * h
  -- …then solve for Iₙ₊₂ (division by K ≠ 0)…
  have expand : In (n + 2) K = In n K - 2 * ((n : ℝ) + 1) / K * In (n + 1) K := by
    apply mul_left_cancel₀ hK
    have hcancel : K * (2 * ((n : ℝ) + 1) / K * In (n + 1) K)
        = 2 * ((n : ℝ) + 1) * In (n + 1) K := by
      field_simp
    rw [mul_sub, hcancel]
    exact hgoal
  -- …and divide by I₀ (ring identity in the ratios).
  unfold spectralRatio
  rw [expand]
  ring

/-! ### Node records (Rung 0) -/

/-- The family/tree compatibility node: `In 0 = I0`, `In 1 = I1` (decl points at `In_one`;
`In_zero` is its sibling in the same file). -/
def node_In_compat : NodeMeta :=
  { decl := ``In_one, rung := 0, kind := .proven, root := .mathematics,
    title := "General von Mises Bessel family Iₙ ties to the existing tree: I₍₀₎ = I0, I₍₁₎ = I1 (In_zero / In_one)",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md §4 (family needed for Thm 4.1); Bessel.lean I0/I1" }

/-- The three-term recurrence node. -/
def node_In_recurrence : NodeMeta :=
  { decl := ``In_recurrence, rung := 0, kind := .proven, root := .mathematics,
    title := "Modified-Bessel three-term recurrence (n+1)Iₙ₊₁ = (K/2)(Iₙ − Iₙ₊₂) — von Mises integral, FTC + product-to-sum, no axiom",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md §4; classical Iₙ₋₁ − Iₙ₊₁ = (2n/K)Iₙ in ℕ-safe form" }

/-- LT-57 Theorem 4.1, promoted. -/
def node_spectralRatio_recurrence : NodeMeta :=
  { decl := ``spectralRatio_recurrence, rung := 0, kind := .proven, root := .mathematics,
    title := "LT-57 Thm 4.1 PROMOTED carried→proven: spectral-ratio recursion r_{n+2} = r_n − (2(n+1)/K)·r_{n+1} (all ratios determined by C=r₁ and K)",
    paper := "corpus 57_entropy_spectrum_correspondence_theorem.md Thm 4.1 (transfer-matrix λₙ = 2πIₙ per LT-53 stays carried context — the 2π cancels in every ratio)" }

end Foundation.Bessel

/-
Rung 0 (substrate) — settled-state packaging for the binding contraction corollary.

The pointwise contraction results already prove that any two existing omega-limit points in the
strict-monotonicity region `C` coincide.  This file performs only the set-theoretic upgrade promised
in `docs/CONTRACTION_COROLLARY_DESIGN_2026-07-08.md` §1.3:

* an entire omega-limit set is a singleton when it is explicitly nonempty and wholly contained in
  `C`; and
* two such omega-limit sets are equal, even for different initial conditions.

The abstract statements retain the clamped-flow and bounded-below premises.  The restricted
Kuramoto statements use the constructed `restrictedKuramotoFlow`, which discharges those two
premises.  In both lanes, omega-limit nonemptiness and whole-set containment in `C` remain explicit.

HARD CEILINGS.  Nothing here proves omega-limit nonemptiness, point convergence, entry into or
trapping by `C`, global uniqueness outside `C`, or winner-take-all selection.  In particular,
singleton packaging of an explicitly nonempty omega-limit set is not a proof that an arbitrary
trajectory has an omega-limit point on the noncompact real-line lift.
-/
import Mathlib
import Foundation.Rung0_Substrate.RestrictedKuramotoFlow

namespace Foundation.Rung0

open Filter Topology InnerProductSpace
open scoped RealInnerProductSpace

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F] [CompleteSpace F]

/-! ### Abstract clamped-flow packaging -/

/-- An explicitly nonempty clamped omega-limit set wholly contained in the strict-monotonicity
region `C` is a singleton.

This is only equality packaging for the entire omega-limit set.  The hypotheses `hsub` and `hne`
are independent basin/precompactness premises; they are not consequences of `hflow`, `hbdd`, or
`hmono`. -/
theorem binding_omegaLimit_eq_singleton
    (H : E → ℝ) (g : E → E) (e₀ : E) (L : F →L[ℝ] E)
    (hH : Continuous H) (hgrad : ∀ z, HasGradientAt H (g z) z)
    (ϕ : Flow ℝ F) (x : F)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad g e₀ L z)) 0)
    (hbdd : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x)))
    (C : Set F) (hmono : StrictMonoGradOn (restrictedGrad g e₀ L) C)
    (hsub : omegaLimit atTop ϕ {x} ⊆ C)
    (hne : (omegaLimit atTop ϕ {x}).Nonempty) :
    ∃ y, omegaLimit atTop ϕ {x} = {y} := by
  obtain ⟨y, hy⟩ := hne
  refine ⟨y, Set.eq_singleton_iff_unique_mem.mpr ⟨hy, ?_⟩⟩
  intro z hz
  exact binding_omegaLimit_indep_of_init H g e₀ L hH hgrad ϕ x x hflow hbdd hbdd C hmono
    hz hy (hsub hz) (hsub hy)

/-- The settled-state set is independent of the initial condition when both entire omega-limit sets
are explicitly nonempty and wholly contained in the same strict-monotonicity region `C`.

The conclusion is equality of omega-limit sets.  It does not assert that either nonemptiness or
whole-set containment follows automatically from the flow. -/
theorem binding_settledState_indep_of_init
    (H : E → ℝ) (g : E → E) (e₀ : E) (L : F →L[ℝ] E)
    (hH : Continuous H) (hgrad : ∀ z, HasGradientAt H (g z) z)
    (ϕ : Flow ℝ F) (x₁ x₂ : F)
    (hflow : ∀ z, HasDerivAt (fun s => ϕ s z) (-(restrictedGrad g e₀ L z)) 0)
    (hbdd₁ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₁)))
    (hbdd₂ : BddBelow (Set.range fun t => restrictedEnergy H e₀ L (ϕ t x₂)))
    (C : Set F) (hmono : StrictMonoGradOn (restrictedGrad g e₀ L) C)
    (hsub₁ : omegaLimit atTop ϕ {x₁} ⊆ C)
    (hsub₂ : omegaLimit atTop ϕ {x₂} ⊆ C)
    (hne₁ : (omegaLimit atTop ϕ {x₁}).Nonempty)
    (hne₂ : (omegaLimit atTop ϕ {x₂}).Nonempty) :
    omegaLimit atTop ϕ {x₁} = omegaLimit atTop ϕ {x₂} := by
  obtain ⟨y₁, hset₁⟩ := binding_omegaLimit_eq_singleton H g e₀ L hH hgrad ϕ x₁ hflow
    hbdd₁ C hmono hsub₁ hne₁
  obtain ⟨y₂, hset₂⟩ := binding_omegaLimit_eq_singleton H g e₀ L hH hgrad ϕ x₂ hflow
    hbdd₂ C hmono hsub₂ hne₂
  have hy₁ : y₁ ∈ omegaLimit atTop ϕ {x₁} := by simp [hset₁]
  have hy₂ : y₂ ∈ omegaLimit atTop ϕ {x₂} := by simp [hset₂]
  have hy : y₁ = y₂ :=
    binding_omegaLimit_indep_of_init H g e₀ L hH hgrad ϕ x₁ x₂ hflow hbdd₁ hbdd₂ C hmono
      hy₁ hy₂ (hsub₁ hy₁) (hsub₂ hy₂)
  calc
    omegaLimit atTop ϕ {x₁} = {y₁} := hset₁
    _ = {y₂} := by rw [hy]
    _ = omegaLimit atTop ϕ {x₂} := hset₂.symm

/-! ### Constructed restricted-Kuramoto-flow packaging -/

variable {n m : ℕ}
local notation "Eₙ" => EuclideanSpace ℝ (Fin n)
local notation "Fₘ" => EuclideanSpace ℝ (Fin m)

/-- For the constructed restricted Kuramoto flow, an explicitly nonempty omega-limit set wholly
contained in `C` is a singleton.  Flow construction and energy boundedness are discharged by the
landed restricted-Kuramoto API; `hsub` and `hne` remain explicit. -/
theorem restrictedKuramoto_omegaLimit_eq_singleton
    (K : Fin n → Fin n → ℝ) (e₀ : Eₙ) (L : Fₘ →L[ℝ] Eₙ)
    (x : Fₘ) (C : Set Fₘ)
    (hmono : StrictMonoGradOn (restrictedGrad (kuramotoGrad K) e₀ L) C)
    (hsub : omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x} ⊆ C)
    (hne : (omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x}).Nonempty) :
    ∃ y, omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x} = {y} := by
  obtain ⟨y, hy⟩ := hne
  refine ⟨y, Set.eq_singleton_iff_unique_mem.mpr ⟨hy, ?_⟩⟩
  intro z hz
  exact restrictedKuramoto_omegaLimit_indep_of_init K e₀ L x x C hmono
    hz hy (hsub hz) (hsub hy)

/-- The entire omega-limit set of the constructed restricted Kuramoto flow is independent of the
initial condition when both sets are explicitly nonempty and wholly contained in the same
strict-monotonicity region `C`.

This discharges the old abstract `hflow` and `hbdd` premises only.  It does not discharge
nonemptiness, basin entry/trapping, global uniqueness, point convergence, or WTA selection. -/
theorem restrictedKuramoto_settledState_indep_of_init
    (K : Fin n → Fin n → ℝ) (e₀ : Eₙ) (L : Fₘ →L[ℝ] Eₙ)
    (x₁ x₂ : Fₘ) (C : Set Fₘ)
    (hmono : StrictMonoGradOn (restrictedGrad (kuramotoGrad K) e₀ L) C)
    (hsub₁ : omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₁} ⊆ C)
    (hsub₂ : omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₂} ⊆ C)
    (hne₁ : (omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₁}).Nonempty)
    (hne₂ : (omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₂}).Nonempty) :
    omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₁} =
      omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₂} := by
  obtain ⟨y₁, hset₁⟩ :=
    restrictedKuramoto_omegaLimit_eq_singleton K e₀ L x₁ C hmono hsub₁ hne₁
  obtain ⟨y₂, hset₂⟩ :=
    restrictedKuramoto_omegaLimit_eq_singleton K e₀ L x₂ C hmono hsub₂ hne₂
  have hy₁ : y₁ ∈ omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₁} := by
    simp [hset₁]
  have hy₂ : y₂ ∈ omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₂} := by
    simp [hset₂]
  have hy : y₁ = y₂ := restrictedKuramoto_omegaLimit_indep_of_init K e₀ L x₁ x₂ C hmono
    hy₁ hy₂ (hsub₁ hy₁) (hsub₂ hy₂)
  calc
    omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₁} = {y₁} := hset₁
    _ = {y₂} := by rw [hy]
    _ = omegaLimit atTop (restrictedKuramotoFlow K e₀ L) {x₂} := hset₂.symm

end Foundation.Rung0

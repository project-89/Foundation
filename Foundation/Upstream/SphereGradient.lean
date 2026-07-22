/-
Copyright (c) 2026 Project 89. All rights reserved.
Released under Apache 2.0 license as described in the file LICENSE.

This file imports ONLY Mathlib and is written as an upstream (PR-ready) contribution.
It contains NO `Foundation.*` imports and no substrate-specific definitions.
-/
import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.Calculus.Gradient.Basic
import Mathlib.Analysis.InnerProductSpace.Dual

/-!
# Gradient of a function restricted to the unit sphere

For a function `f : E → ℝ` on a real inner product space `E`, differentiable at a
point `x` on the unit sphere with ambient gradient `g` (`HasGradientAt f g x`), the
*constrained* (Riemannian) gradient of the restriction `f|_{sphere}` at `x` is the
orthogonal projection of `g` onto the tangent space of the sphere at `x`.

The tangent space of the unit sphere at `x` is the orthogonal complement `(ℝ ∙ x)ᗮ`,
and the orthogonal projection of `g` onto it is `g - ⟪x, g⟫ • x`.

This file proves, in purely vector-space / inner-product terms (no manifold
machinery), the substrate-sufficient core:

* `orthogonalComplement_singleton_starProjection` — the projection of `w` onto the
  orthogonal complement of a **unit** vector `v` is `w - ⟪v, w⟫ • v` (stated over
  `RCLike 𝕜`, so it covers both real and complex inner product spaces);
* `inner_projTangent_left_eq_zero` — the projected vector `g - ⟪x, g⟫ • x` is tangent
  (orthogonal to `x`);
* `projTangent_eq_starProjection` — `g - ⟪x, g⟫ • x` is exactly the orthogonal
  projection of `g` onto `(ℝ ∙ x)ᗮ`;
* `IsConstrainedGradient` and `isConstrainedGradient_projTangent` /
  `IsConstrainedGradient.unique` — a self-contained characterization of the
  constrained gradient as the unique tangent Riesz vector of the restricted
  differential, and that `g - ⟪x, g⟫ • x` is it;
* `IsConstrainedGradientFor` — the constrained gradient of the **actual function `f`**,
  characterised against `f`'s own within-sphere differential `fderiv ℝ f x` (not an
  abstract ambient vector);
* `HasGradientAt.isConstrainedGradient_sphere` — the bridge from the ambient
  `HasGradientAt f g x` hypothesis to the constrained gradient *of `f`*: on the tangent
  space, `projTangent x g` represents `f`'s differential. The differentiability
  hypothesis is load-bearing (consumed via `hf.hasFDerivAt.fderiv`).

The full *manifold* restatement (via `HasGradientWithinAt` / an intrinsic
Riemannian-gradient definition on `Metric.sphere`) is deliberately **not** attempted
here; see the accompanying design note. The vector-space characterization below is the
reusable, PR-worthy core and is exactly what a flat-ambient-space + tangent-projection
consumer needs.
-/

open scoped RealInnerProductSpace
open Submodule

namespace InnerProductSpace

section Projection

variable (𝕜 : Type*) {E : Type*} [RCLike 𝕜]
variable [NormedAddCommGroup E] [InnerProductSpace 𝕜 E]

local notation "⟪" x ", " y "⟫" => @inner 𝕜 _ _ x y

/-- Orthogonal projection onto the orthogonal complement of a **unit** vector.

For a unit vector `v`, the projection of `w` onto `(𝕜 ∙ v)ᗮ` is `w - ⟪v, w⟫ • v`.
This is the tangent-space projection used to build constrained/Riemannian gradients on
the unit sphere. Stated over `RCLike 𝕜`, so it applies to real and complex inner
product spaces alike. -/
theorem orthogonalComplement_singleton_starProjection
    {v : E} (hv : ‖v‖ = 1) (w : E) :
    (𝕜 ∙ v)ᗮ.starProjection w = w - ⟪v, w⟫ • v := by
  rw [starProjection_orthogonal_val, starProjection_unit_singleton 𝕜 hv]

end Projection

section Real

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The tangent projection of `g` at a sphere point `x`: the ambient gradient minus its
radial component, `g - ⟪x, g⟫ • x`. On the unit sphere this is the orthogonal
projection of `g` onto the tangent space `(ℝ ∙ x)ᗮ`. -/
def projTangent (x g : E) : E := g - (⟪x, g⟫_ℝ) • x

@[simp] theorem projTangent_def (x g : E) : projTangent x g = g - (⟪x, g⟫_ℝ) • x := rfl

/-- The tangent projection is tangent: it is orthogonal to `x` (for `x` on the unit
sphere). This says `g - ⟪x, g⟫ • x ∈ (ℝ ∙ x)ᗮ`. -/
theorem inner_projTangent_left_eq_zero {x : E} (hx : ‖x‖ = 1) (g : E) :
    ⟪x, projTangent x g⟫_ℝ = 0 := by
  have hxx : ⟪x, x⟫_ℝ = 1 := by
    rw [real_inner_self_eq_norm_sq, hx]; norm_num
  simp only [projTangent, inner_sub_right, inner_smul_right, hxx]
  ring

/-- `g - ⟪x, g⟫ • x` is exactly the orthogonal projection of `g` onto the tangent space
`(ℝ ∙ x)ᗮ` of the unit sphere at `x`. -/
theorem projTangent_eq_starProjection {x : E} (hx : ‖x‖ = 1) (g : E) :
    projTangent x g = (ℝ ∙ x)ᗮ.starProjection g := by
  rw [orthogonalComplement_singleton_starProjection ℝ hx, projTangent, real_inner_comm]

/-- Tangency membership form: `projTangent x g ∈ (ℝ ∙ x)ᗮ`. -/
theorem projTangent_mem_orthogonal {x : E} (hx : ‖x‖ = 1) (g : E) :
    projTangent x g ∈ (ℝ ∙ x)ᗮ := by
  rw [mem_orthogonal_singleton_iff_inner_right]
  exact inner_projTangent_left_eq_zero hx g

/-- **Constrained-gradient characterization.**

`t` is the constrained (Riemannian) gradient at a sphere point `x` of a function whose
ambient gradient is `g` iff `t` is tangent and represents the same linear functional as
`g` on the tangent space `(ℝ ∙ x)ᗮ`. -/
def IsConstrainedGradient (x g t : E) : Prop :=
  ⟪x, t⟫_ℝ = 0 ∧ ∀ v : E, ⟪x, v⟫_ℝ = 0 → ⟪t, v⟫_ℝ = ⟪g, v⟫_ℝ

/-- The projected ambient gradient `g - ⟪x, g⟫ • x` is a constrained gradient at `x`. -/
theorem isConstrainedGradient_projTangent {x : E} (hx : ‖x‖ = 1) (g : E) :
    IsConstrainedGradient x g (projTangent x g) := by
  refine ⟨inner_projTangent_left_eq_zero hx g, fun v hv => ?_⟩
  simp only [projTangent, inner_sub_left, inner_smul_left, RCLike.conj_to_real]
  rw [hv]
  ring

/-- The constrained gradient is unique: any two tangent Riesz vectors for the same
ambient gradient coincide. -/
theorem IsConstrainedGradient.unique {x g t₁ t₂ : E}
    (h₁ : IsConstrainedGradient x g t₁) (h₂ : IsConstrainedGradient x g t₂) :
    t₁ = t₂ := by
  obtain ⟨ht₁, hr₁⟩ := h₁
  obtain ⟨ht₂, hr₂⟩ := h₂
  -- `t₁ - t₂` is tangent and orthogonal to every tangent vector, hence to itself.
  have hdiff_tan : ⟪x, t₁ - t₂⟫_ℝ = 0 := by
    rw [inner_sub_right, ht₁, ht₂, sub_zero]
  have key : ∀ v : E, ⟪x, v⟫_ℝ = 0 → ⟪t₁ - t₂, v⟫_ℝ = 0 := by
    intro v hv
    rw [inner_sub_left, hr₁ v hv, hr₂ v hv, sub_self]
  have hself : ⟪t₁ - t₂, t₁ - t₂⟫_ℝ = 0 := key _ hdiff_tan
  exact sub_eq_zero.mp ((inner_self_eq_zero (𝕜 := ℝ)).mp hself)

/-- **Constrained gradient of an actual function `f`.**

`t` is the constrained (Riemannian) gradient at a sphere point `x` of the function `f`
iff `t` is tangent (`⟪x, t⟫ = 0`) and, on the tangent space `(ℝ ∙ x)ᗮ`, the linear
functional `v ↦ ⟪t, v⟫` agrees with the *actual differential of `f`*, `fderiv ℝ f x`.

Unlike `IsConstrainedGradient` — which characterises `t` against an abstract ambient
vector `g` — this predicate is stated directly against `f`'s within-sphere
differential, so a theorem concluding it is genuinely *about `f`*. -/
def IsConstrainedGradientFor (f : E → ℝ) (x t : E) : Prop :=
  ⟪x, t⟫_ℝ = 0 ∧ ∀ v : E, ⟪x, v⟫_ℝ = 0 → ⟪t, v⟫_ℝ = fderiv ℝ f x v

/-- **Bridge from the ambient gradient — with `f`'s derivative load-bearing.**

If `f : E → ℝ` has ambient gradient `g` at a point `x` on the unit sphere, then the
projected gradient `g - ⟪x, g⟫ • x` is the constrained (Riemannian) gradient *of `f`*
at `x`: on every tangent direction `v`, `⟪projTangent x g, v⟫ = (fderiv ℝ f x) v`, i.e.
the tangent vector `projTangent x g` represents `f`'s own within-sphere differential.

The differentiability hypothesis `hf` is consumed via `hf.hasFDerivAt.fderiv`, which
identifies `fderiv ℝ f x` with `toDual ℝ E g` and hence `(fderiv ℝ f x) v = ⟪g, v⟫`.
This is what makes the theorem a statement about `f`'s gradient on the sphere rather
than an abstract fact about the vector `g`. -/
theorem HasGradientAt.isConstrainedGradient_sphere [CompleteSpace E]
    {f : E → ℝ} {x g : E} (hx : ‖x‖ = 1) (hf : HasGradientAt f g x) :
    IsConstrainedGradientFor f x (projTangent x g) := by
  obtain ⟨htan, hrep⟩ := isConstrainedGradient_projTangent hx g
  refine ⟨htan, fun v hv => ?_⟩
  -- Generic core: `⟪projTangent x g, v⟫ = ⟪g, v⟫` on the tangent space.
  rw [hrep v hv]
  -- `hf` is load-bearing: it identifies `f`'s differential with `v ↦ ⟪g, v⟫`.
  rw [hf.hasFDerivAt.fderiv, InnerProductSpace.toDual_apply_apply]

end Real

end InnerProductSpace

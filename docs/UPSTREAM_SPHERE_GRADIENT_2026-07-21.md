# Upstream candidate: gradient of a function restricted to the unit sphere

Date: 2026-07-21
Branch: `lean/upstream-sphere-gradient-2026-07-21`
File: `Foundation/Upstream/SphereGradient.lean` (imports **only** Mathlib — PR-ready)

## Motivation

Bridge 3 of the mother-primitive (non-abelian / generic-unit-sphere sector) needed the
characterization that the **constrained (Riemannian) gradient** of `f|_{sphere}` equals
the **orthogonal projection of the ambient gradient onto the tangent space**. The
substrate works in a flat ambient inner-product space (`ℂ^{d×d}` with the real-part
inner product) and uses the tangent-projection formula directly, not intrinsic manifold
gradients. This is also a genuinely general, upstreamable fact.

## Survey — what Mathlib already has (at pin `v4.31.0-rc1`)

All citations relative to `.lake/packages/mathlib/Mathlib`.

Projection / orthogonal-complement algebra — **complete, reused directly**:

- `Submodule.starProjection`, `Submodule.orthogonalProjection` — `Analysis/InnerProductSpace/Projection/Basic.lean`.
- `starProjection_unit_singleton {v} (hv : ‖v‖ = 1) (w) : (𝕜 ∙ v).starProjection w = ⟪v, w⟫ • v` — `Projection/Basic.lean:417`.
- `starProjection_singleton` (non-unit form) — `Projection/Basic.lean:404`.
- `starProjection_orthogonal_val (u) : Kᗮ.starProjection u = u - K.starProjection u` — `Projection/Basic.lean:228`.
- `starProjection_add_starProjection_orthogonal`, `id_eq_sum_starProjection_self_orthogonalComplement` — `Projection/Basic.lean:522,551`.
- `Submodule.mem_orthogonal_singleton_iff_inner_right {u v} : v ∈ (𝕜 ∙ u)ᗮ ↔ ⟪u, v⟫ = 0` — `Analysis/InnerProductSpace/Orthogonal.lean:72` (the tangent-space membership predicate).

Gradient API — **present**:

- `HasGradientAt`, `HasGradientWithinAt`, `gradient`, `∇` — `Analysis/Calculus/Gradient/Basic.lean:57–82`.
- `hasGradientAt_iff_hasFDerivAt` etc. — Riesz bridge to `HasFDerivAt`.

Sphere geometry — **manifold structure present, but no constrained-gradient theorem**:

- `Geometry/Manifold/Instances/Sphere.lean` builds the smooth-manifold structure on
  `Metric.sphere 0 1` via stereographic charts whose model space is `(ℝ ∙ v)ᗮ` — this
  confirms the tangent space at `x` is `(ℝ ∙ x)ᗮ`, but the file exposes it only through
  charts (`stereoToFun`, `stereoInvFun`), not as a reusable tangent-space identity or a
  gradient-projection theorem.

**Verdict:** Mathlib has the projection algebra and the gradient API, but has **no**
"constrained gradient of a function on the sphere / a level set = projected ambient
gradient" statement, and no explicit "tangent space of the sphere = `(ℝ ∙ x)ᗮ`"
lemma decoupled from the charts. So we compose the existing pieces into the missing
general statement.

## What this file adds (new, general)

Namespace `InnerProductSpace`. Zero `sorry`; axioms = blessed three only.

1. `orthogonalComplement_singleton_starProjection (𝕜) {v} (hv : ‖v‖ = 1) (w) :`
   `(𝕜 ∙ v)ᗮ.starProjection w = w - ⟪v, w⟫ • v`
   — the tangent-space projection formula, over `RCLike 𝕜` (covers ℝ and ℂ). One-line
   composition of `starProjection_orthogonal_val` and `starProjection_unit_singleton`;
   the value is the packaged, named `w - ⟪v,w⟫•v` closed form.

2. `projTangent (x g : E) : E := g - ⟪x, g⟫_ℝ • x` (real inner product space) with:
   - `inner_projTangent_left_eq_zero (hx : ‖x‖ = 1) : ⟪x, projTangent x g⟫_ℝ = 0` (tangency),
   - `projTangent_mem_orthogonal : projTangent x g ∈ (ℝ ∙ x)ᗮ`,
   - `projTangent_eq_starProjection (hx : ‖x‖ = 1) : projTangent x g = (ℝ ∙ x)ᗮ.starProjection g`.

3. `IsConstrainedGradient (x g t : E) : Prop :=`
   `⟪x, t⟫_ℝ = 0 ∧ ∀ v, ⟪x, v⟫_ℝ = 0 → ⟪t, v⟫_ℝ = ⟪g, v⟫_ℝ`
   — a self-contained characterization of the Riemannian gradient as the unique tangent
   Riesz vector of the restricted differential. With:
   - `isConstrainedGradient_projTangent (hx : ‖x‖ = 1) : IsConstrainedGradient x g (projTangent x g)` (existence),
   - `IsConstrainedGradient.unique` (uniqueness — the difference is tangent and orthogonal to all tangents, hence self-orthogonal, hence zero).

4. `HasGradientAt.isConstrainedGradient_sphere [CompleteSpace E] (hx : ‖x‖ = 1)`
   `(hf : HasGradientAt f g x) : IsConstrainedGradient x g (projTangent x g)`
   — the bridge from the ambient `HasGradientAt` hypothesis to the constrained gradient.

## The core theorem, precisely

For a real inner product space `E`, `x` with `‖x‖ = 1`, and ambient gradient `g`:

> the constrained/Riemannian gradient of `f|_{sphere}` at `x` is
> `g − ⟪x, g⟫ • x`, which is (i) tangent (`⟪x, ·⟫ = 0`), (ii) equal to the orthogonal
> projection of `g` onto `(ℝ ∙ x)ᗮ`, and (iii) the unique tangent vector representing the
> ambient differential `v ↦ ⟪g, v⟫` on the tangent space.

## CLOSED / DEFERRED

- CLOSED: the vector-space / tangent-projection characterization (items 1–4). This is
  substrate-sufficient for bridge 3 (flat ambient + tangent projection).
- DEFERRED: the intrinsic **manifold** restatement — an actual
  `HasGradientWithinAt f (projTangent x g) (Metric.sphere 0 1) x` or a Riemannian-gradient
  definition on the `Sphere` manifold instance. `HasGradientWithinAt` is *not* the right
  vehicle: `gradientWithin` is not unique (any ambient Riesz rep, including `g` itself,
  restricts validly), so it does not capture "projected". The intrinsic statement requires
  a Riemannian-gradient-on-a-submanifold definition Mathlib does not yet have. The
  `IsConstrainedGradient` predicate here is the honest, general stand-in and the exact
  object the substrate consumes.

## Proposed PR framing

- Target file: `Mathlib/Analysis/InnerProductSpace/Projection/Basic.lean` for item 1
  (sits next to `starProjection_unit_singleton`), and a new small file
  `Mathlib/Analysis/Calculus/SphereGradient.lean` (or under
  `Geometry/Manifold/Instances/`) for items 2–4.
- Why general: no substrate-specific content; `RCLike`-parametrized where possible; the
  `IsConstrainedGradient` predicate is stated for any real inner product space.

### Axiom table

| Theorem | Axioms |
|---|---|
| `orthogonalComplement_singleton_starProjection` | propext, Classical.choice, Quot.sound |
| `isConstrainedGradient_projTangent` | propext, Classical.choice, Quot.sound |
| `IsConstrainedGradient.unique` | propext, Classical.choice, Quot.sound |
| `projTangent_eq_starProjection` | propext, Classical.choice, Quot.sound |
| `HasGradientAt.isConstrainedGradient_sphere` | propext, Classical.choice, Quot.sound |

### Referee checklist

- [ ] `‖v‖ = 1` hypothesis genuinely needed (non-unit form → `starProjection_singleton`).
- [ ] `RCLike` generality of item 1 is real (proof uses no ℝ-specific step).
- [ ] `IsConstrainedGradient` matches the standard Riemannian-gradient definition on a
      submanifold restricted to the tangent space.
- [ ] Uniqueness proof uses only `inner_self_eq_zero` (Hilbert not required for uniqueness;
      `CompleteSpace` only enters the `HasGradientAt` bridge via the Riesz `∇`).
- [ ] Naming aligns with Mathlib `starProjection_*` conventions.

## Consumption note for the bridge-3 agent

`SphereGradient.lean` is **not** imported into `Foundation.lean`'s main graph (kept a
standalone upstream candidate). To wire it, `import Foundation.Upstream.SphereGradient`
and use `InnerProductSpace.projTangent` / `isConstrainedGradient_projTangent` /
`projTangent_eq_starProjection`. The ambient space `ℂ^{d×d}` with the real-part inner
product is a real inner product space (and complete, finite-dim), so all hypotheses hold.

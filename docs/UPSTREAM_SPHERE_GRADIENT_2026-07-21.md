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

4. `IsConstrainedGradientFor (f : E → ℝ) (x t : E) : Prop :=`
   `⟪x, t⟫_ℝ = 0 ∧ ∀ v, ⟪x, v⟫_ℝ = 0 → ⟪t, v⟫_ℝ = fderiv ℝ f x v`
   — the constrained gradient of the **actual function `f`**, characterised against
   `f`'s own within-sphere differential `fderiv ℝ f x` (not an abstract vector `g`).

5. `HasGradientAt.isConstrainedGradient_sphere [CompleteSpace E] (hx : ‖x‖ = 1)`
   `(hf : HasGradientAt f g x) : IsConstrainedGradientFor f x (projTangent x g)`
   — the bridge from the ambient `HasGradientAt f g x` hypothesis to the constrained
   gradient **of `f`**: on the tangent space, `projTangent x g` represents `f`'s own
   differential. See the defect-3 repair note below for how `hf` is load-bearing.

## The core theorem, precisely

For a real inner product space `E`, `x` with `‖x‖ = 1`, and ambient gradient `g`:

> the constrained/Riemannian gradient of `f|_{sphere}` at `x` is
> `g − ⟪x, g⟫ • x`, which is (i) tangent (`⟪x, ·⟫ = 0`), (ii) equal to the orthogonal
> projection of `g` onto `(ℝ ∙ x)ᗮ`, and (iii) the unique tangent vector representing the
> ambient differential `v ↦ ⟪g, v⟫` on the tangent space — and, via `hf`, that ambient
> differential **is** `f`'s own differential: `⟪projTangent x g, v⟫ = (fderiv ℝ f x) v`
> for every tangent `v`.

## Defect-3 repair (2026-07-22): `hf` is now load-bearing

GT review flagged that the pre-repair bridge theorem accepted `_hf : HasGradientAt f g x`
and **never used it** — its conclusion `IsConstrainedGradient x g (projTangent x g)` was an
abstract fact about the vector `g`, provable as `isConstrainedGradient_projTangent hx g`
with no reference to `f`. The `f`-connection was decorative.

Repair: the conclusion is changed to the new predicate `IsConstrainedGradientFor f x t`,
whose functional side is `f`'s **actual** within-sphere differential `fderiv ℝ f x v`
(not `⟪g, v⟫`). The proof now consumes `hf` in its proof term:

```lean
theorem HasGradientAt.isConstrainedGradient_sphere [CompleteSpace E]
    {f : E → ℝ} {x g : E} (hx : ‖x‖ = 1) (hf : HasGradientAt f g x) :
    IsConstrainedGradientFor f x (projTangent x g) := by
  obtain ⟨htan, hrep⟩ := isConstrainedGradient_projTangent hx g
  refine ⟨htan, fun v hv => ?_⟩
  rw [hrep v hv]
  rw [hf.hasFDerivAt.fderiv, InnerProductSpace.toDual_apply_apply]
```

The step `rw [hf.hasFDerivAt.fderiv, …]` is where `hf` is load-bearing: `hf.hasFDerivAt`
gives `HasFDerivAt f (toDual ℝ E g) x`, and `.fderiv` rewrites the goal's `fderiv ℝ f x`
to `toDual ℝ E g`; `toDual_apply_apply` then evaluates it to `⟪g, v⟫`, closing against the
generic-core equation `⟪projTangent x g, v⟫ = ⟪g, v⟫`. Delete `hf` and the term fails to
typecheck (`fderiv ℝ f x` cannot be identified with `⟪g, ·⟫`). The theorem is now genuinely
about `f`'s gradient on the sphere.

The generic core (`IsConstrainedGradient`, `isConstrainedGradient_projTangent`,
`IsConstrainedGradient.unique`, and the `projTangent` algebra) is retained unchanged as the
reusable, `f`-independent core. Nothing was weakened or `sorry`-ed; build is GREEN and
axioms remain the blessed three.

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
| `IsConstrainedGradientFor` | propext, Classical.choice, Quot.sound |
| `HasGradientAt.isConstrainedGradient_sphere` (hf load-bearing) | propext, Classical.choice, Quot.sound |

### Referee checklist

- [ ] `‖v‖ = 1` hypothesis genuinely needed (non-unit form → `starProjection_singleton`).
- [ ] `RCLike` generality of item 1 is real (proof uses no ℝ-specific step).
- [ ] `IsConstrainedGradient` matches the standard Riemannian-gradient definition on a
      submanifold restricted to the tangent space.
- [ ] Uniqueness proof uses only `inner_self_eq_zero` (Hilbert not required for uniqueness;
      `CompleteSpace` only enters the `HasGradientAt` bridge via the Riesz `∇`).
- [ ] Naming aligns with Mathlib `starProjection_*` conventions.

## Companion upstream gap (recorded, not built here): Frobenius inner product on `Matrix`

Surfaced by the bridge-1 (Riesz) agent. At this pin there is **no**
`InnerProductSpace ℝ (Matrix m n ℂ)` (nor over `RCLike 𝕜`) instance. Confirmed by survey:

- `Analysis/Matrix/Normed.lean` gives `Matrix` its default norm = the **entrywise sup-norm**,
  which is not the Frobenius/ℓ² norm and does not come from an inner product.
- Inner-product-space instances near matrices exist only for `EuclideanSpace` / `PiLp 2`
  (`Analysis/InnerProductSpace/PiL2.lean`), `lp _ 2` (`l2Space.lean`), and tensor products
  (`InnerProductSpace/TensorProduct.lean:147`) — **none for `Matrix`**.
- Consequently the Frobenius inner product `⟪A, B⟫ = Re Tr(Aᴴ B)` is only a non-instance
  `def` in the substrate, so the abstract Riesz `toDual` cannot fire on `Matrix` directly —
  which is why bridge 1 had to close via explicit trace algebra.

Why it is general / PR-worthy: `Matrix m n 𝕜` (finite `m n`) with the Frobenius inner product
`∑ i j, conj (A i j) * (B i j)` is `RCLike`-general and is the natural type-synonym analogue
of the existing `EuclideanSpace`/`PiLp 2` instances (it is literally `PiLp 2` over `m × n`).
Target Mathlib file: a `Matrix`-flavored companion to `Analysis/InnerProductSpace/PiL2.lean`
(e.g. a `Matrix.frobenius`/`WithLp 2 (Matrix m n 𝕜)` synonym carrying the instance), mirroring
how `EuclideanSpace` wraps `PiLp 2` to avoid clobbering `Matrix`'s default sup-norm instance.

Impact on this deliverable: **none** — `SphereGradient.lean` is stated over an abstract real
inner product space, so once such a Frobenius instance exists the sphere-gradient result
applies to the substrate's `ℂ^{d×d}` ambient space with no change. It is listed here so the PR
package captures the full set of upstream gaps; it is intentionally **not** built in this file
(separate, larger, orthogonal contribution).

## Consumption note for the bridge-3 agent

Historical note: `SphereGradient.lean` began as a standalone upstream candidate. It is now imported
by `Foundation.lean` on the unified non-Abelian descendant and consumed by `BridgeLohe.lean`. Use
`InnerProductSpace.projTangent` / `isConstrainedGradient_projTangent` /
`projTangent_eq_starProjection`. The ambient space `ℂ^{d×d}` with the real-part inner
product is a real inner product space (and complete, finite-dim), so all hypotheses hold.

# Non-Abelian Rooting of the Mother Primitive — Complete Picture (2026-07-22)

**Branch:** `lean/nonabelian-unified-2026-07-22` (off merged junction `a517e744`).
**Status:** all three non-abelian bridges CLOSED, kernel-clean (zero sorry), one green `lake build`.
This is the consolidated review artifact reconciling the three bridge branches + their upstream
lemmas into ONE branch for GT review as the complete non-abelian rooting.

The individual per-bridge design docs are retained alongside this file:
`docs/BRIDGE_RIESZ_2026-07-21.md`, `docs/BRIDGE_SU2_2026-07-21.md`,
`docs/UPSTREAM_QUATERNION_SU2_2026-07-21.md`, `docs/UPSTREAM_SPHERE_GRADIENT_2026-07-21.md`,
`docs/BRIDGE_LOHE_2026-07-21.md`.

---

## The claim

The mother primitive's **non-abelian sector** — the SU(2)/quaternionic descent that drives the bond
energy `H_G` — is rooted rigorously in three steps, each closed in Lean over the flat ambient inner-
product space and, on the genuine SU(2)≅S³ route, on the concrete quaternions:

1. **Bridge 1 (Riesz):** the ambient DIFFERENTIAL of the bond is inner-product-with-an-explicit
   gradient vector. `bondReLin R V U = ⟪R·V, U⟫_F` for the real Frobenius inner product
   `⟪A,B⟫_F = Re Tr(Aᴴ B)`. The gradient VECTOR is the explicit matrix `R·V`; the mother-energy
   gradient is `−K·R·V` — the `−R·z_j` form of the derivation.

2. **Bridge 2 (SU(2)≅S³):** the genuine group isomorphism `unitary ℍ ≅ SU(2)` (accidental
   `Sp(1)≅SU(2)`), with the S³ side the Mathlib isometry `ℍ ≃ₗᵢ EuclideanSpace ℝ (Fin 4)`. A unit
   quaternion's image lies in the genuine `specialUnitaryGroup (Fin 2) ℂ` (unitary ∧ det=1), NOT
   merely the Frobenius sphere. The tangent-projection vector field is EQUIVARIANT under this
   isometry (naturality), upgrading the generic unit-sphere projection to the SU(2)-specific one.

3. **Bridge 3 (induced-metric = explicit Lohe flow):** the intrinsic induced-metric constrained
   gradient descent EQUALS the explicit Lohe ODE RHS `−tangentProj z g`. Closed by UNIQUENESS of the
   constrained gradient (`IsConstrainedGradient.unique`) — no intrinsic Riemannian gradient
   definition needed — and natural across SU(2)≅S³ (bridge 2).

Together: the non-abelian descent the mother primitive posits is the induced-metric gradient flow of
the bond energy on genuine SU(2), with an explicit ambient gradient vector.

---

## Per-bridge scoreboard (CLOSED + load-bearing consumed terms)

### Bridge 1 — Riesz representation (`Foundation/Rung0_Substrate/BridgeRiesz.lean`)
- **CLOSED (zero sorry):**
  - `bondReLin_eq_frobReInner` — `bondReLin R V U = ⟪R·V, U⟫_F` (the differential = ⟪gradient, ·⟫).
  - `bondReTr_hasGradientAt` — the Fréchet differential of the bond acts as `δU ↦ ⟪R·V, δU⟫_F`.
  - `frobReInner_riesz_generic` — records the abstract Mathlib `toDual` characterization the explicit
    vector instantiates.
- **Support (this file):** `frobReInner` (def), `frobReInner_symm`, `frobReInner_add_right`,
  `frobReInner_smul_right`, `frobReInner_self_nonneg`, `bondReTr_gradient` (= `R·V`).
- **Load-bearing consumed:** Mathlib `Matrix.trace_conjTranspose`, `Matrix.conjTranspose_mul`,
  `Complex.conj_re`; `bondReTr_hasFDerivAt` (from `MotherPrimitive`); `InnerProductSpace.toDual`
  (in the generic lemma).
- **Axiom line:** `[propext, Classical.choice, Quot.sound]`.

### Bridge 2 — SU(2)≅S³ (`Foundation/Rung0_Substrate/BridgeSU2.lean` + `Foundation/Upstream/QuaternionSU2.lean`)
- **CLOSED (zero sorry):**
  - `tangentProj_linearIsometryEquiv` — tangent projection is equivariant under any linear isometry.
  - `tangentProj_quaternion_sphere` — instantiated at the genuine ℍ≅ℝ⁴ identification.
  - Upstream: `toMatrixℂ_mem_specialUnitaryGroup` (unit quaternion → genuine SU(2)),
    `toMatrixℂ_injective`, `unitaryToSpecialUnitaryGroup_surjective`,
    `unitaryMulEquivSpecialUnitaryGroup` (bundled group iso `unitary ℍ ≅ SU(2)`).
- **Support (upstream):** `toMatrixℂFun`, `toMatrixℂFun_mul`, `toMatrixℂFun_one`, `toMatrixℂ`
  (ℝ-algebra hom), `toMatrixℂ_conjTranspose_mul`, `toMatrixℂ_det`,
  `normSq_eq_one_of_mem_unitary`, `exists_quaternion_toMatrixℂ_eq`.
- **Load-bearing consumed:** `Quaternion.linearIsometryEquivTuple` (Mathlib ℍ ≃ₗᵢ EuclideanSpace ℝ
  (Fin 4)); `Matrix.specialUnitaryGroup`, `unitary ℍ`.
- **Axiom line:** `[propext, Classical.choice, Quot.sound]`.

### Bridge 3 — induced-metric = explicit Lohe flow (`Foundation/Rung0_Substrate/BridgeLohe.lean`)
- **CLOSED (zero sorry):**
  - `induced_metric_lohe_flow_eq` — explicit Lohe velocity = the unique induced-metric constrained
    gradient (closed by uniqueness).
  - `lohe_flow_eq_induced_metric_gradient_flow` — the `HasGradientAt` energy form.
  - `loheVelocity_quaternion_sphere` — SU(2)≅S³ naturality of the flow.
  - `tangentProj_eq_projTangent` — mother-primitive `tangentProj` ≡ upstream `projTangent`
    (via `real_inner_comm`); `loheVelocity` (def); `loheVelocity_linearIsometryEquiv`;
    `lohe_drive_is_frobRiesz` (ties the Lohe drive to bridge-1's Frobenius Riesz vector).
- **Load-bearing consumed:** from SphereGradient — `IsConstrainedGradient.unique`,
  `isConstrainedGradient_projTangent`, `HasGradientAt.isConstrainedGradient_sphere`; from bridge 2 —
  `tangentProj_linearIsometryEquiv`, `Quaternion.linearIsometryEquivTuple`; from bridge 1 —
  `bondReLin_eq_frobReInner` / `bondReTr_gradient`.
- **Axiom line:** `[propext, Classical.choice, Quot.sound]`.

### Upstream — Sphere-gradient (`Foundation/Upstream/SphereGradient.lean`)
- **CLOSED (zero sorry):** `orthogonalComplement_singleton_starProjection`, `projTangent` (def),
  `inner_projTangent_left_eq_zero`, `projTangent_eq_starProjection`, `projTangent_mem_orthogonal`,
  `IsConstrainedGradient` (def), `isConstrainedGradient_projTangent`,
  `IsConstrainedGradient.unique`, `HasGradientAt.isConstrainedGradient_sphere`.
- **Axiom line:** `[propext, Classical.choice, Quot.sound]`.

---

## Full axiom table

`#print axioms` on every bridge + upstream theorem — all identical:

| Theorem | Axioms |
|---|---|
| `InnerProductSpace.projTangent_eq_starProjection` | propext, Classical.choice, Quot.sound |
| `InnerProductSpace.isConstrainedGradient_projTangent` | propext, Classical.choice, Quot.sound |
| `InnerProductSpace.IsConstrainedGradient.unique` | propext, Classical.choice, Quot.sound |
| `InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere` | propext, Classical.choice, Quot.sound |
| `Quaternion.toMatrixℂ_mem_specialUnitaryGroup` | propext, Classical.choice, Quot.sound |
| `Quaternion.toMatrixℂ_injective` | propext, Classical.choice, Quot.sound |
| `Quaternion.unitaryToSpecialUnitaryGroup_surjective` | propext, Classical.choice, Quot.sound |
| `Quaternion.unitaryMulEquivSpecialUnitaryGroup` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.bondReLin_eq_frobReInner` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.bondReTr_hasGradientAt` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.frobReInner_riesz_generic` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.tangentProj_linearIsometryEquiv` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.tangentProj_quaternion_sphere` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.tangentProj_eq_projTangent` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.induced_metric_lohe_flow_eq` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.lohe_flow_eq_induced_metric_gradient_flow` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.loheVelocity_quaternion_sphere` | propext, Classical.choice, Quot.sound |
| `Foundation.Rung0.lohe_drive_is_frobRiesz` | propext, Classical.choice, Quot.sound |

No `sorryAx`, no custom axioms. The three-axiom set is Mathlib's standard classical foundation.

---

## The ONE deferred item (precise)

**Missing instance:** `InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` with the **Frobenius** norm.

Mathlib's DEFAULT norm on `Matrix` is the entrywise sup-norm (under which
`bondReTr_hasFDerivAt` typechecks) — NOT an inner-product norm — and the Frobenius structures
(`Matrix.frobeniusNormedAddCommGroup`, …) are supplied as non-instance `def`s (to avoid a norm
diamond) that stop at `NormedAddCommGroup` / `NormedSpace`, never reaching `InnerProductSpace`.

**What is deferred:** LITERALLY instantiating the abstractly-proven, `E`-generic statements at
`E = Matrix (Fin d) (Fin d) ℂ` — i.e. the redundant `Matrix`-coordinate RESTATEMENTS of bridge 1's
`toDual` form and bridge 3's induced-metric identification on the concrete matrix substrate.

**What is NOT deferred (fully closed):** the genuine SU(2) content. The `E = ℍ ≅ EuclideanSpace ℝ
(Fin 4)` route HAS the inner-product instance, so bridge 1's explicit gradient vector, bridge 2's
genuine-SU(2) iso, and bridge 3's induced-metric Lohe flow are ALL established on genuine SU(2)/S³.
Bridge 1 closes the same statement `toDual` would by exhibiting the representing vector `R·V`
explicitly. Supplying the one Frobenius-Matrix instance makes the Matrix-typed restatements literal;
it adds no new mathematical content.

---

## Upstream PR package inventory (Mathlib-import-only, PR-ready)

These `Foundation/Upstream/*.lean` files depend only on Mathlib and are general-purpose — candidates
for upstream contribution:

| File | Content | PR target (Mathlib) | Why general |
|---|---|---|---|
| `Foundation/Upstream/SphereGradient.lean` | `projTangent` tangent projection on the unit sphere of any real inner-product space; `IsConstrainedGradient` + its UNIQUENESS; `HasGradientAt → constrained gradient` | `Mathlib/Analysis/InnerProductSpace/` (near `Orthogonal`/`Projection`); `Mathlib/Geometry/Manifold/` sphere | Works over any `[NormedAddCommGroup E] [InnerProductSpace ℝ E]`; no lattice content. Constrained-gradient uniqueness is a broadly useful optimization primitive. |
| `Foundation/Upstream/QuaternionSU2.lean` | `ℍ → Matrix (Fin 2) (Fin 2) ℂ` ℝ-algebra hom; unit quaternion ∈ `specialUnitaryGroup`; injectivity, det, surjectivity onto SU(2); bundled group iso `unitary ℍ ≃* SU(2)` | `Mathlib/Algebra/Quaternion.lean` / `Mathlib/LinearAlgebra/UnitaryGroup.lean` | The accidental iso `Sp(1) ≅ SU(2)` is standard mathematics currently absent from Mathlib; purely quaternion + matrix. |
| **Companion (deferred, to author):** `InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` Frobenius instance | The Frobenius real inner product `Re Tr(Aᴴ B)` promoted from non-instance `def` to an `InnerProductSpace` instance (namespaced to avoid the default sup-norm diamond) | `Mathlib/Analysis/Matrix.lean` (Frobenius section) | Also FINISHES the deferred restatements above — the single companion that makes the Matrix-typed forms literal. General linear-algebra content. |

---

## Reproduction

```
git checkout lean/nonabelian-unified-2026-07-22
lake build           # green, 8558 jobs, cache-replayed
```

Axiom table reproduced by `#print axioms` on the theorems listed above.

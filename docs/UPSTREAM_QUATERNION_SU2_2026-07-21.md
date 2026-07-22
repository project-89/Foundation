# Upstream (Mathlib-PR-ready): unit quaternions ≅ SU(2) ≅ S³ (2026-07-21/22)

**File:** `Foundation/Upstream/QuaternionSU2.lean` · **Branch:** `lean/bridge-su2-2026-07-21`.
**Imports:** ONLY `Mathlib` (no `Foundation.*`) — genuinely liftable into Mathlib unchanged.
**Build:** `lake build` GREEN, warm-cache reuse. **Sorries:** ZERO. **Axioms:** blessed three on every
declaration (`propext, Classical.choice, Quot.sound`).

This node supplies the explicit quaternion ↔ SU(2) identification that Mathlib **lacks** at the pin
(`leanprover/lean4:v4.31.0-rc1`), the classical accidental isomorphism `Sp(1) ≅ SU(2)`.

## What Mathlib ALREADY has (used, not rebuilt)

- `Quaternion ℝ` (`ℍ`) with `normSq : ℍ →*₀ ℝ`, `normSq_def'`, `star_mul_self`, `self_mul_star`.
- `InnerProductSpace ℝ ℍ` and `Quaternion.linearIsometryEquivTuple : ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)`
  (the S³ side — its unit sphere is S³).
- `unitary ℍ` is a `Group` (`Mathlib/Algebra/Star/Unitary.lean`); it **is** the group of unit
  quaternions.
- `Matrix.unitaryGroup` / `Matrix.specialUnitaryGroup`, `mem_unitaryGroup_iff(')`,
  `mem_specialUnitaryGroup_iff`; `Matrix.adjugate_fin_two_of`, `Matrix.inv_eq_right_inv`,
  `Matrix.inv_def`, `Matrix.det_fin_two`, `Matrix.mul_fin_two`.

**A search at the pin found NO SU(2)↔quaternion / Spin(3) identification** — that is exactly the gap
this file fills.

## What was BUILT (all zero-sorry)

| Declaration | Statement |
|---|---|
| `Quaternion.toMatrixℂ` | explicit ℝ-algebra hom `ℍ →ₐ[ℝ] Matrix (Fin 2) (Fin 2) ℂ`, `q ↦ !![w+xi, y+zi; -y+zi, w-xi]` |
| `Quaternion.toMatrixℂ_conjTranspose_mul` | `(toMatrixℂ q)ᴴ * toMatrixℂ q = normSq q • 1` |
| `Quaternion.toMatrixℂ_det` | `det (toMatrixℂ q) = normSq q` |
| `Quaternion.toMatrixℂ_mem_specialUnitaryGroup` | `normSq q = 1 → toMatrixℂ q ∈ specialUnitaryGroup (Fin 2) ℂ` (**genuine SU(2)**) |
| `Quaternion.toMatrixℂ_injective` | representation is faithful |
| `Quaternion.normSq_eq_one_of_mem_unitary` | `u ∈ unitary ℍ → normSq u = 1` |
| `Quaternion.unitaryToSpecialUnitaryGroup` | group hom `unitary ℍ →* specialUnitaryGroup (Fin 2) ℂ` |
| `Quaternion.unitaryToSpecialUnitaryGroup_injective` / `_surjective` | bijective |
| `Quaternion.exists_quaternion_toMatrixℂ_eq` | SU(2) normal form: every `M ∈ SU(2)` is `toMatrixℂ q`, `normSq q = 1` |
| `Quaternion.unitaryMulEquivSpecialUnitaryGroup` | **the bundled `MulEquiv`: `unitary ℍ ≃* Matrix.specialUnitaryGroup (Fin 2) ℂ`** |

The centerpiece `unitaryMulEquivSpecialUnitaryGroup` is the explicit **group isomorphism**
unit-quaternions ≅ SU(2), built via `MulEquiv.ofBijective` from injectivity + surjectivity.
Surjectivity is the classical 2×2 special-unitary normal form, proved here from
`star M = M⁻¹ = adjugate M` (det = 1).

**GENUINE SU(2), not the generic sphere.** `toMatrixℂ_mem_specialUnitaryGroup` lands in
`Matrix.specialUnitaryGroup (Fin 2) ℂ` = unitary ∧ det = 1 (proved via `mem_unitaryGroup_iff'` +
`toMatrixℂ_conjTranspose_mul` and `toMatrixℂ_det`). A generic Frobenius-unit 2×2 matrix is NOT
unitary; only a **unit quaternion's** image is. This is the hard-scope requirement satisfied.

## S³ side

The isometric identification unit-quaternions ≅ S³ is the Mathlib isometry
`Quaternion.linearIsometryEquivTuple : ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)`; being a
`LinearIsometryEquiv` it carries `Metric.sphere (0:ℍ) 1` isometrically onto
`Metric.sphere (0 : EuclideanSpace ℝ (Fin 4)) 1 = S³`. No new lemma was required for the isometry
itself; the vector-field invariance downstream (bridge file) closes directly on it via
`LinearIsometryEquiv.inner_map_map`. (A bundled sphere-subtype `IsometryEquiv` — restricting the
linear isometry to the spheres — is an easy optional add; not needed for bridge 2.)

## Proposed PR framing

- **Target file in Mathlib:** `Mathlib/Analysis/Quaternion.lean` (already has
  `linearIsometryEquivTuple` and the `InnerProductSpace ℍ` structure), or a new
  `Mathlib/LinearAlgebra/Quaternion/SU2.lean`.
- **General, not substrate-special:** every statement is about `Quaternion ℝ`,
  `Matrix.specialUnitaryGroup (Fin 2) ℂ`, `unitary ℍ` — Mathlib namespaces/types only.
- **Value:** fills a genuine gap (the `Sp(1) ≅ SU(2)` accidental isomorphism, useful for Spin(3),
  rotation groups, and quaternionic representation theory).
- **Remaining polish before an actual PR:** the `unusedSimpArgs` linter flags several redundant
  `simp only` arguments in the `fin_cases`-driven entrywise proofs (they are unused in the *combined*
  call because different branches need different subsets); trimming them is mechanical and does not
  affect correctness. Optionally add the bundled sphere `IsometryEquiv` and a `ContinuousMulEquiv` /
  `Homeomorph` refinement.

## Axiom table (`#print axioms`)

| Declaration | Axioms |
|---|---|
| `toMatrixℂ_mem_specialUnitaryGroup` | `[propext, Classical.choice, Quot.sound]` |
| `toMatrixℂ_det` | `[propext, Classical.choice, Quot.sound]` |
| `unitaryToSpecialUnitaryGroup_injective` | `[propext, Classical.choice, Quot.sound]` |
| `exists_quaternion_toMatrixℂ_eq` | `[propext, Classical.choice, Quot.sound]` |
| `unitaryMulEquivSpecialUnitaryGroup` | `[propext, Classical.choice, Quot.sound]` |

All = the blessed three.

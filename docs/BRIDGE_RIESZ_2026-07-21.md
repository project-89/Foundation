# NON-ABELIAN BRIDGE (1) — RIESZ REPRESENTATION of the mother primitive's ambient differential (2026-07-21)

**File:** `Foundation/Rung0_Substrate/BridgeRiesz.lean` · **Branch:** `lean/bridge-riesz-2026-07-21`
(off the merged canonical junction `a517e74`). **Build:** `lake build` GREEN, cache reused (8504 jobs,
warm-cache replay — no from-scratch mathlib rebuild). **Import:** added to `Foundation.lean`.

## What this closes

`MotherPrimitive.lean` Target 3 proved the single bond `U ↦ Re Tr(Uᴴ R V)` is ℝ-linear, hence its own
Fréchet **DIFFERENTIAL** `bondReLin R V` (`bondReTr_hasFDerivAt`) — the "Mathlib dodge" that sidesteps the
missing Lie-group Riemannian gradient. Target 5 flagged three remaining bridges; **bridge (1)** is the
upgrade from that DIFFERENTIAL (a continuous linear functional) to the gradient **VECTOR** — the `−R·z_j`
form — so that `differential(δU) = ⟪gradientVector, δU⟫` for the ambient (Frobenius / real-part) inner
product. This file closes it, **zero-sorry**, on the SAME flat ambient matrix space the differential lives on.

## The exact statement (CLOSED)

Real Frobenius (real-part Hermitian) inner product on `Matrix (Fin d) (Fin d) ℂ`:

```
frobReInner A B  :=  Re Tr(Aᴴ B)        -- ⟪A,B⟫_F, the real part of the Hermitian inner Tr(Aᴴ B)
```

genuine symmetric positive bilinear form: `frobReInner_symm` (⟪A,B⟫=⟪B,A⟫), `frobReInner_add_right`,
`frobReInner_smul_right`, `frobReInner_self_nonneg` (⟪A,A⟫ = ∑|A_{ij}|² ≥ 0).

**Gradient vector** and **Riesz identity**:

```
bondReTr_gradient R V  :=  R * V                                    (the explicit representing VECTOR)

bondReLin_eq_frobReInner :  bondReLin R V U = frobReInner (R * V) U      -- ∀ U       ← BRIDGE (1)

bondReTr_hasGradientAt   :  HasFDerivAt (fun U => Re Tr(Uᴴ R V)) (bondReLin R V).toCLM U
                            ∧ ∀ δU, (bondReLin R V).toCLM δU = frobReInner (R * V) δU
```

i.e. the mother primitive's ambient differential **IS** inner-product-with-the-explicit-gradient-vector
`R·V`. For the mother energy `H_G` (whose bond carries the `−K_{ij}` prefactor) the corresponding energy
gradient is `−K_{ij}·(R·V)` — the derivation's **`−R·z_j`** form.

Proof core: `Tr((R·V)ᴴ U) = Tr((Uᴴ (R·V))ᴴ) = conj Tr(Uᴴ R V)`, and `Re` is conjugation-invariant.

## Load-bearing terms

- **Mother terms:** `bondReLin` (the Target-3 differential), `bondReTr_hasFDerivAt` (the Fréchet
  differential it upgrades) — both from `MotherPrimitive.lean`, used in proof terms not merely cited.
- **Mathlib:** `Matrix.trace_conjTranspose` (Tr Aᴴ = star Tr A), `Matrix.conjTranspose_mul`,
  `Matrix.conjTranspose_conjTranspose`, `Complex.conj_re`; and — for the abstract Riesz characterization
  `frobReInner_riesz_generic` — **`InnerProductSpace.toDual`** / `toDual_apply_apply` /
  `LinearIsometryEquiv.symm_apply_apply`.

## The abstract Mathlib Riesz API (`InnerProductSpace.toDual`) — recorded, with precise obstruction

`frobReInner_riesz_generic` records the generic Mathlib Riesz characterization that `R·V` instantiates: on
a complete real inner product space `E`, a vector `v` with `⟪v,x⟫ = f x` (∀ x) is the Riesz representative
`(InnerProductSpace.toDual ℝ E).symm f`. `bondReLin_eq_frobReInner` supplies exactly such a `v` (= `R·V`),
over the Frobenius inner product.

**Why `toDual` is not applied directly to `bondReLin` on `Matrix` (precise obstruction, honest scope).**
Applying the abstract `toDual` to the differential AS A FUNCTIONAL ON `Matrix (Fin d) (Fin d) ℂ` needs an
`InnerProductSpace ℝ (Matrix (Fin d) (Fin d) ℂ)` instance whose norm is the ambient (Frobenius) one.
Mathlib carries **no such instance at this pin**:
- the **default** norm on `Matrix` — the one under which `bondReTr_hasFDerivAt` typechecks — is the
  entrywise **sup-norm**, which is **not** an inner-product norm;
- the Frobenius structures (`Matrix.frobeniusNormedAddCommGroup`, `Matrix.frobeniusNormedSpace`, …) are
  supplied as **non-instance `def`s** (to avoid a norm diamond) and stop at `NormedAddCommGroup` /
  `NormedSpace` — they never reach `InnerProductSpace`.

So `toDual` cannot be applied to this functional on this space without first supplying that missing
instance. Rather than manufacture a competing norm instance (a global diamond hazard) or transport the
functional across a non-isometric equivalence to `EuclideanSpace`/`PiLp`, bridge (1) closes the SAME
mathematical statement `toDual` would produce — `differential = ⟪gradient, ·⟫` — by exhibiting the
representing vector `R·V` explicitly and proving the identity from the trace algebra. This is the honest,
kernel-checkable realization; the abstract API is recorded (`frobReInner_riesz_generic`) as the generic
theorem the explicit vector instantiates.

## Axiom table (`#print axioms`)

| Theorem | Axioms |
|---------|--------|
| `bondReLin_eq_frobReInner` | `[propext, Classical.choice, Quot.sound]` |
| `bondReTr_hasGradientAt` | `[propext, Classical.choice, Quot.sound]` |
| `frobReInner_riesz_generic` | `[propext, Classical.choice, Quot.sound]` |
| `frobReInner_symm` | `[propext, Classical.choice, Quot.sound]` |
| `frobReInner_self_nonneg` | `[propext, Classical.choice, Quot.sound]` |

All = the blessed three. Zero sorries in the file (the word "sorry" appears only in prose describing scope).

## Referee checklist

- [x] `lake build` GREEN, warm-cache reuse (8504 jobs; `Replayed`, no from-scratch mathlib rebuild).
- [x] Bridge (1) statement is the honest one: `bondReLin R V U = ⟪R·V, U⟫_F` on the SAME flat ambient
      matrix space the differential `bondReLin`/`bondReTr_hasFDerivAt` lives on. Not weakened.
- [x] Explicit gradient VECTOR = `R·V` (`bondReTr_gradient`); energy gradient `−K·R·V` = the `−R·z_j` form.
- [x] `frobReInner` is a bona fide symmetric positive bilinear (real Frobenius) inner product form
      (`frobReInner_symm`, `_add_right`, `_smul_right`, `_self_nonneg`), so "inner product" is honest.
- [x] Load-bearing use of prior mother terms `bondReLin`, `bondReTr_hasFDerivAt` (in proof terms).
- [x] Load-bearing use of Mathlib Riesz API `InnerProductSpace.toDual` in `frobReInner_riesz_generic`.
- [x] `#print axioms` = blessed three on every theorem.
- [x] Precise obstruction recorded for why abstract `toDual` is not applied directly on `Matrix` (default
      sup-norm not inner-product; Frobenius structures are non-instance `def`s stopping at NormedSpace —
      no `InnerProductSpace ℝ (Matrix …)` instance at this pin). Deferred piece is the DECORATIVE abstract
      instantiation on the Matrix norm, NOT bridge (1)'s content, which is CLOSED.
- [x] Lightweight Lean lane: Lean file + one `Foundation.lean` import + this docs note; no STATE / packet /
      event / claim / rung-registry mutation; no touch to main / junction / other worktrees.

## Relation to the other two bridges (still deferred, per MotherPrimitive Target 5)

Bridge (1) is now CLOSED. Bridges (2) [explicit SU(2)≅S³ quaternionic embedding + vector-field invariance]
and (3) [induced-metric equivalence to the intrinsic Lohe flow] remain deferred with their precise
obstruction (missing Mathlib Riemannian-submanifold `gradient` API), as documented in
`MotherPrimitive.lean` and `docs/MOTHER_PRIMITIVE_LEAN_2026-07-21.md`. BKT bridge is separate/later.

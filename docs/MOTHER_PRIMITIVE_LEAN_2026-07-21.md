# MOTHER-PRIMITIVE LEAN NODE — the general oscillator primitive in flat coordinates (2026-07-21)

**File:** `Foundation/Rung0_Substrate/MotherPrimitive.lean` · **Branch:** `lean/mother-primitive-2026-07-21`
(off `lean/root-unified-2026-07-21` @ `96916ea`). **Build:** `lake build` GREEN, 8553 jobs, cache reused.
**Derivation source:** `coherence-lattice-compression/docs/analysis/MOTHER_PRIMITIVE_2026-07-21.md`.

## What this node installs

The capstone of the rooting arc: the general matrix-oscillator (Lohe) bond energy on a **flat ambient
space**, from which the abelian (Kuramoto/U(1)) sector descends as an EXACT specialization and the
non-abelian (SU(2)/Lohe) sector becomes rootable via ordinary Fréchet `fderiv` + an explicit tangent
projection — sidestepping the Mathlib Lie-group-Riemannian-gradient blocker that left the non-abelian
gauge nodes NOT-ROOTABLE-YET.

```
motherEnergy K R U = − ∑_{i,j} K_{ij} · Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)      on ι → Matrix (Fin d) (Fin d) ℂ
```

## The headline

**`motherEnergy_u1_eq_kuramoto`** — at `d = 1`, `Uₖ = (e^{iφₖ})`, untwisted `R = (e^{i·0}) = (1)`, the
mother energy equals `kuramotoEnergy K φ` **EXACTLY**. Kuramoto is the U(1) *restriction* of the single
flat-ambient sesquilinear bond form, not a sibling law. Load-bearing use of `kuramotoEnergy` (Kuramoto.lean)
and the frozen kernel theorem `matrixBond_scalar_eq_cos` (GaugeRooting.lean) at twist 0. **Compiled.**

## Targets

| # | Target | Status | Load-bearing term |
|---|--------|--------|-------------------|
| 1 | Mother energy on flat ambient ⊕ℂ^{d×d} | **ZERO-SORRY** | `motherEnergy` (def) |
| 2 | Kuramoto specialization (headline) | **ZERO-SORRY** | `motherEnergy_u1_eq_kuramoto` (uses `kuramotoEnergy` + `matrixBond_scalar_eq_cos`) |
| 2b| Reciprocal-connection EP-legality | **ZERO-SORRY** | `motherEnergy_bond_symm` (uses `matrixBond_reciprocal`) |
| 3 | Ambient gradient = ordinary `fderiv` (the Mathlib dodge) | **ZERO-SORRY** | `bondReTr_hasFDerivAt` via `bondReLin` (ℝ-linear bond, `ContinuousLinearMap.hasFDerivAt`) |
| 4 | Tangent projection (constrained-descent operator) | **ZERO-SORRY** | `tangentProj_tangent` (a: tangent), `tangentProj_idem` (b: idempotent) |
| 5 | Isometric-embedding lemma (projected flow = intrinsic Lohe flow) | **DEFERRED (honest, not sorry'd)** | — |

### Target 3 — how the Mathlib blocker is dodged, concretely
The single bond `U ↦ Re Tr(Uᴴ R V)` is **ℝ-linear** on the flat matrix space (`bondReLin`: conjugate-
transpose is ℝ-linear via `Matrix.conjTranspose_smul` + `star_trivial`, trace and `Re` are ℝ-linear). A
continuous ℝ-linear map is its own Fréchet derivative everywhere, so the ambient gradient is an ordinary
`fderiv` — **the intrinsic Lie-group Riemannian gradient is never invoked.**

### Target 4 — the constrained-descent operator
`tangentProj z g = g − ⟪g,z⟫·z` on a real inner-product space (the flat `ℂ² ≅ ℝ⁴`, or `ℂ^{d×d} ≅ ℝ^{2d²}`,
with the real part of the Hermitian inner product). Proven **(a)** `⟪P_z g, z⟫ = 0` (lands in the unit-norm
tangent) and **(b)** idempotent — i.e. it is the orthogonal projection onto the S³/SU(2) constraint tangent
space. Projecting the Target-3 ambient gradient with `P_z` is the SU(2) constrained (Lohe) descent, using
only flat-space inner products.

### Target 5 — the honest deferral (precise obstruction)
The remaining rigor upgrade: for the isometric embedding `S³ ↪ ℂ²` (round metric) / `SU(2) ↪ ℂ^{2×2}`
(bi-invariant, Frobenius), the induced-metric Riemannian gradient of `H_G|_{S³}` **equals** the tangential
ambient gradient `tangentProj z (∇_amb H_G)`. Standard differential geometry (Targets 3+4 are exactly its
two ingredients), but a zero-sorry Lean proof of the EQUALITY to the *intrinsic* gradient requires the
Riemannian-submanifold gradient API — `HasGradientAt`/`gradient` of a function restricted to an embedded
Riemannian submanifold — which Mathlib does **not** carry at this pin (the very gap the flat-ambient route
exists to avoid). The LHS of the target equality is not expressible in kernel-checkable form yet, so the
node is **deferred, not sorry'd**. Targets 1–4 stand independently: they root the abelian sector exactly
and provide the flat-ambient descent operator; the embedding lemma upgrades "constrained-gradient descent
on SU(2)" to "IS the intrinsic Lohe flow".

## Axiom table (`#print axioms`, all five theorems)

| Theorem | Axioms |
|---------|--------|
| `motherEnergy_u1_eq_kuramoto` | `[propext, Classical.choice, Quot.sound]` |
| `motherEnergy_bond_symm` | `[propext, Classical.choice, Quot.sound]` |
| `bondReTr_hasFDerivAt` | `[propext, Classical.choice, Quot.sound]` |
| `tangentProj_tangent` | `[propext, Classical.choice, Quot.sound]` |
| `tangentProj_idem` | `[propext, Classical.choice, Quot.sound]` |

All = the blessed three. Zero sorries in the file (the word "sorry" appears only in prose describing the
deferral discipline).

## Referee checklist

- [x] `lake build` GREEN (8553 jobs; warm-cache reuse, no from-scratch mathlib rebuild).
- [x] No statement weakened to compile; `motherEnergy_u1_eq_kuramoto` is an EXACT equality to the frozen
      `kuramotoEnergy`, not an approximation.
- [x] Load-bearing use of prior kernel theorems: `kuramotoEnergy`, `matrixBond_scalar_eq_cos`,
      `matrixBond_reciprocal` (all appear in proof terms, not merely cited).
- [x] `#print axioms` = blessed three on every theorem.
- [x] Target 5 DEFERRED with a precise obstruction (missing Mathlib Riemannian-submanifold gradient API),
      not sorry'd or faked.
- [x] Lightweight Lean lane: Lean file + one `Foundation.lean` import + this docs note; no STATE / packet /
      event / claim / rung-registry mutation.

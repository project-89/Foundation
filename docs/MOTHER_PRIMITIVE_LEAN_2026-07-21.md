# MOTHER-PRIMITIVE LEAN NODE — the general oscillator primitive in flat coordinates (2026-07-21)

**File:** `Foundation/Rung0_Substrate/MotherPrimitive.lean` · **Branch:** `lean/mother-primitive-amended-2026-07-21`
(off `lean/mother-primitive-2026-07-21` @ `75b4d85`; scope-amendment descendant). **Build:** `lake build` GREEN, cache reused.
**Derivation source:** `coherence-lattice-compression/docs/analysis/MOTHER_PRIMITIVE_2026-07-21.md`.

## What this node installs

The capstone of the rooting arc: the general matrix-oscillator (Lohe) bond energy on a **flat ambient
space**, from which the abelian (Kuramoto/U(1)) sector descends as an EXACT specialization and the
non-abelian (SU(2)/Lohe) sector's flat-ambient PATH is provided via ordinary Fréchet `fderiv` (the
DIFFERENTIAL) + an explicit GENERIC unit-sphere tangent projection — sidestepping the Mathlib Lie-group-
Riemannian-gradient blocker that left the non-abelian gauge nodes NOT-ROOTABLE-YET. The full
identification with the intrinsic SU(2)/Lohe flow is deferred to three explicit bridges (see Target 5):
Riesz representation, explicit SU(2) ≅ S³ embedding + vector-field invariance, and induced-metric
equivalence. NOTE: a generic unit-norm (Frobenius-1) 2×2 matrix is NOT unitary — general unit-norm
matrices are NOT SU(2); the SU(2) identification is exactly what bridge (2) supplies.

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
| 2b| Reciprocal bond symmetry / EP ingredient | **ZERO-SORRY** | `motherEnergy_bond_symm` (uses `matrixBond_reciprocal`) |
| 3 | Ambient DIFFERENTIAL = ordinary `fderiv` (the Mathlib dodge) | **ZERO-SORRY** | `bondReTr_hasFDerivAt` via `bondReLin` (ℝ-linear bond, `ContinuousLinearMap.hasFDerivAt`) |
| 4 | Generic unit-sphere tangent projection | **ZERO-SORRY** | `tangentProj_tangent` (a: tangent), `tangentProj_idem` (b: idempotent) |
| 5 | Three remaining bridges (Riesz vector · SU(2)≅S³ embedding+invariance · induced-metric = intrinsic Lohe flow) | **DEFERRED (honest, not sorry'd)** | — |

### Target 3 — how the Mathlib blocker is dodged, concretely
The single bond `U ↦ Re Tr(Uᴴ R V)` is **ℝ-linear** on the flat matrix space (`bondReLin`: conjugate-
transpose is ℝ-linear via `Matrix.conjTranspose_smul` + `star_trivial`, trace and `Re` are ℝ-linear). A
continuous ℝ-linear map is its own Fréchet derivative everywhere, so the ambient **DIFFERENTIAL** is an
ordinary `fderiv` — **the intrinsic Lie-group Riemannian gradient is never invoked.** NOTE: this is the
Fréchet DIFFERENTIAL (the derivative as a linear map), **not** the gradient VECTOR; passing to the
gradient vector (the `−R·z_j` Riesz form) is deferred **bridge (1)**.

### Target 4 — the generic unit-sphere tangent projection
`tangentProj z g = g − ⟪g,z⟫·z` on a real inner-product space (the flat `ℂ² ≅ ℝ⁴`, or `ℂ^{d×d} ≅ ℝ^{2d²}`,
with the real part of the Hermitian inner product). Proven **(a)** `⟪P_z g, z⟫ = 0` (lands in the unit-norm
tangent) and **(b)** idempotent — i.e. it is the orthogonal projection onto the **generic unit-sphere**
constraint tangent space. Projecting the Target-3 ambient differential with `P_z` is the generic
unit-sphere tangential descent, using only flat-space inner products. Its identification with the
intrinsic SU(2)/Lohe descent is **not** established here (deferred bridges 2 & 3); a generic unit-norm
(Frobenius-1) 2×2 matrix is not unitary, so the unit sphere is **NOT** SU(2) without bridge (2).

### Target 5 — the honest deferral (three explicit bridges, precise obstruction)
The remaining rigor upgrade — from the flat-ambient targets to the intrinsic Lohe/SU(2) flow — is **three
explicit bridges**, each an open node, none sorry'd:

1. **Riesz representation** — from the ambient DIFFERENTIAL (`bondReTr_hasFDerivAt`) to the ambient
   gradient **VECTOR**: identify the differential's Riesz vector (the `−R·z_j` form). Needs the Riesz map
   / `InnerProductSpace.toDual` identification made explicit for this functional.
2. **Explicit SU(2) ≅ S³ / quaternionic embedding + vector-field invariance** — the explicit
   identification of SU(2) with S³ (quaternionic), and invariance of the relevant vector field under it.
   WITHOUT this, general 2×2 unit-norm (Frobenius-1) matrices are **NOT** SU(2): a Frobenius-unit 2×2
   matrix need not be unitary. Target 4's projection is onto the GENERIC unit sphere.
3. **Induced-metric equivalence to intrinsic Lohe flow** — that the projected flow under the induced
   (submanifold) metric equals the intrinsic Lohe flow. For the isometric embedding `S³ ↪ ℂ²` (round
   metric) / `SU(2) ↪ ℂ^{2×2}` (bi-invariant, Frobenius), the induced-metric Riemannian gradient of
   `H_G|_{S³}` **equals** the tangential ambient gradient `tangentProj z (∇_amb H_G)`, and the resulting
   flow equals the intrinsic Lohe flow.

All three are standard differential geometry / functional analysis, but a zero-sorry Lean proof requires
the Riesz + Riemannian-submanifold gradient API — `HasGradientAt`/`gradient` of a function restricted to
an embedded Riemannian submanifold — which Mathlib does **not** carry at this pin (the very gap the flat-
ambient route exists to avoid). The intrinsic side of bridge (3) is not expressible in kernel-checkable
form yet, so the node is **deferred, not sorry'd**. Targets 1–4 stand independently: they root the abelian
sector exactly and provide the flat-ambient generic unit-sphere descent operator; the three bridges
upgrade "generic constrained descent" to "IS the intrinsic Lohe flow on SU(2)".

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
- [x] Target 5 DEFERRED as three explicit bridges (Riesz vector · SU(2)≅S³ embedding+invariance ·
      induced-metric = intrinsic Lohe flow) with a precise obstruction (missing Mathlib Riesz +
      Riemannian-submanifold gradient API), not sorry'd or faked.
- [x] SCOPE (GT hard rule): generic unit-norm (Frobenius-1) 2×2 matrices are NOT identified with SU(2)
      anywhere; Target 3 is the DIFFERENTIAL (not gradient vector); Target 2b is a reciprocal bond
      symmetry / EP ingredient (not a proof of EP-legality). No theorem statement altered.
- [x] Lightweight Lean lane: Lean file + one `Foundation.lean` import + this docs note; no STATE / packet /
      event / claim / rung-registry mutation.

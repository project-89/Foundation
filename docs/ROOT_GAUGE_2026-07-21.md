# GAUGE ROOTING — 2026-07-21

Re-rooting the gauge / winding / holonomy Rung-0 nodes to the substrate's ACTUAL bond-phase
oscillator primitives, instead of the abstract algebra they were first stated over.

**Rooting standard (non-negotiable):** rooted = the proof term load-bearingly USES an oscillator
primitive. Gold standard: `BondTwistAlgebra` → `kuramotoEnergy_antisym_eq_zero`. The substrate
bond-phase objects (all in `BondQuadrature.lean`, the same family `BondTwistAlgebra`/`Cancellation`
are rooted through) are:

- `bondArg φ θi θj := θi − θj − φ` — the twisted bond phase
- `bondH K φ θi θj := −K cos(bondArg)` — the single-bond coherence energy
- `bondPhasor φ θi θj := exp(i·bondArg)` — the unit bond phasor

New file: `Foundation/Rung0_Substrate/GaugeRooting.lean` (imported into `Foundation.lean`).
Build GREEN, zero sorries, axiom basis = blessed-three on every new theorem.

---

## Target 1 — CharacterLattice (`no_variable_angle_product`): **ROOTED**

The original node states the impossibility over bare `Circle.exp ψ` for abstract real ψ. Rooted onto
the substrate by two load-bearing theorems:

1. `bondH_twist_periodic (K φ θi θj)` : `bondH K (φ + 2π) θi θj = bondH K φ θi θj`
   — **load-bearing use of `bondH`** (`Real.cos_sub_two_pi`). The ACTUAL coherence energy the settle
   feels is 2π-periodic in the twist: a full-turn shift (the same U(1) holonomy) is invisible to the
   energy. So every operation the substrate realizes through the energy factors through the U(1)
   phasor — the settle never sees the ℝ-lift. **This is the oscillator-level REASON the character
   lattice is an abelian-GROUP calculator, not a RING calculator** — the physical premise the abstract
   node asserted but did not derive.

2. `no_substrate_bond_phasor_product`
   : `¬ ∃ f : Circle→Circle→Circle, ∀ …, f (exp (bondArg …)) (exp (bondArg …)) = exp (bondArg … · bondArg …)`
   — **load-bearing use of `bondArg`** (via `bondArg_realizes : bondArg (-ψ) 0 0 = ψ`, surjectivity
   onto ℝ) composed with the CharacterLattice node `no_variable_angle_product`. Because the substrate
   bond phase sweeps out ALL of U(1), the sharp no-variable-product negative bites the substrate's OWN
   holonomy, not merely abstract angles.

Bridge: `bondPhasor_eq_circle_exp` : `bondPhasor φ θi θj = ↑(Circle.exp (bondArg φ θi θj))` identifies
the BondQuadrature phasor with the `Circle` object CharacterLattice speaks about.

**Verdict: ROOTED.** Load-bearing proof terms: `bondH` (periodicity premise) and `bondArg`
(surjectivity, in `no_substrate_bond_phasor_product`). The substrate composes bond holonomies by SUM
(`angle_sum_welldefined`, `flatHolonomy_append`) but provably cannot MULTIPLY two variable bond phases —
now a statement about the substrate's own energy and phasor.
No missing primitive.

---

## Target 2 — MatrixBond (`matrixBond_reciprocal`): **ROOTED (abelian sector) / NOT-ROOTABLE-YET (non-abelian)**

`matrixBond_scalar_eq_cos (θi θj Δ)`
: `Re Tr( (e^{iθi})ᴴ · (e^{iΔ}) · (e^{iθj}) ) = cos(bondArg Δ θi θj)` for 1×1 matrices
— **load-bearing use of `bondArg`**. The 1×1 (scalar-connection) matrix-Lohe bond energy
`Re Tr(Uᵢᴴ R Uⱼ)` IS the twisted Kuramoto bond cosine `cos(θi − θj − Δ)` = `−bondH 1 Δ θi θj`. So
`matrixBond_reciprocal`, restricted to the abelian sector, is exactly the frozen scalar bond
reciprocity (`cos` even) — the same object `BondTwistAlgebra`/`Cancellation` root through.

**Verdict: abelian sector ROOTED.** The full `matrixBond_reciprocal` over general `d×d` complex matrices
remains a general trace identity (`conjTranspose_mul` + `trace_conjTranspose`), NOT derived from an
oscillator law.

**Missing oscillator primitive (for the non-abelian sector):** the fixed-SU(2)-connection bond ENERGY
as an in-kernel functional with a gradient/descent law — the non-abelian analog of `kuramotoEnergy`
+ `kuramoto_hasGradientAt`, i.e.
`H(U) = −∑_{i,j} Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)` on `∏ SU(2)` with a matrix-manifold `HasGradientAt`.
`MatrixBond.lean` supplies only the summand parity, no energy sum, no gradient. (Mathlib has no
matrix-manifold Riemannian gradient — the same blocker as candidate #5b / the sphere form.)

---

## Target 3 — PlaquetteCurvature (`bracket_smul_smul`, `plaquette_so3`): **NOT-ROOTABLE-YET**

The plaquette nodes are the leading-order group commutator = Lie bracket, its bilinearity
(`smul_lie`+`lie_smul`), and the so(3)≅su(2) non-degeneracy witness `J_x ⨯₃ J_y = J_z ≠ 0`. Every one
is a general `LieRing` / cross-product fact. **No in-kernel oscillator primitive is non-abelian** — the
whole substrate energy family (`kuramotoEnergy`, `bondH`, `twistedBondEnergy`) reads phases only through
the SCALAR cosine `cos(φᵢ − φⱼ − …)`, whose bracket / curvature is identically zero (that is precisely
the flat/abelian sector `flatHolonomy_append` contrasts against). The so(3) bracket therefore APPLIES to
the substrate's gauge plaquette but is not DERIVED from any oscillator law in the kernel.

**Verdict: NOT-ROOTABLE-YET.** Honest and expected (this was flagged as the hardest, likely-unrootable
target — weakening or faking an import to claim rooting would be the wrong deliverable).

**Missing oscillator primitive:** the fixed-SU(2)/SO(3)-connection plaquette (Wilson) energy
`H = −∑_p Re Tr(U_p)`, `U_p = Uₐ Uᵦ Uᵧᴴ U_δᴴ` the ordered product of connection bonds around a loop,
whose leading BCH/curvature term is the commutator `⁅·,·⁆`. Only with that energy in the kernel (and its
gradient) would `bracket_smul_smul` / `plaquette_so3` become the curvature of an in-kernel oscillator
rather than an ambient Lie identity. This is the SAME missing primitive as the MatrixBond non-abelian
sector — they are one gap: **the non-abelian bond energy is not yet in the kernel.**

---

## The map of what the kernel still needs (key deliverable)

A single missing primitive gates both non-abelian targets:

> **The fixed-SU(2)-connection bond/plaquette energy** `H(U) = −∑ Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)` (bond) and
> `−∑_p Re Tr(U_p)` (plaquette) on `∏ SU(2)`, as an in-kernel energy functional WITH a matrix-manifold
> `HasGradientAt` / descent law — the non-abelian analog of `kuramotoEnergy` (+ `kuramoto_hasGradientAt`,
> `kuramoto_bddBelow`). Blocker: Mathlib has no Lie-group Riemannian gradient.

With it: MatrixBond reciprocity roots in the full non-abelian sector, and PlaquetteCurvature's bracket
becomes the derived leading curvature of that energy. Until then, both are general algebra that APPLIES
to the substrate's gauge bonds but is not rooted in an oscillator primitive.

## Files / theorems
- `Foundation/Rung0_Substrate/GaugeRooting.lean` (new): `bondH_twist_periodic`,
  `bondPhasor_eq_circle_exp`, `bondArg_realizes`, `no_substrate_bond_phasor_product`,
  `matrixBond_scalar_eq_cos` + three node records.
- `Foundation.lean`: import added.
- Axiom basis `[propext, Classical.choice, Quot.sound]` on all five theorems.

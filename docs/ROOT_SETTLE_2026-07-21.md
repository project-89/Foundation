# ROOT SETTLE 2026-07-21 — rooting the settle-dynamics Lean nodes on the Kuramoto substrate

**Branch:** `lean/root-settle-2026-07-21` (off the integrated junction HEAD `f7ce34c`,
`codex/fable-foundation-junction-v2`).
**Lane:** LIGHTWEIGHT LEAN LANE — Lean files + `Foundation.lean` (already imported both targets) +
this docs note only. No STATE.md / packet / event / claim / rung mutation. `main`, the junction
branch, and other agents' branches untouched.

## The ROOTING STANDARD

A node is ROOTED only if its proof term load-bearingly USES a Kuramoto oscillator primitive
(`kuramotoEnergy` / `kuramotoGrad`), not merely imports one or gestures at a "thematic" link. The gold
standard is `BondTwistAlgebra.twistedWeight_inert`, which closes with
`exact kuramotoEnergy_antisym_eq_zero …`. Two settle-dynamics nodes were free-standing per the audit:
`GduPrecondition` (a generic Clairaut over an abstract inner-product space `E`) and `BondQuadrature`
(wrote `bondH = −K cos(θᵢ−θⱼ−φ)` locally but did not connect it to `kuramotoEnergy`).

## Target 1 — `GduPrecondition` → ROOTED

**Verdict: ROOTED (added corollary; abstract theorem KEPT).**

The abstract `transitionForm_symm_of_energy` is genuinely more general (any scalar `Φ` on any real
inner-product space), so per the standard it is retained. The deliverable is the rooted corollary that
instantiates `E := EuclideanSpace ℝ (Fin n)`, `Φ := kuramotoEnergy K`:

- `kuramotoEnergy_contDiff` (`GduPrecondition.lean:78`) — `ContDiff ℝ 2 (kuramotoEnergy K)`. Proof
  unfolds `kuramotoEnergy` and builds smoothness from the coordinate projections + `Real.cos`. The
  substrate primitive `kuramotoEnergy` is in the statement AND unfolded in the proof term.
- `transitionForm_symm_of_kuramotoEnergy` (`GduPrecondition.lean:96`) — the transition form `I − ηH`
  with `H = fderiv ℝ (fderiv ℝ (kuramotoEnergy K)) x` (the Hessian of the Kuramoto/XY coherence energy
  SPECIFICALLY) is symmetric. Symmetry is Clairaut (`second_derivative_symmetric`, via the abstract
  `transitionForm_symm_of_energy`) applied to the ACTUAL substrate energy; the `C²` witnesses `h1`,
  `h2` are built from `kuramotoEnergy_contDiff K`.

**Load-bearing Kuramoto term in the proof:** `kuramotoEnergy_contDiff K` at
`GduPrecondition.lean:100`, whose own proof `unfold kuramotoEnergy` reaches the substrate energy
(`Kuramoto.lean:36`). The Hessian symmetrized is literally the second `fderiv` of `kuramotoEnergy K`.

## Target 2 — `BondQuadrature` → ROOTED

**Verdict: ROOTED.**

`bondH` is proven to BE the single-bond summand of the substrate energy, analogously to
`BondTwistAlgebra.twistedBondEnergy_untwisted_eq_kuramoto`:

- `twistedBondEnergy_eq_bondH_sum` (`BondQuadrature.lean:64`) —
  `twistedBondEnergy J Δ φ = ∑ᵢ ∑ⱼ bondH (J i j) (Δ i j) (φ i) (φ j)`. `bondH` is exactly one term of
  the frozen twisted substrate energy (whose `Δ ≡ 0` reduction to `kuramotoEnergy` is proven in
  `BondTwistAlgebra`).
- `kuramotoEnergy_eq_bondH_sum` (`BondQuadrature.lean:78`, the `bondH_eq_kuramoto_summand` deliverable) —
  `kuramotoEnergy K φ = ∑ᵢ ∑ⱼ bondH (K i j) 0 (φ i) (φ j)`. At zero twist `bondH` is exactly the
  `(i,j)` term of `kuramotoEnergy K φ = −∑ K_{ij} cos(φ_i−φ_j)`. The substrate primitive is named on
  the LHS and unfolded (`unfold kuramotoEnergy`) in the proof term.

With these, `twist_eq_neg_force` (`∂H/∂φ = −∂H/∂θᵢ`) and the quadrature correspondence are statements
about the ACTUAL substrate energy's bond term, not a lookalike.

**Load-bearing Kuramoto term in the proof:** `kuramotoEnergy` unfolded in `kuramotoEnergy_eq_bondH_sum`
(`BondQuadrature.lean:81`); `twistedBondEnergy` (rooted to `kuramotoEnergy` in `BondTwistAlgebra`)
unfolded in `twistedBondEnergy_eq_bondH_sum` (`BondQuadrature.lean:67`).

**N-QUAD boundary preserved (unchanged):** `twist_eq_neg_force` remains the proven `twist = −force`
identity; the trace-sensitivity claim is NOT asserted as literal equality with the twist derivative.
The rooting only supplies the identification of `bondH` with the substrate bond; it does not widen any
scope. The amplitude asymmetry (`quadrature_amplitude_asymmetry`) is untouched.

## Build status & axioms

`lake build` → **Build completed successfully (8552 jobs)**, zero errors, zero sorries. Only
pre-existing mathlib-deprecation / unused-simp linter warnings in files this branch did not touch
(`Kuramoto.lean` `continuous_finset_sum`, a `Rung2` Dirac file).

`#print axioms` on every new theorem = `[propext, Classical.choice, Quot.sound]` (the blessed three,
no `sorryAx`):

| theorem | file:line | axioms |
|---|---|---|
| `kuramotoEnergy_contDiff` | GduPrecondition.lean:78 | propext, Classical.choice, Quot.sound |
| `transitionForm_symm_of_kuramotoEnergy` | GduPrecondition.lean:96 | propext, Classical.choice, Quot.sound |
| `twistedBondEnergy_eq_bondH_sum` | BondQuadrature.lean:64 | propext, Classical.choice, Quot.sound |
| `kuramotoEnergy_eq_bondH_sum` | BondQuadrature.lean:78 | propext, Classical.choice, Quot.sound |

## Referee checklist

- **GDU:** confirm the corollary's Hessian is `fderiv ℝ (fderiv ℝ (kuramotoEnergy K)) x` — i.e. the
  second derivative of the substrate energy, not an abstract `Φ''`. Confirm the abstract
  `transitionForm_symm_of_energy` was KEPT (not weakened) and the corollary is the added deliverable.
  Confirm the symmetry is Clairaut on the real energy (via `kuramotoEnergy_contDiff`), not an assumed
  matrix symmetry (`transitionMatrix_isSymm` remains the recorded triviality trap).
- **BondQuadrature:** confirm `kuramotoEnergy_eq_bondH_sum` genuinely unfolds `kuramotoEnergy` and that
  `bondH (K i j) 0 (φ i) (φ j)` is the honest `(i,j)` summand (zero twist). Confirm the N-QUAD scope
  boundary is unchanged: `twist_eq_neg_force` stands as the proven `twist = −force` identity, and no
  literal equality of trace sensitivity with the twist derivative is asserted.
- **Both:** `#print axioms` = blessed three; no statement of an existing node was weakened to compile.

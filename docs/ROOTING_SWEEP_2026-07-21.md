# ROOTING SWEEP 2026-07-21 — consolidated scoreboard (unified branch)

**Unified branch:** `lean/root-unified-2026-07-21` (off the integrated junction HEAD
`f7ce34c`, `codex/fable-foundation-junction-v2`).
**Lane:** LIGHTWEIGHT LEAN LANE — Lean files + `Foundation.lean` imports + docs notes only. No
STATE.md / packet / event / claim / rung mutation. `main` and the junction branch untouched.

This note consolidates the four parallel rooting branches into ONE coherent scoreboard. The four
originating notes are retained verbatim alongside this file:
`ROOT_SETTLE_2026-07-21.md`, `ROOT_COUPLING_2026-07-21.md`, `ROOT_GAUGE_2026-07-21.md`,
`RETENTION_PLASTICITY_LEAN_2026-07-21.md`.

## Reconciliation record (how the merge went)

The four branches turned out to be a **linear stack off `f7ce34c`**, not independent siblings:

```
f7ce34c (junction)
   └── 4496ee5  root-gauge     (GaugeRooting.lean + docs)
        └── 34c141c root-settle (GduPrecondition + BondQuadrature rooted + docs)
             └── b6f6c29 root-coupling (NullBroadcast force-level + RetentionPlasticity CouplingRoot + docs)
```

`lean/root-coupling-2026-07-21` (`b6f6c29`) is therefore the superset containing gauge + settle +
coupling with **no import conflicts to resolve** (the stack already carries the UNION of all four
`Foundation.lean` import lines exactly once). The unified branch was fast-forwarded to `b6f6c29`.

`lean/fable-retention-plasticity-2026-07-21` (`1efa783`) holds the ORIGINAL abstract
`RetentionPlasticity.lean` (177 lines, `SharedVariable` section only). The coupling branch's version
(286 lines) is a **strict superset**: its `SharedVariable` section is **byte-identical** to the
original (verified by `diff`), plus it adds the rooted `CouplingRoot` (kuramoto-rooted) section and
extra node records. **Nothing is lost** by taking coupling's file — the final
`RetentionPlasticity.lean` has BOTH the abstract `SharedVariable` section AND the `CouplingRoot`
section. The only unique artifact on the retention branch is its docs note
(`RETENTION_PLASTICITY_LEAN_2026-07-21.md`), which was brought over into the unified branch.

**No genuine theorem conflict was surfaced.** No two branches defined the same theorem name with a
different statement; the RetentionPlasticity overlap was an exact-superset relationship, not a
divergence.

## Per-node rooting scoreboard

| Node | File | Verdict | Load-bearing kuramoto term (or missing primitive) |
|---|---|---|---|
| GduPrecondition (settle Hessian / GDU precondition) | `GduPrecondition.lean` | **ROOTED** (rooted corollary; abstract theorem KEPT) | `kuramotoEnergy_contDiff K` → Hessian `fderiv ℝ (fderiv ℝ (kuramotoEnergy K)) x`, Clairaut symmetry on the ACTUAL substrate energy (`transitionForm_symm_of_kuramotoEnergy`, line 96) |
| BondQuadrature (single-bond quadrature identity) | `BondQuadrature.lean` | **ROOTED** | `kuramotoEnergy` unfolded in `kuramotoEnergy_eq_bondH_sum` (line 78): `bondH (K i j) 0 (φ i) (φ j)` IS the `(i,j)` summand of `kuramotoEnergy K φ` |
| RetentionPlasticity (retention vs plasticity, GT seam 3) | `RetentionPlasticity.lean` | **ROOTED** (rooted corollary; abstract `SharedVariable` KEPT in full) | `kuramotoEnergy` unfolded in `kuramotoEnergy_eq_neg_inner`, chained into `retention_forces_zero_plasticity_kuramoto` (the rooted impossibility, ~line 226) |
| NullBroadcast (global-scalar broadcast is inert) | `NullBroadcast.lean` | **ROOTED** (strengthened definition-level → force-level) | `kuramotoGrad_eq_symPart` → `kuramotoGrad` in `broadcast_kuramotoGrad_null` (~line 135); the global scalar exerts ZERO `kuramotoGrad` force |
| CharacterLattice (`no_variable_angle_product`) | `GaugeRooting.lean` | **ROOTED** | `bondH` (periodicity, `bondH_twist_periodic`) + `bondArg` (surjectivity, `no_substrate_bond_phasor_product`): the substrate's own U(1) holonomy can be summed but not multiplied |
| MatrixBond (`matrixBond_reciprocal`) | `GaugeRooting.lean` / `MatrixBond.lean` | **ROOTED (abelian sector) / NOT-ROOTABLE-YET (non-abelian)** | abelian: `bondArg` in `matrixBond_scalar_eq_cos` (1×1 Lohe bond = twisted Kuramoto cosine). Non-abelian: **MISSING** — fixed-SU(2)-connection bond energy `H(U)=−∑Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)` on `∏SU(2)` with matrix-manifold `HasGradientAt` |
| PlaquetteCurvature (`bracket_smul_smul`, `plaquette_so3`) | (CharacterLattice/Plaquette family) | **NOT-ROOTABLE-YET** | **MISSING** — fixed-SU(2)/SO(3) plaquette (Wilson) energy `H=−∑_p Re Tr(U_p)` with gradient; leading BCH term is the commutator. Same gap as MatrixBond non-abelian |

**The one gate.** Both NOT-ROOTABLE-YET verdicts share a single missing primitive:

> **The fixed-SU(2)-connection bond / plaquette energy** — `H(U) = −∑ Re Tr(Uᵢᴴ Rᵢⱼ Uⱼ)` (bond) and
> `−∑_p Re Tr(U_p)` (plaquette) on `∏ SU(2)`, as an in-kernel energy functional WITH a matrix-manifold
> `HasGradientAt` / descent law — the non-abelian analog of `kuramotoEnergy` (+ `kuramoto_hasGradientAt`,
> `kuramoto_bddBelow`). Blocker: Mathlib has no Lie-group Riemannian gradient.

## Honest summary

**The abelian substrate is fully rooted.** Every settle-dynamics, coupling/learning-law, and abelian
gauge node now has a proof term that load-bearingly USES an oscillator primitive
(`kuramotoEnergy` / `kuramotoGrad` / `bondH` / `bondArg`), meeting the gold standard set by
`BondTwistAlgebra.twistedWeight_inert`. The **non-abelian sector** (MatrixBond over general `d×d`,
PlaquetteCurvature's so(3) bracket) remains general algebra that APPLIES to the substrate's gauge
bonds but is not yet DERIVED from an in-kernel oscillator law — gated by the ONE named missing
primitive above (the non-abelian bond/plaquette energy with a matrix-manifold gradient). Weakening or
faking an import to claim rooting there would be the wrong deliverable; it is honestly deferred.

## Axiom table (every rooted theorem across all nodes)

`#print axioms` on every new/changed theorem = `[propext, Classical.choice, Quot.sound]` (the blessed
three; no `sorryAx`).

| Node | Theorem | Axioms |
|---|---|---|
| GduPrecondition | `kuramotoEnergy_contDiff` | propext, Classical.choice, Quot.sound |
| GduPrecondition | `transitionForm_symm_of_kuramotoEnergy` | propext, Classical.choice, Quot.sound |
| BondQuadrature | `twistedBondEnergy_eq_bondH_sum` | propext, Classical.choice, Quot.sound |
| BondQuadrature | `kuramotoEnergy_eq_bondH_sum` | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `kuramotoEnergy_eq_neg_inner` | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `inner_write_eq_neg_kuramotoEnergy` | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `retention_forces_zero_plasticity_kuramoto` | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `retention_plasticity_incompatible_kuramoto` | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `writeDisplacement_eq` (abstract) | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `displacement_plasticity_relation` (abstract) | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `retention_forces_zero_plasticity` (abstract) | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `retention_plasticity_incompatible` (abstract) | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `plastic_write_displaces` (abstract) | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `lossless_plastic_write_impossible` (abstract) | propext, Classical.choice, Quot.sound |
| RetentionPlasticity | `segregated_escape` (abstract escape) | propext, Classical.choice, Quot.sound |
| NullBroadcast | `broadcast_kuramotoGrad_null` | propext, Classical.choice, Quot.sound |
| NullBroadcast | `broadcast_globalScalar_kuramotoGrad_null` | propext, Classical.choice, Quot.sound |
| NullBroadcast | `traceLaw_globalScalar_kuramotoGrad_null` | propext, Classical.choice, Quot.sound |
| GaugeRooting | `bondH_twist_periodic` | propext, Classical.choice, Quot.sound |
| GaugeRooting | `bondPhasor_eq_circle_exp` | propext, Classical.choice, Quot.sound |
| GaugeRooting | `bondArg_realizes` | propext, Classical.choice, Quot.sound |
| GaugeRooting | `no_substrate_bond_phasor_product` | propext, Classical.choice, Quot.sound |
| GaugeRooting | `matrixBond_scalar_eq_cos` | propext, Classical.choice, Quot.sound |

## Referee checklist (per rooted node)

**GduPrecondition** — confirm the corollary's Hessian is `fderiv ℝ (fderiv ℝ (kuramotoEnergy K)) x`
(second derivative of the substrate energy, not an abstract `Φ''`); confirm the abstract
`transitionForm_symm_of_energy` was KEPT (not weakened); symmetry is Clairaut on the real energy via
`kuramotoEnergy_contDiff`, not an assumed matrix symmetry.

**BondQuadrature** — confirm `kuramotoEnergy_eq_bondH_sum` genuinely unfolds `kuramotoEnergy` and that
`bondH (K i j) 0 (φ i) (φ j)` is the honest `(i,j)` summand (zero twist); the N-QUAD scope boundary is
unchanged (`twist_eq_neg_force` stands as the proven `twist = −force` identity; no literal equality of
trace sensitivity with the twist derivative is asserted).

**RetentionPlasticity** — confirm `kuramotoEnergy_eq_neg_inner`'s proof unfolds `kuramotoEnergy`
(`rw [kuramotoEnergy]`), not a re-statement; `retention_forces_zero_plasticity_kuramoto` is stated
purely in `kuramotoEnergy` and routes through the bridge to the abstract theorem (remove the bridge →
does not typecheck); the abstract `SharedVariable` section is UNCHANGED and still present (byte-identical
to the original retention branch); overlap hypothesis is `⟪cosCode ψ, cosCode φ⟫ ≠ 0` (holographic
overlap, not a smallness fudge); the load-bearing claim is the IMPOSSIBILITY, not the tie or the escape,
and `segregated_escape` exhibits a real non-zero new encoding at zero displacement (non-vacuity).

**NullBroadcast** — confirm `broadcast_kuramotoGrad_null` concludes about `kuramotoGrad` (the actual
force) and its proof calls `kuramotoGrad_eq_symPart` + `symUpdate_broadcast_null` (remove either → fails);
`traceLaw_globalScalar_kuramotoGrad_null` load-bearingly consumes `eligibility_antisym`
(`xyDrive_antisym`), so the DERIVED-antisymmetry hypothesis feeds the force statement; the original
`symUpdate_broadcast_null` non-vacuity leg is unchanged.

**GaugeRooting (CharacterLattice, abelian MatrixBond)** — confirm `bondH_twist_periodic` load-bearingly
uses `bondH` (`Real.cos_sub_two_pi`) and `no_substrate_bond_phasor_product` uses `bondArg` surjectivity
(`bondArg_realizes`) composed with the CharacterLattice negative; `matrixBond_scalar_eq_cos` identifies
the 1×1 Lohe bond `Re Tr(Uᵢᴴ R Uⱼ)` with `cos(bondArg Δ θi θj) = −bondH 1 Δ θi θj`; confirm the
non-abelian sector is honestly labeled NOT-ROOTABLE-YET (no faked import) with the missing SU(2) energy
primitive named.

**All nodes** — `#print axioms` = blessed three; no statement of an existing node was weakened or deleted
to compile.

## Build status

`lake build` on `lean/root-unified-2026-07-21` → **Build completed successfully (8552 jobs)**, zero
errors, zero sorries. The only warnings are pre-existing mathlib-deprecation / unused-simp linter
warnings in files this sweep did not touch (`Kuramoto.lean` `continuous_finset_sum`, a `Rung2` Dirac
file).

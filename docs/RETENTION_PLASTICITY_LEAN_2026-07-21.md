# RETENTION–PLASTICITY LEAN NODE 2026-07-21 — GT seam 3 (lightweight Lean lane)

**Branch:** `lean/fable-retention-plasticity-2026-07-21` (off `f7ce34c`, HEAD of the integrated
`lean/fable-first-wave-2026-07-21`).
**Lane:** LIGHTWEIGHT LEAN LANE — a single theorem node. No scientific packets / events / claims, no full
CI, no STATE.md / rung mutation. Lean file + `Foundation.lean` import + this note only.
**File:** `Foundation/Rung0_Substrate/RetentionPlasticity.lean` (namespace `Foundation.Rung0`, Rung 0),
imported from `Foundation.lean`.
**Source (READ-ONLY):** `coherence-lattice-compression/docs/analysis/SELECTIVE_PLASTICITY_2026-07-20.md`
(irreducible single-variable frontier; displacement is TOTAL phase, holographic catalogue),
`TWO_VARIABLE_SUBSTRATE_2026-07-21.md` §1/§8 (gated/segregated second variable clears the bar),
`FACTORIZED_SUBSTRATE_2026-07-21.md` §Q2 (segregated per-item stores, exact independence at zero
inter-factor coupling).

## What is certified — the ALGEBRAIC CORE of a DEV-TIER empirical finding

This node machine-checks the linear-algebra core of GT seam 3 (retention vs plasticity). It is **not** a
promotion of the empirical verdict. The Lean model is deliberately minimal and honest:

- **Shared variable** = a vector `w` in a real inner-product space `V`.
- **Prior code** = a direction `c`; its **retained content** = the linear readout `⟪w, c⟫`.
- **Single-variable write** = one scalar amplitude along a fixed new-code pattern: `u = a • cnew` (a
  rank-one update — the honest shadow of a pair-local single-variable rule).
- **New encoding (plasticity)** = `⟪u, cnew⟫`; **displacement of the prior code** = change in its readout.

It does NOT model the nonlinear `sin(θ_i−θ_j−δ)` carve dynamics, capacity, decay, or consolidation — the
empirical rigs own those. A Lean proof of the algebraic core is not a capability claim.

## Theorem statements (as elaborated)

Over `variable {V} [NormedAddCommGroup V] [InnerProductSpace ℝ V]`:

1. **`writeDisplacement_eq`** (holographic displacement) —
   `writeDisplacement w u c = inner ℝ u c`, where `writeDisplacement w u c := ⟪w+u,c⟫ − ⟪w,c⟫`.
   The displacement of the prior code is `⟪u,c⟫`, **independent of the stored state `w`**. This is the
   linear shadow of SELECTIVE §5's "holographic catalogue": interference does not care what is stored.

2. **`displacement_plasticity_relation`** (the exact tie — quantitative core) —
   `⟪a•cnew, c⟫ · ⟪cnew,cnew⟫ = ⟪a•cnew, cnew⟫ · ⟪cnew, c⟫`.
   Both sides `= a·⟪cnew,c⟫·⟪cnew,cnew⟫`. Displacement × (code norm²) = new-encoding × overlap: the two
   quantities are the SAME amplitude `a` read through two overlaps. This is the formal content of "the
   quantity persistence trades against is total phase displacement" — the displacement is not free of the
   encoding.

3. **`retention_forces_zero_plasticity`** (THE IMPOSSIBILITY — load-bearing) —
   `(hoverlap : ⟪cnew,c⟫ ≠ 0) → (hret : ⟪a•cnew, c⟫ = 0) → ⟪a•cnew, cnew⟫ = 0`.
   With non-orthogonal codes, perfect retention (zero displacement) FORCES zero plasticity. Exact — no
   smallness/genericity hypothesis. Derived from the tie (2), not assumed.

4. **`retention_plasticity_incompatible`** — `⟪cnew,c⟫ ≠ 0 → ¬(⟪a•cnew,c⟫ = 0 ∧ ⟪a•cnew,cnew⟫ ≠ 0)`.
   You cannot have lossless retention AND a non-zero new encoding within one shared variable.

5. **`plastic_write_displaces`** (contrapositive) —
   `⟪cnew,c⟫ ≠ 0 → ⟪a•cnew,cnew⟫ ≠ 0 → ⟪a•cnew,c⟫ ≠ 0`. Any non-trivial write moves the prior code.

6. **`lossless_plastic_write_impossible`** (state-level restatement) —
   `⟪cnew,c⟫ ≠ 0 → ¬(writeDisplacement w (a•cnew) c = 0 ∧ ⟪a•cnew,cnew⟫ ≠ 0)`. The impossibility grounded
   on an arbitrary stored state `w`.

7. **`segregated_escape`** (THE ESCAPE — existence / non-vacuity) —
   `∃ (c csecond u : EuclideanSpace ℝ (Fin 2)), ⟪csecond,c⟫ = 0 ∧ ⟪u,c⟫ = 0 ∧ ⟪u,csecond⟫ ≠ 0`.
   A SEGREGATED second variable (added coordinate the prior code does not occupy → write direction ⊥ `c`)
   achieves a NON-ZERO new encoding at ZERO displacement of the prior code. Witness: `c = single 0 1`,
   `csecond = u = single 1 1` in `EuclideanSpace ℝ (Fin 2)`. This is the two-variable / factorized escape
   as an existence statement.

## The load-bearing step and the triviality trap

- **Load-bearing:** the IMPOSSIBILITY half (3). It is derived from the exact tie (2) closed by the
  non-orthogonality hypothesis. The whole content is that WITHIN ONE SHARED VARIABLE retention and
  plasticity are the same degree of freedom, so overlapping codes make them incompatible.
- **Triviality trap (avoided):** proving something vacuous like "if the write amplitude `a = 0` then
  retention holds" — that buys retention by killing plasticity and certifies nothing. The statements are
  over honest objects (a shared vector, a prior-code direction, a rank-one update, a non-orthogonality
  hypothesis) and the impossibility is stated as `retention ⇒ zero plasticity`, not the empty converse.
- **Non-vacuity complement:** `segregated_escape` (7) exhibits a genuinely NON-ZERO new encoding
  coexisting with exact retention, so the impossibility is a property of the SHARED/overlapping regime —
  not a universal no-write law. The two halves separate the shared-medium regime from the segregated
  regime exactly as the empirics do (single-variable frontier vs gated/factorized escape).

## Axiom table

`#print axioms` on every declaration = `[propext, Classical.choice, Quot.sound]` (the blessed three, no
`sorryAx`), meeting `NodeKind.proven`'s bar.

| Declaration | Axioms |
|---|---|
| `writeDisplacement_eq` | `[propext, Classical.choice, Quot.sound]` |
| `displacement_plasticity_relation` | `[propext, Classical.choice, Quot.sound]` |
| `retention_forces_zero_plasticity` | `[propext, Classical.choice, Quot.sound]` |
| `retention_plasticity_incompatible` | `[propext, Classical.choice, Quot.sound]` |
| `plastic_write_displaces` | `[propext, Classical.choice, Quot.sound]` |
| `lossless_plastic_write_impossible` | `[propext, Classical.choice, Quot.sound]` |
| `segregated_escape` | `[propext, Classical.choice, Quot.sound]` |

Node records (`NodeMeta`, `kind := .proven`): `node_writeDisplacement_eq`,
`node_displacement_plasticity_relation`, `node_retention_forces_zero_plasticity`,
`node_plastic_write_displaces`, `node_segregated_escape`.

## Build status

- `lake build` → **Build completed successfully (8551 jobs)**, zero errors, zero sorries. The module
  builds clean; the only repo warnings are pre-existing mathlib-deprecation / unused-simp linter warnings
  in files this node did not touch.
- No Mathlib gap: `real_inner_smul_left`, `inner_add_left`, `mul_eq_zero`, and
  `EuclideanSpace.inner_single_left` are all present in the pinned mathlib (`v4.31.0-rc1`). No scope-down
  was needed — the impossibility half elaborated cleanly, so this delivers the full impossibility +
  escape pair.

## Referee checklist

1. **The load-bearing claim is the IMPOSSIBILITY (`retention_forces_zero_plasticity`)**, not the exact
   tie (context) and not the escape. Confirm it is stated `retention ⇒ zero plasticity` under a genuine
   non-orthogonality hypothesis — NOT the vacuous "`a=0 ⇒ retention`".
2. **Non-vacuity:** confirm `segregated_escape` exhibits `⟪u,csecond⟫ ≠ 0` (a real, non-zero new
   encoding) at `⟪u,c⟫ = 0`. Without it the impossibility could be an artefact of killing all writes.
3. **Honest objects:** the readout is the linear projection `⟪w,c⟫`; the single-variable write is the
   rank-one `a • cnew`. Check the "one shared variable" abstraction is faithful to a pair-local
   single-variable rule and that the SCOPE header's non-claims (no nonlinear settle / capacity / decay /
   consolidation) are respected.
4. **Overlap is generic:** the impossibility bites whenever `⟪cnew,c⟫ ≠ 0`. Cross-check against SELECTIVE
   §4/§5: content-vs-structure are near-orthogonal (top-1% overlap 0.00) but the catalogue codes overlap
   holographically — the regime where the hypothesis holds.
5. **Dev-tier scope:** this certifies the ALGEBRAIC CORE only. The empirical verdicts
   (SELECTIVE/TWO_VARIABLE/FACTORIZED) remain dev-tier pending their own referee; nothing here promotes
   them, and no STATE.md / packet / event / claim is touched.

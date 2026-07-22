# ROOT-COUPLING — rooting the coupling/learning-law Lean nodes to the Kuramoto oscillator primitives (2026-07-21)

Branch: `lean/root-coupling-2026-07-21` (off `f7ce34c`). Lightweight Lean lane: Lean files +
`Foundation.lean` import + this note. No STATE/packet/event/claim/rung mutation.

**Rooting standard (non-negotiable).** *Rooted* = the proof term load-bearingly USES an oscillator
primitive (`kuramotoEnergy` / `kuramotoGrad` / the coupling vector `K`). Gold standard:
`BondTwistAlgebra.twistedWeight_inert` → `exact kuramotoEnergy_antisym_eq_zero`. Import-without-use or
prose connection does NOT count.

Build: `lake build Foundation` GREEN (8552 jobs), zero sorries. `#print axioms` = blessed-3
`[propext, Classical.choice, Quot.sound]` on every new/changed theorem.

---

## TARGET 1 — RetentionPlasticity: ROOTED (as a corollary; general theorem KEPT)

**File:** `Foundation/Rung0_Substrate/RetentionPlasticity.lean` (new on this branch — the free-standing
version lives on `lean/fable-retention-plasticity-2026-07-21`; this branch carries the full
free-standing `SharedVariable` section verbatim PLUS a new rooted `CouplingRoot` section).

### Abstract-vs-rooted relationship (stated honestly)

The abstract `SharedVariable` section (`priorReadout w c := inner ℝ w c`, `retention_forces_zero_plasticity`,
etc.) is **KEPT IN FULL**, over any real inner-product space `V`. It is the general algebra and its
generality is a feature. The `CouplingRoot` section does **not replace** it — it **instantiates** it at
`V := EuclideanSpace ℝ (Fin n × Fin n)` (the Kuramoto coupling space, Frobenius geometry) and supplies the
physical bridge to `kuramotoEnergy`. So: the abstract theorem remains the load-bearing algebra; the *root*
is the identification of its objects (`w`, `c`, `cnew`, the readout `⟪w,c⟫`) with the oscillator
substrate. The rooted impossibility is a **corollary OF** the abstract impossibility, exactly the
"abstract theorem instantiated at `V :=` the coupling space of `kuramotoEnergy`" delivery the task
requested — and the general one is retained.

### The load-bearing kuramoto lemma in the proof term

The bridge is `kuramotoEnergy_eq_neg_inner` (RetentionPlasticity.lean:~193):

```
kuramotoEnergy K φ = - inner ℝ (couplingVec K) (cosCode φ)
```

where `couplingVec K` is the coupling `K` as a vector in `EuclideanSpace ℝ (Fin n × Fin n)` and
`cosCode φ` is the pattern `(i,j) ↦ cos(φ_i − φ_j)`. **The proof `rw [kuramotoEnergy]` unfolds the actual
oscillator-energy primitive** and identifies its double sum with the coupling-space inner product
(`PiLp.inner_apply`, `Fintype.sum_prod_type`). This is the coherence energy expressed as a Frobenius
*readout of the actual coupling* against a configuration's cosine-code.

Through it:

- `inner_write_eq_neg_kuramotoEnergy` (RetentionPlasticity.lean:~207): a rank-one coupling write
  `a • cosCode ψ` read against configuration `χ` equals `− kuramotoEnergy (a·cos ψ-pattern) χ`. Proof term
  invokes `kuramotoEnergy_eq_neg_inner`.
- **`retention_forces_zero_plasticity_kuramoto`** (RetentionPlasticity.lean:~223) — THE ROOTED
  IMPOSSIBILITY. Statement is entirely in `kuramotoEnergy`; hypotheses:
  `⟪cosCode ψ, cosCode φ⟫ ≠ 0` (the holographic-catalogue overlap: two configurations' cosine-codes are
  non-orthogonal in the real coupling geometry) and `kuramotoEnergy (a·cos ψ-pattern) φ = 0` (the write
  preserves the coherence-energy readout of the prior configuration). Conclusion:
  `kuramotoEnergy (a·cos ψ-pattern) ψ = 0` (trivial plasticity). **Proof term** chains
  `inner_write_eq_neg_kuramotoEnergy` (→ `kuramotoEnergy_eq_neg_inner` → `kuramotoEnergy`) and the abstract
  `retention_forces_zero_plasticity`. Load-bearing use of `kuramotoEnergy`: ✅.
- `retention_plasticity_incompatible_kuramoto` — the no-go form.

**Holographic-catalogue connection:** the abstract "codes overlap" hypothesis `⟪cnew,c⟫ ≠ 0` becomes the
concrete `⟪cosCode ψ, cosCode φ⟫ ≠ 0` — non-orthogonality of two configurations' cosine-codes in the real
Frobenius coupling geometry (SELECTIVE_PLASTICITY §5, the holographic catalogue where codes overlap by
construction).

### Axiom table (Target 1)

| theorem | axioms |
|---|---|
| `kuramotoEnergy_eq_neg_inner` | propext, Classical.choice, Quot.sound |
| `inner_write_eq_neg_kuramotoEnergy` | propext, Classical.choice, Quot.sound |
| `retention_forces_zero_plasticity_kuramoto` | propext, Classical.choice, Quot.sound |
| `retention_plasticity_incompatible_kuramoto` | propext, Classical.choice, Quot.sound |

### Referee checklist (Target 1)

- [ ] `kuramotoEnergy_eq_neg_inner`'s proof begins `rw [kuramotoEnergy]` — it unfolds the primitive, not a
  re-statement. (Root is load-bearing, not import-only.)
- [ ] `retention_forces_zero_plasticity_kuramoto` is stated purely in `kuramotoEnergy` and its proof routes
  through the bridge to the abstract theorem — remove the bridge and it does not typecheck.
- [ ] The abstract `retention_forces_zero_plasticity` (and the whole `SharedVariable` section) is UNCHANGED
  and still present — generality preserved, nothing weakened.
- [ ] Overlap hypothesis is `⟪cosCode ψ, cosCode φ⟫ ≠ 0`, i.e. the holographic overlap of real codes, not a
  smallness/genericity fudge.
- [ ] No `sorry`; axioms = blessed-3.

---

## TARGET 2 — NullBroadcast: ROOTING STRENGTHENED (definition-level → force-level)

**File:** `Foundation/Rung0_Substrate/NullBroadcast.lean` (edited: `import ...Kuramoto` added; new
force-level section; two node records).

### Before (verified): only the `symPart` DEFINITION was reused

The pre-existing `symUpdate_broadcast_null` proved the update's projection onto the symmetric subspace
(`symPart`, the *definition* vendored from Cancellation) is zero. It **did not touch `kuramotoGrad`** — it
was pure bond-index linear algebra. Confirmed by reading the proof term (`symPart_eq_zero_of_antisym`,
no oscillator primitive).

### After: rooted to the ACTUAL substrate force `kuramotoGrad`

New **`broadcast_kuramotoGrad_null`** (NullBroadcast.lean:~135):

```
kuramotoGrad (fun i j => L i j * e i j) φ = 0     -- e bond-antisym, L bond-sym
```

**Proof term (load-bearing):**
```
rw [kuramotoGrad_eq_symPart, symUpdate_broadcast_null he hL]; simp [kuramotoGrad]
```
- `kuramotoGrad_eq_symPart` (Cancellation.lean) — *itself rooted in `kuramotoGrad`*: the substrate force
  reads only the symmetric part of a coupling.
- `symUpdate_broadcast_null` — the existing null result: `symPart Δ = 0`.

So the force `kuramotoGrad Δ = kuramotoGrad (symPart Δ) = kuramotoGrad 0 = 0`. The "global scalar is
inert" statement is now about the **real phase dynamics `φ̇ = −kuramotoGrad`**, load-bearingly — not just
a symmetric-subspace projection. This is the requested connection of `symUpdate_broadcast_null` to the
real coupling update.

Downstream, threading the DERIVED antisymmetry:
- `broadcast_globalScalar_kuramotoGrad_null` — scalar (neuromodulatory) channel exerts zero force.
- **`traceLaw_globalScalar_kuramotoGrad_null`** (NullBroadcast.lean:~155): the XY-torque eligibility trace
  (antisymmetry **derived** via `eligibility_antisym ∘ xyDrive_antisym`, not assumed), gated by a global
  scalar, exerts ZERO `kuramotoGrad`. This routes `eligibility_antisym` into a `kuramotoGrad` statement.

### Axiom table (Target 2)

| theorem | axioms |
|---|---|
| `broadcast_kuramotoGrad_null` | propext, Classical.choice, Quot.sound |
| `broadcast_globalScalar_kuramotoGrad_null` | propext, Classical.choice, Quot.sound |
| `traceLaw_globalScalar_kuramotoGrad_null` | propext, Classical.choice, Quot.sound |

### Referee checklist (Target 2)

- [ ] `broadcast_kuramotoGrad_null` concludes about `kuramotoGrad` (the actual force), and its proof calls
  `kuramotoGrad_eq_symPart` (rooted in `kuramotoGrad`) + `symUpdate_broadcast_null`. Remove either and it
  fails — load-bearing, not import-only.
- [ ] `traceLaw_globalScalar_kuramotoGrad_null` load-bearingly consumes `eligibility_antisym`
  (`xyDrive_antisym`), so the DERIVED-antisymmetry hypothesis feeds the force statement.
- [ ] The original `symUpdate_broadcast_null` / `symUpdate_differenced_active` non-vacuity leg is unchanged.
- [ ] No `sorry`; axioms = blessed-3.

---

## Summary

| Target | Verdict | Load-bearing kuramoto primitive in proof term |
|---|---|---|
| 1. RetentionPlasticity | **ROOTED** (rooted corollary; general theorem kept) | `kuramotoEnergy` (unfolded in `kuramotoEnergy_eq_neg_inner`, chained into `retention_forces_zero_plasticity_kuramoto`) |
| 2. NullBroadcast | **ROOTED** (strengthened def-level → force-level) | `kuramotoGrad_eq_symPart` → `kuramotoGrad` (in `broadcast_kuramotoGrad_null`) |

/-
Rung 0 (substrate) — GT SEAM 3: THE RETENTION–PLASTICITY THEOREM (single shared variable).

THE STATEMENT. A "shared coupling variable" is a vector `w` in a real inner-product space; a prior
association is a code direction `c` whose retained content is read out as the projection `⟪w, c⟫`; a
pair-local write in ONE shared variable has a single scalar degree of freedom — an amplitude `a` along a
fixed new-code pattern `cnew`, i.e. the update is `u = a • cnew`. Then:

  • THE DISPLACEMENT of the prior code caused by the write is `⟪w+u, c⟫ − ⟪w, c⟫ = ⟪u, c⟫` — INDEPENDENT
    of the stored state `w` (the holographic fact: interference does not care what is already stored).
  • THE EXACT TIE (`displacement_plasticity_relation`): `⟪a•cnew, c⟫ · ⟪cnew,cnew⟫ = ⟪a•cnew, cnew⟫ ·
    ⟪cnew, c⟫`. Displacement × (code norm²) equals new-encoding × overlap.
  • THE IMPOSSIBILITY (load-bearing): if the codes are NOT orthogonal (`⟪cnew, c⟫ ≠ 0`), then perfect
    retention (`⟪u, c⟫ = 0`) FORCES trivial plasticity (`⟪u, cnew⟫ = 0`). Within one shared variable,
    lossless retention and a non-zero new encoding are INCOMPATIBLE whenever the codes overlap — and
    overlap is generic (SELECTIVE §4: content ⊥ structure top-1% overlap 0.00 is the *structural* axis;
    across content the catalogue is holographic and codes overlap by construction).

  • THE ESCAPE (existence, `segregated_escape`): a SEGREGATED second variable — an added coordinate the
    prior code does NOT occupy, i.e. a write direction ORTHOGONAL to `c` — achieves a NON-ZERO new
    encoding at ZERO displacement of the prior code. Witness in `EuclideanSpace ℝ (Fin 2)`: prior code on
    coordinate 0, second variable on coordinate 1, write along coordinate 1.

WHY / LOAD-BEARING STEP. `retention_forces_zero_plasticity` (equivalently `retention_plasticity_incompatible`
/ `plastic_write_displaces`) — the IMPOSSIBILITY half. It is derived from the exact algebraic tie
`displacement_plasticity_relation` by the non-orthogonality hypothesis, NOT from any smallness/genericity
assumption. THE TRIVIALITY TRAP is proving something vacuous like "if the update amplitude is zero then
retention holds" — that kills plasticity to buy retention and certifies nothing. The escape half
`segregated_escape` is the non-vacuity complement: it exhibits a genuinely NON-ZERO new encoding
(`⟪u, csecond⟫ ≠ 0`) coexisting with exact retention, so the impossibility is a real property of the
SHARED (overlapping, single-variable) regime and not a universal no-write theorem. The two halves
separate the shared-medium regime from the segregated regime, exactly as the empirics do.

SCOPE — what this node does NOT claim. It is the ALGEBRAIC CORE of a DEV-TIER empirical finding
(SELECTIVE_PLASTICITY_2026-07-20, TWO_VARIABLE_SUBSTRATE / FACTORIZED_SUBSTRATE_2026-07-21), not a
promotion of it. The "one shared variable" abstraction is a rank-one write `u = a • cnew` (one amplitude
along a fixed code pattern) — the honest model of a pair-local single-variable rule; it does NOT model
the full nonlinear settle, the `sin(θ_i−θ_j−δ)` carve dynamics, capacity, decay, or consolidation. The
readout is the linear projection `⟪w, c⟫`. The escape is an EXISTENCE statement (a segregated coordinate
exists that clears the bar), NOT a claim that any particular gated/factorized organ is a capability. No
STATE.md / packet / event / claim is touched.

Source: `coherence-lattice-compression/docs/analysis/SELECTIVE_PLASTICITY_2026-07-20.md` §1,§5 (the
irreducible single-variable frontier; displacement is total-phase, not which-bond); §5 mechanism
(holographic overlap). Escape: `TWO_VARIABLE_SUBSTRATE_2026-07-21.md` §1,§8 (segregated store clears the
bar) and `FACTORIZED_SUBSTRATE_2026-07-21.md` §Q2 (exact independence at zero inter-factor coupling).
HONEST STATUS: `proven` (kernel-clean, no sorry; certifies the algebraic core of a dev-tier finding).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0
open Foundation.Meta

section SharedVariable

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-! ### The honest objects: readout, displacement, new encoding. -/

/-- The retained content of a prior code `c` from the shared state `w` — the linear readout `⟪w, c⟫`. -/
noncomputable def priorReadout (w c : V) : ℝ := inner ℝ w c

/-- The displacement the write `u` inflicts on the prior code `c`: the change in that code's readout when
the shared state is updated `w ↦ w + u`. -/
noncomputable def writeDisplacement (w u c : V) : ℝ := priorReadout (w + u) c - priorReadout w c

/-- **Displacement is state-independent (the holographic fact).** The displacement of the prior code
equals the overlap `⟪u, c⟫` of the update with that code — it does NOT depend on the stored state `w`.
Interference does not care what is already stored; this is the linear-algebra shadow of
SELECTIVE_PLASTICITY §5 ("the catalogue is encoded holographically"). -/
theorem writeDisplacement_eq (w u c : V) : writeDisplacement w u c = inner ℝ u c := by
  simp only [writeDisplacement, priorReadout, inner_add_left]
  ring

/-! ### The single-shared-variable write and the exact tie. -/

/-- **THE EXACT TIE.** For a single-variable write `u = a • cnew` (one amplitude along the new-code
pattern), the displacement of the prior code and the new encoding are locked by
`⟪a•cnew, c⟫ · ⟪cnew,cnew⟫ = ⟪a•cnew, cnew⟫ · ⟪cnew, c⟫`. Both sides equal `a·⟪cnew,c⟫·⟪cnew,cnew⟫`.
This is the load-bearing algebra: displacement and plasticity are the SAME scalar `a` read through two
overlaps, so they cannot be independently set within one variable. -/
theorem displacement_plasticity_relation (c cnew : V) (a : ℝ) :
    (inner ℝ (a • cnew) c) * (inner ℝ cnew cnew)
      = (inner ℝ (a • cnew) cnew) * (inner ℝ cnew c) := by
  rw [real_inner_smul_left, real_inner_smul_left]; ring

/-- **THE IMPOSSIBILITY (load-bearing).** If the codes are NOT orthogonal (`⟪cnew, c⟫ ≠ 0`), then perfect
retention (`⟪a•cnew, c⟫ = 0`, zero displacement of the prior code) FORCES trivial plasticity
(`⟪a•cnew, cnew⟫ = 0`, zero new encoding). Derived from the exact tie: with displacement zero the tie's
left side is zero, so `plasticity · overlap = 0`, and overlap `≠ 0` kills plasticity. No smallness or
genericity hypothesis — this is exact. -/
theorem retention_forces_zero_plasticity (c cnew : V) (a : ℝ)
    (hoverlap : inner ℝ cnew c ≠ 0) (hret : inner ℝ (a • cnew) c = 0) :
    inner ℝ (a • cnew) cnew = 0 := by
  have hrel := displacement_plasticity_relation c cnew a
  rw [hret, zero_mul] at hrel
  rcases mul_eq_zero.mp hrel.symm with h | h
  · exact h
  · exact absurd h hoverlap

/-- **Incompatibility form.** Within one shared variable and with overlapping codes, you cannot have both
zero displacement of the prior code AND a non-zero new encoding. -/
theorem retention_plasticity_incompatible (c cnew : V) (a : ℝ)
    (hoverlap : inner ℝ cnew c ≠ 0) :
    ¬ (inner ℝ (a • cnew) c = 0 ∧ inner ℝ (a • cnew) cnew ≠ 0) := by
  rintro ⟨hret, hpl⟩
  exact hpl (retention_forces_zero_plasticity c cnew a hoverlap hret)

/-- **Contrapositive: a non-trivial write DISPLACES the prior code.** With overlapping codes, any write
that encodes something new (`⟪a•cnew, cnew⟫ ≠ 0`) necessarily moves the prior code's readout
(`⟪a•cnew, c⟫ ≠ 0`). -/
theorem plastic_write_displaces (c cnew : V) (a : ℝ)
    (hoverlap : inner ℝ cnew c ≠ 0) (hpl : inner ℝ (a • cnew) cnew ≠ 0) :
    inner ℝ (a • cnew) c ≠ 0 :=
  fun hret => hpl (retention_forces_zero_plasticity c cnew a hoverlap hret)

/-- **State-level restatement (grounds the impossibility on the shared state `w`).** For any stored state
`w`, a single-variable write with overlapping codes cannot both leave the prior code's readout unchanged
(`writeDisplacement w (a•cnew) c = 0`) and encode something new. -/
theorem lossless_plastic_write_impossible (w c cnew : V) (a : ℝ)
    (hoverlap : inner ℝ cnew c ≠ 0) :
    ¬ (writeDisplacement w (a • cnew) c = 0 ∧ inner ℝ (a • cnew) cnew ≠ 0) := by
  rw [writeDisplacement_eq]
  exact retention_plasticity_incompatible c cnew a hoverlap

end SharedVariable

/-! ### The ESCAPE — a segregated second variable clears the bar (existence). -/

/-- **THE ESCAPE (existence, non-vacuity complement).** There is a prior code `c`, a SEGREGATED second
variable `csecond` (an added coordinate the prior code does not occupy — `⟪csecond, c⟫ = 0`), and a write
`u` along it that achieves a NON-ZERO new encoding (`⟪u, csecond⟫ ≠ 0`) at EXACTLY ZERO displacement of
the prior code (`⟪u, c⟫ = 0`). Witness in `EuclideanSpace ℝ (Fin 2)`: prior code on coordinate 0, second
variable and write on coordinate 1. This is precisely the segregated-store escape
(TWO_VARIABLE_SUBSTRATE §8, FACTORIZED_SUBSTRATE §Q2): the impossibility above is a property of the
SHARED/overlapping regime, not a universal no-write law — orthogonality in the added coordinate escapes
it. Non-vacuous: the new encoding is genuinely non-zero. -/
theorem segregated_escape :
    ∃ (c csecond u : EuclideanSpace ℝ (Fin 2)),
      inner ℝ csecond c = (0 : ℝ) ∧            -- segregated: second variable ⊥ prior code
      inner ℝ u c = (0 : ℝ) ∧                  -- zero displacement of the prior code
      inner ℝ u csecond ≠ (0 : ℝ) := by        -- non-trivial new encoding
  refine ⟨EuclideanSpace.single 0 (1 : ℝ), EuclideanSpace.single 1 (1 : ℝ),
      EuclideanSpace.single 1 (1 : ℝ), ?_, ?_, ?_⟩
  · simp [EuclideanSpace.inner_single_left]
  · simp [EuclideanSpace.inner_single_left]
  · simp

/-! ### Node records — Rung 0, GT seam 3. -/

def node_displacement_plasticity_relation : NodeMeta :=
  { decl := ``displacement_plasticity_relation, rung := 0, kind := .proven,
    title := "RETENTION–PLASTICITY TIE: for a single-variable write u=a•cnew, ⟪u,c⟫·⟪cnew,cnew⟫ = ⟪u,cnew⟫·⟪cnew,c⟫ — displacement of the prior code and the new encoding are the SAME amplitude read through two overlaps, so they cannot be set independently within one shared variable",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §5 (displacement is total-phase); GT seam 3" }

def node_retention_forces_zero_plasticity : NodeMeta :=
  { decl := ``retention_forces_zero_plasticity, rung := 0, kind := .proven,
    title := "RETENTION–PLASTICITY IMPOSSIBILITY (load-bearing): with NON-ORTHOGONAL codes (⟪cnew,c⟫≠0), perfect retention (⟪u,c⟫=0) FORCES zero plasticity (⟪u,cnew⟫=0) for a single shared-variable write u=a•cnew — exact, no smallness hypothesis; NOT the vacuous 'a=0 ⇒ retention' trap",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §1 (frontier IRREDUCIBLE in the pair-local single-variable class); GT seam 3" }

def node_plastic_write_displaces : NodeMeta :=
  { decl := ``plastic_write_displaces, rung := 0, kind := .proven,
    title := "PLASTIC WRITE DISPLACES: with overlapping codes, any non-zero new encoding (⟪u,cnew⟫≠0) necessarily moves the prior code's readout (⟪u,c⟫≠0) — the contrapositive impossibility",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §5; GT seam 3" }

def node_writeDisplacement_eq : NodeMeta :=
  { decl := ``writeDisplacement_eq, rung := 0, kind := .proven,
    title := "HOLOGRAPHIC DISPLACEMENT: the displacement a write u inflicts on a prior code c equals ⟪u,c⟫, INDEPENDENT of the stored state w — interference does not care what is already stored",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §5 (holographic catalogue)" }

def node_segregated_escape : NodeMeta :=
  { decl := ``segregated_escape, rung := 0, kind := .proven,
    title := "SEGREGATED ESCAPE (existence / non-vacuity): a second variable ORTHOGONAL to the prior code (an added coordinate it does not occupy) achieves a NON-ZERO new encoding at ZERO displacement — the impossibility is a SHARED/overlapping-regime property, not a universal no-write law",
    paper := "TWO_VARIABLE_SUBSTRATE_2026-07-21.md §8; FACTORIZED_SUBSTRATE_2026-07-21.md §Q2" }

end Foundation.Rung0

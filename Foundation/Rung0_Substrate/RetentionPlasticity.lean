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

  • THE ROOTING (this file's Stage: `CouplingRoot`): the abstract inner-product space `V` is INSTANTIATED
    at the ACTUAL Kuramoto coupling space `EuclideanSpace ℝ (Fin n × Fin n)`, with the readout being the
    real coherence energy. The bridge `kuramotoEnergy_eq_neg_inner` — `kuramotoEnergy K φ =
    − ⟪couplingVec K, cosCode φ⟫` (the coherence energy IS a Frobenius readout of the coupling against
    the cosine-code of a configuration) — is load-bearing: through it the abstract impossibility becomes
    `retention_forces_zero_plasticity_kuramoto`, a statement about writing into the REAL couplings,
    whose proof term touches `kuramotoEnergy`. The "codes overlap" hypothesis is exactly the holographic
    fact `⟪cosCode ψ, cosCode φ⟫ ≠ 0` — two configurations' cosine-codes are non-orthogonal in the real
    coupling geometry (SELECTIVE §5, the holographic catalogue).

WHY / LOAD-BEARING STEP. `retention_forces_zero_plasticity` (equivalently `retention_plasticity_incompatible`
/ `plastic_write_displaces`) — the IMPOSSIBILITY half. It is derived from the exact algebraic tie
`displacement_plasticity_relation` by the non-orthogonality hypothesis, NOT from any smallness/genericity
assumption. THE TRIVIALITY TRAP is proving something vacuous like "if the update amplitude is zero then
retention holds" — that kills plasticity to buy retention and certifies nothing. The escape half
`segregated_escape` is the non-vacuity complement: it exhibits a genuinely NON-ZERO new encoding
(`⟪u, csecond⟫ ≠ 0`) coexisting with exact retention, so the impossibility is a real property of the
SHARED (overlapping, single-variable) regime and not a universal no-write theorem. The two halves
separate the shared-medium regime from the segregated regime, exactly as the empirics do.

RELATIONSHIP — abstract vs rooted (honest). The abstract `SharedVariable` section is KEPT in full: it is
the general theorem over any real inner-product space `V`, and its generality is a feature (it is what
lets the same algebra cover any linear-readout write rule). The `CouplingRoot` section does NOT replace
it; it INSTANTIATES it at `V := EuclideanSpace ℝ (Fin n × Fin n)` (the Kuramoto coupling space) and
supplies the physical bridge to `kuramotoEnergy`, so the impossibility is certified about the actual
substrate couplings, not only an abstract Hilbert space. The rooted corollary is a corollary OF the
abstract theorem — the abstract theorem remains the load-bearing algebra; the root is the identification
of its objects with the oscillator substrate.

SCOPE — what this node does NOT claim. It is the ALGEBRAIC CORE of a DEV-TIER empirical finding
(SELECTIVE_PLASTICITY_2026-07-20, TWO_VARIABLE_SUBSTRATE / FACTORIZED_SUBSTRATE_2026-07-21), not a
promotion of it. The "one shared variable" abstraction is a rank-one write `u = a • cnew` (one amplitude
along a fixed code pattern) — the honest model of a pair-local single-variable rule; it does NOT model
the full nonlinear settle, the `sin(θ_i−θ_j−δ)` carve dynamics, capacity, decay, or consolidation. The
readout is the linear projection `⟪w, c⟫` (rooted: the coherence energy `−kuramotoEnergy`, which IS
linear in the coupling at fixed configuration). The escape is an EXISTENCE statement (a segregated
coordinate exists that clears the bar), NOT a claim that any particular gated/factorized organ is a
capability. No STATE.md / packet / event / claim is touched.

Source: `coherence-lattice-compression/docs/analysis/SELECTIVE_PLASTICITY_2026-07-20.md` §1,§5 (the
irreducible single-variable frontier; displacement is total-phase, not which-bond); §5 mechanism
(holographic overlap). Escape: `TWO_VARIABLE_SUBSTRATE_2026-07-21.md` §1,§8 (segregated store clears the
bar) and `FACTORIZED_SUBSTRATE_2026-07-21.md` §Q2 (exact independence at zero inter-factor coupling).
HONEST STATUS: `proven` (kernel-clean, no sorry; certifies the algebraic core of a dev-tier finding).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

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

/-! ### CouplingRoot — the shared variable IS the Kuramoto coupling (rooted instantiation). -/

section CouplingRoot

variable {n : ℕ}

/-- The Kuramoto coupling `K : Fin n → Fin n → ℝ` as a vector in the coupling space
`EuclideanSpace ℝ (Fin n × Fin n)` (Frobenius geometry). -/
noncomputable def couplingVec (K : Fin n → Fin n → ℝ) : EuclideanSpace ℝ (Fin n × Fin n) :=
  (WithLp.equiv 2 (Fin n × Fin n → ℝ)).symm (fun p => K p.1 p.2)

/-- The *cosine-code* of a configuration `φ`: the pattern `(i,j) ↦ cos(φ_i − φ_j)` as a vector in the
coupling space. This is the "code direction" whose readout against a coupling is the coherence energy. -/
noncomputable def cosCode (φ : EuclideanSpace ℝ (Fin n)) : EuclideanSpace ℝ (Fin n × Fin n) :=
  (WithLp.equiv 2 (Fin n × Fin n → ℝ)).symm (fun p => Real.cos (φ p.1 - φ p.2))

@[simp] theorem couplingVec_apply (K : Fin n → Fin n → ℝ) (p : Fin n × Fin n) :
    couplingVec K p = K p.1 p.2 := rfl

@[simp] theorem cosCode_apply (φ : EuclideanSpace ℝ (Fin n)) (p : Fin n × Fin n) :
    cosCode φ p = Real.cos (φ p.1 - φ p.2) := rfl

/-- **THE ROOTING BRIDGE (load-bearing).** The coherence energy IS a Frobenius readout of the coupling
against the cosine-code of a configuration: `kuramotoEnergy K φ = − ⟪couplingVec K, cosCode φ⟫`. The proof
unfolds the actual `kuramotoEnergy` primitive and identifies its double sum with the coupling-space inner
product. Through this the abstract retention–plasticity impossibility is instantiated on the REAL
substrate. -/
theorem kuramotoEnergy_eq_neg_inner (K : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoEnergy K φ = - inner ℝ (couplingVec K) (cosCode φ) := by
  rw [kuramotoEnergy]
  congr 1
  rw [PiLp.inner_apply, Fintype.sum_prod_type]
  refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
  simp [couplingVec, cosCode, RCLike.inner_apply, mul_comm]

/-- The single-variable coupling write `a • cosCode ψ` (a rank-one write along the new configuration's
cosine-code) has coupling matrix `(i,j) ↦ a · cos(ψ_i − ψ_j)`; its readout against a configuration `χ` is
`−kuramotoEnergy (a·cos ψ-pattern) χ`. -/
theorem inner_write_eq_neg_kuramotoEnergy (ψ χ : EuclideanSpace ℝ (Fin n)) (a : ℝ) :
    inner ℝ (a • cosCode ψ) (cosCode χ)
      = - kuramotoEnergy (fun i j => a * Real.cos (ψ i - ψ j)) χ := by
  rw [kuramotoEnergy_eq_neg_inner, neg_neg, real_inner_smul_left]
  rw [PiLp.inner_apply, PiLp.inner_apply, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun p _ => ?_)
  simp [couplingVec, cosCode, RCLike.inner_apply]
  ring

/-- **ROOTED IMPOSSIBILITY on the real couplings (load-bearing use of `kuramotoEnergy`).** Instantiating
the abstract `retention_forces_zero_plasticity` at the Kuramoto coupling space: for configurations `φ`
(prior) and `ψ` (new) whose cosine-codes OVERLAP in the real coupling geometry
(`⟪cosCode ψ, cosCode φ⟫ ≠ 0`, the holographic-catalogue fact), a rank-one coupling write along `ψ`'s
code that PRESERVES the coherence-energy readout of the prior configuration
(`kuramotoEnergy (a·cos ψ-pattern) φ = 0`) necessarily stores ZERO coherence energy on the new
configuration (`kuramotoEnergy (a·cos ψ-pattern) ψ = 0`) — trivial plasticity. Lossless retention of a
prior code and a non-zero new encoding are incompatible within the single shared coupling. -/
theorem retention_forces_zero_plasticity_kuramoto (φ ψ : EuclideanSpace ℝ (Fin n)) (a : ℝ)
    (hoverlap : inner ℝ (cosCode ψ) (cosCode φ) ≠ 0)
    (hret : kuramotoEnergy (fun i j => a * Real.cos (ψ i - ψ j)) φ = 0) :
    kuramotoEnergy (fun i j => a * Real.cos (ψ i - ψ j)) ψ = 0 := by
  have hret' : inner ℝ (a • cosCode ψ) (cosCode φ) = 0 := by
    rw [inner_write_eq_neg_kuramotoEnergy, hret, neg_zero]
  have hpl := retention_forces_zero_plasticity (cosCode φ) (cosCode ψ) a hoverlap hret'
  have := inner_write_eq_neg_kuramotoEnergy ψ ψ a
  rw [hpl, eq_comm, neg_eq_zero] at this
  exact this

/-- **ROOTED INCOMPATIBILITY (the impossibility as a no-go).** On the real couplings, with overlapping
cosine-codes, a single-variable write cannot both preserve the prior configuration's coherence energy AND
encode non-zero coherence energy on the new configuration. -/
theorem retention_plasticity_incompatible_kuramoto (φ ψ : EuclideanSpace ℝ (Fin n)) (a : ℝ)
    (hoverlap : inner ℝ (cosCode ψ) (cosCode φ) ≠ 0) :
    ¬ (kuramotoEnergy (fun i j => a * Real.cos (ψ i - ψ j)) φ = 0
        ∧ kuramotoEnergy (fun i j => a * Real.cos (ψ i - ψ j)) ψ ≠ 0) := by
  rintro ⟨hret, hpl⟩
  exact hpl (retention_forces_zero_plasticity_kuramoto φ ψ a hoverlap hret)

end CouplingRoot

/-! ### Node records — Rung 0, GT seam 3. -/

def node_displacement_plasticity_relation : NodeMeta :=
  { decl := ``displacement_plasticity_relation, rung := 0, kind := .proven, root := .mathematics,
    title := "RETENTION–PLASTICITY TIE: for a single-variable write u=a•cnew, ⟪u,c⟫·⟪cnew,cnew⟫ = ⟪u,cnew⟫·⟪cnew,c⟫ — displacement of the prior code and the new encoding are the SAME amplitude read through two overlaps, so they cannot be set independently within one shared variable",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §5 (displacement is total-phase); GT seam 3" }

def node_retention_forces_zero_plasticity : NodeMeta :=
  { decl := ``retention_forces_zero_plasticity, rung := 0, kind := .proven, root := .mathematics,
    title := "RETENTION–PLASTICITY IMPOSSIBILITY (load-bearing): with NON-ORTHOGONAL codes (⟪cnew,c⟫≠0), perfect retention (⟪u,c⟫=0) FORCES zero plasticity (⟪u,cnew⟫=0) for a single shared-variable write u=a•cnew — exact, no smallness hypothesis; NOT the vacuous 'a=0 ⇒ retention' trap",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §1 (frontier IRREDUCIBLE in the pair-local single-variable class); GT seam 3" }

def node_plastic_write_displaces : NodeMeta :=
  { decl := ``plastic_write_displaces, rung := 0, kind := .proven, root := .mathematics,
    title := "PLASTIC WRITE DISPLACES: with overlapping codes, any non-zero new encoding (⟪u,cnew⟫≠0) necessarily moves the prior code's readout (⟪u,c⟫≠0) — the contrapositive impossibility",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §5; GT seam 3" }

def node_writeDisplacement_eq : NodeMeta :=
  { decl := ``writeDisplacement_eq, rung := 0, kind := .proven, root := .scaffold,
    title := "HOLOGRAPHIC DISPLACEMENT: the displacement a write u inflicts on a prior code c equals ⟪u,c⟫, INDEPENDENT of the stored state w — interference does not care what is already stored",
    paper := "SELECTIVE_PLASTICITY_2026-07-20.md §5 (holographic catalogue)" }

def node_segregated_escape : NodeMeta :=
  { decl := ``segregated_escape, rung := 0, kind := .proven, root := .mathematics,
    title := "SEGREGATED ESCAPE (existence / non-vacuity): a second variable ORTHOGONAL to the prior code (an added coordinate it does not occupy) achieves a NON-ZERO new encoding at ZERO displacement — the impossibility is a SHARED/overlapping-regime property, not a universal no-write law",
    paper := "TWO_VARIABLE_SUBSTRATE_2026-07-21.md §8; FACTORIZED_SUBSTRATE_2026-07-21.md §Q2" }

def node_kuramotoEnergy_eq_neg_inner : NodeMeta :=
  { decl := ``kuramotoEnergy_eq_neg_inner, rung := 0, kind := .proven, root := .rooted,
    title := "ROOTING BRIDGE: kuramotoEnergy K φ = −⟪couplingVec K, cosCode φ⟫ — the coherence energy IS a Frobenius readout of the actual coupling against a configuration's cosine-code; load-bearing use of the kuramotoEnergy primitive that roots the retention–plasticity impossibility on the real substrate",
    paper := "instantiates retention_forces_zero_plasticity at V := the Kuramoto coupling space; SELECTIVE_PLASTICITY_2026-07-20.md §5" }

def node_retention_forces_zero_plasticity_kuramoto : NodeMeta :=
  { decl := ``retention_forces_zero_plasticity_kuramoto, rung := 0, kind := .proven, root := .rooted,
    title := "ROOTED IMPOSSIBILITY: on the REAL Kuramoto couplings, overlapping cosine-codes (⟪cosCode ψ,cosCode φ⟫≠0) ⇒ a rank-one write preserving the prior configuration's coherence energy (kuramotoEnergy=0 at φ) stores ZERO coherence energy at ψ — retention–plasticity impossibility written into the actual couplings via kuramotoEnergy_eq_neg_inner",
    paper := "roots retention_forces_zero_plasticity on kuramotoEnergy; SELECTIVE_PLASTICITY_2026-07-20.md §1,§5; GT seam 3" }

end Foundation.Rung0

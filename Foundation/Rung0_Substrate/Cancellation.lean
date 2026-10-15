/-
Rung 0 (substrate) — THE CANCELLATION LEMMA: an antisymmetric (non-reciprocal, "directed")
affinity contributes ZERO to any even-pair-potential coherence energy, and hence exerts ZERO
force. This is the first-principles content of the routing wall W1 (READOUT_LEDGER §1,
`LIVING_MIND_ARCHITECTURE:2209-2241`, `ROUTING_SCOUT_FASTWEIGHT:113-127`), which reproduces
ROUTING-FAILS (7560544) analytically. It was DERIVED (paper-level) but had NEVER been formalized;
this file lands it as kernel nodes (blessed-three, no sorry).

THE STATEMENT (graph-independent — ANY n, ANY coupling, uniform or staggered/bipartite):
  For the Kuramoto/XY coherence energy `H = −∑_{i,j} K_{ij} cos(φ_i − φ_j)`, only the SYMMETRIC part
  `K^+_{ij} = (K_{ij}+K_{ji})/2` of the coupling enters — both the energy AND its gradient (the force).
  The antisymmetric part `K^−_{ij} = (K_{ij}−K_{ji})/2` cancels IDENTICALLY.

WHY (the mechanism, made a theorem): `cos(φ_i − φ_j)` is EVEN under i↔j (cos is even, φ_i−φ_j ↦
−(φ_i−φ_j)); an antisymmetric weight times an even pair-function pairs (i,j) with (j,i) into exact
negatives, so the double sum vanishes on ANY graph with ANY coupling. Equivalently the force `−∇H`
has a symmetric Hessian by Clairaut/Schwarz, so it is necessarily reciprocal; a directed
(A_{ij}≠A_{ji}) association is `−∇H` of nothing. This is why "attention-ness (query≠key asymmetry)
and EP-hostility (non-reciprocity) are the same object": the asymmetry attention needs is exactly
the asymmetry a scalar energy annihilates.

WHAT IT EXPLAINS: it REPRODUCES ROUTING-FAILS (7560544) analytically — the in-ENERGY delegation class:
any content-addressed routing implemented as a coupling term inside `H` and delegated to the settle is
covered by this identity. It does NOT explain all nine frozen in-medium routing negatives (routing
matrix, STATE.md:59-79): it is SILENT about RESONANCE-FAILS (an exceptional-point / settle-collapse mode,
not a coupling-in-`H` term) and GAUGE-FAILS, among others (`ERRATA_2026-07-09.md` §E5). The escape it
FORCES (does NOT forbid): routing delegated to the coherence energy must instead be a fast NON-GRADIENT
overlay on θ̇ OUTSIDE ∇H — a two-timescale split as a theorem, not a design choice.

SCOPE — what these nodes do NOT claim (honest limits, READOUT_LEDGER §1.5): this is a statement
about DYNAMICS (what a symmetric energy's force can carry). It does not touch W2 (info-absence at
L1) or W3 (decodability). And it says nothing about a per-site DRIVE d_i(t) added to θ̇ — that is
not a pairwise coupling term, so it is OUTSIDE the hypothesis of every lemma here (see
`docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md`).

HONEST STATUS: `proven` (all recorded nodes kernel-certified, no sorry; basis = the blessed three).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Kuramoto

namespace Foundation.Rung0
open Foundation.Meta

/-! ### The master lemma (scalar) — antisymmetric × even pair-function ⇒ double sum zero. -/

/-- **THE CANCELLATION LEMMA (scalar, graph-independent).** For any `n×n` array `A` that is
ANTISYMMETRIC (`A i j = −A j i`) and any pair-function `g` that is SYMMETRIC (`g i j = g j i`),
the double sum vanishes: `∑_i ∑_j A_{ij} g_{ij} = 0`. Proof: swap the summation order (relabel
i↔j), use `A_{ji}=−A_{ij}` and `g_{ji}=g_{ij}` ⇒ the sum equals its own negation ⇒ it is zero. No
graph structure, no assumption on `A` beyond antisymmetry. This is the atom under the routing wall
W1: an antisymmetric affinity contributes zero to any even-pair-potential energy. -/
theorem antisym_dsum_symm_zero {n : ℕ} (A g : Fin n → Fin n → ℝ)
    (hA : ∀ i j, A i j = - A j i) (hg : ∀ i j, g i j = g j i) :
    (∑ i, ∑ j, A i j * g i j) = 0 := by
  have key : (∑ i, ∑ j, A i j * g i j) = - (∑ i, ∑ j, A i j * g i j) := by
    calc (∑ i, ∑ j, A i j * g i j)
        = ∑ i, ∑ j, A j i * g j i := Finset.sum_comm
      _ = ∑ i, ∑ j, -(A i j * g i j) := by
            refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
            rw [hA j i, hg j i]; ring
      _ = - (∑ i, ∑ j, A i j * g i j) := by
            simp only [Finset.sum_neg_distrib]
  linarith

/-! ### The master lemma (vector) — antisymmetric M-valued array ⇒ double sum zero. -/

/-- **THE CANCELLATION LEMMA (vector, over any ℝ-module).** For any `n×n` array `F` valued in a real
vector space that is ANTISYMMETRIC (`F i j = −F j i`), `∑_i ∑_j F_{ij} = 0`. Same swap argument;
the sum equals its own negation, and a real module is torsion-free so `2•S=0 ⇒ S=0`. This is the
force-level twin of the scalar lemma: the Kuramoto gradient is a sum of such vector terms. -/
theorem antisym_dsum_zero {n : ℕ} {M : Type*} [AddCommGroup M] [Module ℝ M]
    (F : Fin n → Fin n → M) (hF : ∀ i j, F i j = - F j i) :
    (∑ i, ∑ j, F i j) = 0 := by
  have key : (∑ i, ∑ j, F i j) = - (∑ i, ∑ j, F i j) := by
    calc (∑ i, ∑ j, F i j)
        = ∑ i, ∑ j, F j i := Finset.sum_comm
      _ = ∑ i, ∑ j, -(F i j) := by
            refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
            exact hF j i
      _ = - (∑ i, ∑ j, F i j) := by
            simp only [Finset.sum_neg_distrib]
  have hSS : (∑ i, ∑ j, F i j) + (∑ i, ∑ j, F i j) = 0 := by
    nth_rewrite 1 [key]; exact neg_add_cancel _
  have h2 : (2 : ℝ) • (∑ i, ∑ j, F i j) = 0 := by rw [two_smul]; exact hSS
  have hinv : (2 : ℝ)⁻¹ • ((2 : ℝ) • (∑ i, ∑ j, F i j)) = (∑ i, ∑ j, F i j) := by
    rw [smul_smul, show (2 : ℝ)⁻¹ * 2 = 1 by norm_num, one_smul]
  rw [h2, smul_zero] at hinv
  exact hinv.symm

/-! ### Symmetric / antisymmetric decomposition of a coupling. -/

/-- The symmetric part of a coupling: `K^+_{ij} = (K_{ij}+K_{ji})/2` (the undirected bond, memory). -/
noncomputable def symPart {n : ℕ} (K : Fin n → Fin n → ℝ) : Fin n → Fin n → ℝ :=
  fun i j => (K i j + K j i) / 2

/-- The antisymmetric part of a coupling: `K^−_{ij} = (K_{ij}−K_{ji})/2` (the directed part, routing). -/
noncomputable def antisymPart {n : ℕ} (K : Fin n → Fin n → ℝ) : Fin n → Fin n → ℝ :=
  fun i j => (K i j - K j i) / 2

/-- The antisymmetric part is antisymmetric: `K^−_{ij} = −K^−_{ji}`. -/
theorem antisymPart_antisym {n : ℕ} (K : Fin n → Fin n → ℝ) :
    ∀ i j, antisymPart K i j = - antisymPart K j i := by
  intro i j; unfold antisymPart; ring

/-- The split: `K = K^+ + K^−` pointwise. -/
theorem coupling_split {n : ℕ} (K : Fin n → Fin n → ℝ) :
    ∀ i j, K i j = symPart K i j + antisymPart K i j := by
  intro i j; unfold symPart antisymPart; ring

/-! ### Application to the coherence energy (the ENERGY-level cancellation). -/

/-- The pair-function `cos(φ_i − φ_j)` is symmetric under i↔j (cos even). -/
theorem cos_diff_symm {n : ℕ} (φ : EuclideanSpace ℝ (Fin n)) :
    ∀ i j, Real.cos (φ i - φ j) = Real.cos (φ j - φ i) := by
  intro i j
  rw [show φ j - φ i = -(φ i - φ j) by ring, Real.cos_neg]

/-- **ANTISYMMETRIC COUPLING ⇒ ZERO ENERGY.** For any antisymmetric `A`, the coherence energy is
identically zero: `kuramotoEnergy A φ = 0`. The directed part of a coupling stores no energy — the
cancellation lemma applied with the even pair-function `cos(φ_i−φ_j)`. -/
theorem kuramotoEnergy_antisym_eq_zero {n : ℕ} (A : Fin n → Fin n → ℝ)
    (hA : ∀ i j, A i j = - A j i) (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoEnergy A φ = 0 := by
  unfold kuramotoEnergy
  rw [antisym_dsum_symm_zero A (fun i j => Real.cos (φ i - φ j)) hA (cos_diff_symm φ), neg_zero]

/-- **ONLY THE SYMMETRIC PART ENTERS THE ENERGY.** `kuramotoEnergy K φ = kuramotoEnergy K^+ φ` for
EVERY coupling `K` and every configuration `φ`: replacing a coupling by its symmetric part leaves the
coherence energy unchanged. So no coupling — uniform, staggered, or bipartite — can make its directed
(antisymmetric) part visible to the energy. Graph-independent. -/
theorem kuramotoEnergy_eq_symPart {n : ℕ} (K : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoEnergy K φ = kuramotoEnergy (symPart K) φ := by
  unfold kuramotoEnergy
  have hz : (∑ i, ∑ j, antisymPart K i j * Real.cos (φ i - φ j)) = 0 :=
    antisym_dsum_symm_zero (antisymPart K) (fun i j => Real.cos (φ i - φ j))
      (antisymPart_antisym K) (cos_diff_symm φ)
  congr 1
  calc (∑ i, ∑ j, K i j * Real.cos (φ i - φ j))
      = ∑ i, ∑ j, (symPart K i j * Real.cos (φ i - φ j)
          + antisymPart K i j * Real.cos (φ i - φ j)) := by
          refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
          rw [coupling_split K i j]; ring
    _ = (∑ i, ∑ j, symPart K i j * Real.cos (φ i - φ j))
        + (∑ i, ∑ j, antisymPart K i j * Real.cos (φ i - φ j)) := by
          rw [← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl (fun i _ => ?_)
          rw [← Finset.sum_add_distrib]
    _ = (∑ i, ∑ j, symPart K i j * Real.cos (φ i - φ j)) := by rw [hz, add_zero]

/-! ### Application to the force / gradient (the DYNAMICS-level cancellation — wall W1). -/

/-- **ANTISYMMETRIC COUPLING ⇒ ZERO FORCE.** For any antisymmetric `A`, the Kuramoto gradient
vanishes everywhere: `kuramotoGrad A φ = 0`. A purely directed coupling exerts NO force — the
vector cancellation lemma applied to the gradient terms `(A_{ij} sin(φ_i−φ_j))·(e_i−e_j)`, each of
which is antisymmetric under i↔j (A odd, sin odd, e_i−e_j odd ⇒ the product is odd). -/
theorem kuramotoGrad_antisym_eq_zero {n : ℕ} (A : Fin n → Fin n → ℝ)
    (hA : ∀ i j, A i j = - A j i) (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoGrad A φ = 0 := by
  unfold kuramotoGrad
  refine antisym_dsum_zero
    (fun i j => (A i j * Real.sin (φ i - φ j)) •
      (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))) ?_
  intro i j
  have hc : A j i * Real.sin (φ j - φ i) = A i j * Real.sin (φ i - φ j) := by
    rw [hA j i, show φ j - φ i = -(φ i - φ j) by ring, Real.sin_neg]; ring
  have hv : (EuclideanSpace.single j (1 : ℝ) - EuclideanSpace.single i (1 : ℝ))
          = -(EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ)) := by
    rw [neg_sub]
  rw [hc, hv, smul_neg, neg_neg]

/-- **ONLY THE SYMMETRIC PART EXERTS FORCE (the cancellation theorem, force form).**
`kuramotoGrad K φ = kuramotoGrad K^+ φ` for EVERY coupling and configuration: the force is a
function of the symmetric part `K^+_{ij}=(K_{ij}+K_{ji})/2` alone. The antisymmetric (directed,
query≠key) part cancels identically in `−∇H` — reproducing ROUTING-FAILS: a directed association
cannot act inside the energy, on any graph, with any coupling. -/
theorem kuramotoGrad_eq_symPart {n : ℕ} (K : Fin n → Fin n → ℝ)
    (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoGrad K φ = kuramotoGrad (symPart K) φ := by
  unfold kuramotoGrad
  have hz : (∑ i, ∑ j, (antisymPart K i j * Real.sin (φ i - φ j)) •
      (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))) = 0 := by
    have := kuramotoGrad_antisym_eq_zero (antisymPart K) (antisymPart_antisym K) φ
    unfold kuramotoGrad at this; exact this
  calc (∑ i, ∑ j, (K i j * Real.sin (φ i - φ j)) •
          (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ)))
      = ∑ i, ∑ j, ((symPart K i j * Real.sin (φ i - φ j)) •
            (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))
          + (antisymPart K i j * Real.sin (φ i - φ j)) •
            (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))) := by
        refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
        rw [← add_smul, ← add_mul, ← coupling_split K i j]
    _ = (∑ i, ∑ j, (symPart K i j * Real.sin (φ i - φ j)) •
            (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ)))
        + (∑ i, ∑ j, (antisymPart K i j * Real.sin (φ i - φ j)) •
            (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl (fun i _ => ?_)
        rw [← Finset.sum_add_distrib]
    _ = (∑ i, ∑ j, (symPart K i j * Real.sin (φ i - φ j)) •
            (EuclideanSpace.single i (1 : ℝ) - EuclideanSpace.single j (1 : ℝ))) := by
        rw [hz, add_zero]

/-! ### Node records — the cancellation lemma, Rung 0. -/

/-- The atom: antisymmetric × even pair-function ⇒ double sum zero (scalar, graph-independent). -/
def node_antisym_dsum_symm_zero : NodeMeta :=
  { decl := ``antisym_dsum_symm_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "CANCELLATION LEMMA (scalar): an ANTISYMMETRIC array A (A_ij=−A_ji) times a SYMMETRIC pair-function g (g_ij=g_ji) sums to ZERO: ∑_ij A_ij g_ij = 0. Graph-independent (any n, any A). The atom under routing wall W1",
    paper := "READOUT_LEDGER_2026-07-08.md §1; LIVING_MIND_ARCHITECTURE:2209-2241; ROUTING_SCOUT_FASTWEIGHT:113-127; docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md" }

/-- The vector twin: antisymmetric M-valued array ⇒ double sum zero (real module, force terms). -/
def node_antisym_dsum_zero : NodeMeta :=
  { decl := ``antisym_dsum_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "CANCELLATION LEMMA (vector, any ℝ-module): an ANTISYMMETRIC M-valued array F (F_ij=−F_ji) sums to ZERO: ∑_ij F_ij = 0 (swap ⇒ S=−S; real module torsion-free). The force-level twin — Kuramoto gradient terms are such vectors",
    paper := "READOUT_LEDGER_2026-07-08.md §1; docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md" }

/-- Energy cancellation: an antisymmetric coupling stores zero coherence energy. -/
def node_kuramotoEnergy_antisym_eq_zero : NodeMeta :=
  { decl := ``kuramotoEnergy_antisym_eq_zero, rung := 0, kind := .proven, root := .rooted,
    title := "ANTISYMMETRIC COUPLING ⇒ ZERO ENERGY: for antisymmetric A, kuramotoEnergy A φ = 0 (cancellation lemma with the even pair-function cos(φ_i−φ_j)). The directed part of a coupling stores no coherence energy",
    paper := "instantiates antisym_dsum_symm_zero on kuramotoEnergy; READOUT_LEDGER §1; docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md" }

/-- Energy invariance: only the symmetric part of a coupling enters the coherence energy. -/
def node_kuramotoEnergy_eq_symPart : NodeMeta :=
  { decl := ``kuramotoEnergy_eq_symPart, rung := 0, kind := .proven, root := .rooted,
    title := "ONLY THE SYMMETRIC PART ENTERS THE ENERGY: kuramotoEnergy K φ = kuramotoEnergy K⁺ φ where K⁺_ij=(K_ij+K_ji)/2 — no coupling (uniform/staggered/bipartite) makes its directed part visible to the energy. Graph-independent",
    paper := "antisym_dsum_symm_zero + coupling split; docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md" }

/-- Force cancellation: an antisymmetric coupling exerts zero force. -/
def node_kuramotoGrad_antisym_eq_zero : NodeMeta :=
  { decl := ``kuramotoGrad_antisym_eq_zero, rung := 0, kind := .proven, root := .rooted,
    title := "ANTISYMMETRIC COUPLING ⇒ ZERO FORCE: for antisymmetric A, kuramotoGrad A φ = 0 (vector cancellation on the terms (A_ij sin(φ_i−φ_j))·(e_i−e_j), each odd under i↔j). A purely directed coupling exerts no force",
    paper := "instantiates antisym_dsum_zero on kuramotoGrad; READOUT_LEDGER §1; docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md" }

/-- The cancellation theorem, force form: only the symmetric part exerts force (reproduces ROUTING-FAILS). -/
def node_kuramotoGrad_eq_symPart : NodeMeta :=
  { decl := ``kuramotoGrad_eq_symPart, rung := 0, kind := .proven, root := .rooted,
    title := "CANCELLATION THEOREM (force form): kuramotoGrad K φ = kuramotoGrad K⁺ φ — the force −∇H depends ONLY on the symmetric part K⁺; the antisymmetric (directed, query≠key) part cancels identically. Reproduces ROUTING-FAILS: directed association cannot act inside the energy on ANY graph",
    paper := "antisym_dsum_zero + coupling split; STATE.md:63 (ROUTING-FAILS 7560544); docs/BIPARTITE_NONRECIPROCITY_2026-07-08.md" }

end Foundation.Rung0

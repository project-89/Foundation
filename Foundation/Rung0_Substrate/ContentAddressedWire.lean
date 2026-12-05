/-
Rung 0 (substrate) — CONTENT-ADDRESSED WIRE KERNEL.

This file formalizes only the algebraic/operator seam exposed by the parent-mine
Lohe router scout at commit 16f469589c46948ab15b5cee2a02616f8dd93a09:

  raw affinity W_ij = exp (beta * score_ij)
  normalized affinity A_ij = W_ij / sum_k W_ik.

The proved content is deliberately narrower than the empirical story:

* a symmetric score gives a symmetric, strictly positive raw exponential affinity;
* multiplying by a symmetric graph mask preserves that raw reciprocity;
* every dense unmasked exponential row therefore has positive mass;
* row normalization has unit row sum and preserves nonnegativity;
* even when W is symmetric, unequal row masses plus a nonzero shared edge force
  A_ij != A_ji — row normalization can create transpose asymmetry;
* that ideal normalized operator nevertheless obeys detailed balance with the
  raw row masses, so transpose asymmetry alone is not a causal arrow;
* a concrete three-node symmetric affinity witnesses that mechanism; and
* if a normalized operator is held fixed while inserted into the reciprocal
  Kuramoto gradient, the existing cancellation theorem sees only its symmetric
  part. This does not compute the derivative of a hypothetical composite energy
  whose coupling itself depends on the differentiated state.

The parent runtime divides by `rowMass + 1e-12`. We therefore also formalize
that epsilon-stabilized implementation separately: its row sum is exactly
`rowMass / (rowMass + epsilon)`, strictly below one for positive epsilon and
positive row mass. It must not be silently identified with the ideal
row-stochastic operator.

The runtime composes sparse masking, full-state score recomputation, epsilon
division, tangent projection and a finite Euler step. This module proves the
operator factors and boundary identities, not bit-level or trajectory-level
equivalence to that NumPy composition.

ARCHITECTURAL CONSEQUENCE (not a capability theorem): a state-conditioned,
row-normalized affinity is eligible only as the fast C2 out-of-energy WIRE
operator. It must be hard-off during the C1 reciprocal equilibrium-propagation
measurement. These theorems prove no routing accuracy, semantic key, learned
Q/K/V map, separatrix crossing, persistence, continual learning, language, or
Living Mind rung closure. The parent result remains an exploratory mine scout
until an exact post-deviation vehicle receives a fresh frozen replication.

HONEST STATUS: the declarations recorded below are kernel-proven algebra. The
parent experiment is not promoted by these proofs.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Cancellation

namespace Foundation.Rung0
open Foundation.Meta

/-! ### Raw affinity and row normalization. -/

/-- The total outgoing mass of row `i`. -/
noncomputable def affinityRowSum {n : ℕ} (W : Fin n → Fin n → ℝ) (i : Fin n) : ℝ :=
  ∑ j, W i j

/-- Row-normalize an affinity matrix. This is the finite attention-like operator used below. -/
noncomputable def rowNormalizedAffinity {n : ℕ} (W : Fin n → Fin n → ℝ) :
    Fin n → Fin n → ℝ :=
  fun i j => W i j / affinityRowSum W i

/-- Exponential affinity built from a pair score. -/
noncomputable def expScoreAffinity {n : ℕ} (β : ℝ)
    (score : Fin n → Fin n → ℝ) : Fin n → Fin n → ℝ :=
  fun i j => Real.exp (β * score i j)

/-- Exponential pair affinity restricted by a (typically sparse) graph mask. -/
noncomputable def maskedExpScoreAffinity {n : ℕ} (β : ℝ)
    (mask score : Fin n → Fin n → ℝ) : Fin n → Fin n → ℝ :=
  fun i j => mask i j * expScoreAffinity β score i j

/-- A symmetric pair score produces a symmetric raw exponential affinity. -/
theorem expScoreAffinity_symm {n : ℕ} (β : ℝ) (score : Fin n → Fin n → ℝ)
    (hscore : ∀ i j, score i j = score j i) :
    ∀ i j, expScoreAffinity β score i j = expScoreAffinity β score j i := by
  intro i j
  unfold expScoreAffinity
  rw [hscore i j]

/-- Every raw exponential-affinity entry is strictly positive. -/
theorem expScoreAffinity_pos {n : ℕ} (β : ℝ) (score : Fin n → Fin n → ℝ)
    (i j : Fin n) :
    0 < expScoreAffinity β score i j := by
  exact Real.exp_pos _

/-- A symmetric graph mask preserves the reciprocity of a symmetric exponential score. -/
theorem maskedExpScoreAffinity_symm {n : ℕ} (β : ℝ)
    (mask score : Fin n → Fin n → ℝ)
    (hmask : ∀ i j, mask i j = mask j i)
    (hscore : ∀ i j, score i j = score j i) :
    ∀ i j, maskedExpScoreAffinity β mask score i j =
      maskedExpScoreAffinity β mask score j i := by
  intro i j
  unfold maskedExpScoreAffinity
  rw [hmask i j, expScoreAffinity_symm β score hscore i j]

/-- Any row of an exponential affinity indexed by an inhabited `Fin n` has positive mass. -/
theorem expScoreAffinity_rowSum_pos {n : ℕ} (β : ℝ)
    (score : Fin n → Fin n → ℝ) (i : Fin n) :
    0 < affinityRowSum (expScoreAffinity β score) i := by
  letI : Nonempty (Fin n) := ⟨i⟩
  unfold affinityRowSum
  exact Finset.sum_pos (fun j _ => expScoreAffinity_pos β score i j) Finset.univ_nonempty

/-- A row with nonzero raw mass normalizes to total mass one. -/
theorem rowNormalizedAffinity_row_sum {n : ℕ} (W : Fin n → Fin n → ℝ)
    (i : Fin n) (hi : affinityRowSum W i ≠ 0) :
    (∑ j, rowNormalizedAffinity W i j) = 1 := by
  unfold affinityRowSum at hi
  simp only [rowNormalizedAffinity]
  rw [← Finset.sum_div, affinityRowSum, div_self hi]

/-- Nonnegative raw weights with positive row mass stay nonnegative after normalization. -/
theorem rowNormalizedAffinity_nonneg {n : ℕ} (W : Fin n → Fin n → ℝ)
    (i j : Fin n) (hW : 0 ≤ W i j) (hi : 0 < affinityRowSum W i) :
    0 ≤ rowNormalizedAffinity W i j := by
  exact div_nonneg hW hi.le

/-! ### Runtime epsilon stabilization is not exact row stochasticity. -/

/-- The epsilon-stabilized row division used by the parent NumPy scout. -/
noncomputable def epsilonRowNormalizedAffinity {n : ℕ} (ε : ℝ)
    (W : Fin n → Fin n → ℝ) : Fin n → Fin n → ℝ :=
  fun i j => W i j / (affinityRowSum W i + ε)

/-- An epsilon-stabilized row sums to `rowMass / (rowMass + epsilon)`. -/
theorem epsilonRowNormalizedAffinity_row_sum {n : ℕ} (ε : ℝ)
    (W : Fin n → Fin n → ℝ) (i : Fin n) :
    (∑ j, epsilonRowNormalizedAffinity ε W i j) =
      affinityRowSum W i / (affinityRowSum W i + ε) := by
  simp only [epsilonRowNormalizedAffinity]
  rw [← Finset.sum_div, affinityRowSum]

/-- With positive row mass and positive epsilon, the implemented row sum is strictly below one. -/
theorem epsilonRowNormalizedAffinity_row_sum_lt_one {n : ℕ} (ε : ℝ)
    (W : Fin n → Fin n → ℝ) (i : Fin n)
    (hrow : 0 < affinityRowSum W i) (hε : 0 < ε) :
    (∑ j, epsilonRowNormalizedAffinity ε W i j) < 1 := by
  rw [epsilonRowNormalizedAffinity_row_sum]
  apply (div_lt_one (by linarith)).2
  linarith

/-! ### The transpose-symmetry/detailed-balance boundary. -/

/-- Symmetric raw weights remain symmetric when all row masses agree. -/
theorem rowNormalizedAffinity_symm_of_rowSum_eq {n : ℕ}
    (W : Fin n → Fin n → ℝ)
    (hW : ∀ i j, W i j = W j i)
    (hrow : ∀ i j, affinityRowSum W i = affinityRowSum W j) :
    ∀ i j, rowNormalizedAffinity W i j = rowNormalizedAffinity W j i := by
  intro i j
  unfold rowNormalizedAffinity
  rw [hW i j, hrow i j]

/-- Row-normalizing a symmetric affinity obeys detailed balance with respect to its raw row
masses. Thus transpose asymmetry from unequal row masses is still reversible and is not, by itself,
a proof of a causal transport arrow. -/
theorem rowNormalizedAffinity_detailedBalance {n : ℕ}
    (W : Fin n → Fin n → ℝ)
    (hW : ∀ i j, W i j = W j i)
    {i j : Fin n}
    (hi : affinityRowSum W i ≠ 0)
    (hj : affinityRowSum W j ≠ 0) :
    affinityRowSum W i * rowNormalizedAffinity W i j =
      affinityRowSum W j * rowNormalizedAffinity W j i := by
  unfold rowNormalizedAffinity
  calc
    affinityRowSum W i * (W i j / affinityRowSum W i) = W i j := by field_simp
    _ = W j i := hW i j
    _ = affinityRowSum W j * (W j i / affinityRowSum W j) := by field_simp

/-- **ROW NORMALIZATION CAN CREATE TRANSPOSE ASYMMETRY.** For symmetric raw weights, a nonzero
edge between rows with unequal total mass becomes unequal under transposition after normalization.
By `rowNormalizedAffinity_detailedBalance`, this does not by itself establish irreversibility. -/
theorem rowNormalizedAffinity_ne_transpose_of_rowSum_ne {n : ℕ}
    (W : Fin n → Fin n → ℝ)
    (hW : ∀ i j, W i j = W j i)
    {i j : Fin n}
    (hij : W i j ≠ 0)
    (hi : affinityRowSum W i ≠ 0)
    (hj : affinityRowSum W j ≠ 0)
    (hrow : affinityRowSum W i ≠ affinityRowSum W j) :
    rowNormalizedAffinity W i j ≠ rowNormalizedAffinity W j i := by
  intro h
  unfold rowNormalizedAffinity at h
  rw [hW j i] at h
  have hcross : W i j * affinityRowSum W j = W i j * affinityRowSum W i :=
    (div_eq_div_iff hi hj).mp h
  have hzero : W i j * (affinityRowSum W j - affinityRowSum W i) = 0 := by
    linarith
  rcases mul_eq_zero.mp hzero with hw | hrs
  · exact hij hw
  · exact hrow (sub_eq_zero.mp hrs).symm

/-! ### A finite witness: symmetric raw affinity, transpose-asymmetric normalized operator. -/

/-- Symmetric three-node raw affinity with unequal row masses `(2,3,3)`. -/
def threeNodeRawAffinity : Fin 3 → Fin 3 → ℝ :=
  ![![0, 1, 1], ![1, 0, 2], ![1, 2, 0]]

/-- The three-node raw affinity is symmetric. -/
theorem threeNodeRawAffinity_symm :
    ∀ i j, threeNodeRawAffinity i j = threeNodeRawAffinity j i := by
  intro i j
  fin_cases i <;> fin_cases j <;> norm_num [threeNodeRawAffinity]

/-- In the witness, normalization gives `A_01=1/2` but `A_10=1/3`. -/
theorem threeNode_rowNormalization_has_asymmetric_entries :
    rowNormalizedAffinity threeNodeRawAffinity 0 1 = (1 : ℝ) / 2 ∧
    rowNormalizedAffinity threeNodeRawAffinity 1 0 = (1 : ℝ) / 3 := by
  constructor <;>
    norm_num [rowNormalizedAffinity, affinityRowSum, threeNodeRawAffinity,
      Fin.sum_univ_succ]

/-- The witness's normalized operator is not symmetric. -/
theorem threeNode_rowNormalizedAffinity_not_symm :
    ∃ i j, rowNormalizedAffinity threeNodeRawAffinity i j ≠
      rowNormalizedAffinity threeNodeRawAffinity j i := by
  refine ⟨0, 1, ?_⟩
  rcases threeNode_rowNormalization_has_asymmetric_entries with ⟨h01, h10⟩
  rw [h01, h10]
  norm_num

/-! ### Energy boundary: transpose asymmetry cannot hide inside reciprocal EP energy. -/

/-- With the coupling treated as fixed during differentiation, any row-normalized affinity inserted
into the reciprocal Kuramoto gradient is observationally identical to its symmetric part. This
theorem does not differentiate through a state-dependent `W`; the operational wire is classified as
an explicit out-of-energy update law. -/
theorem rowNormalizedAffinity_kuramotoGrad_eq_symPart {n : ℕ}
    (W : Fin n → Fin n → ℝ) (φ : EuclideanSpace ℝ (Fin n)) :
    kuramotoGrad (rowNormalizedAffinity W) φ =
      kuramotoGrad (symPart (rowNormalizedAffinity W)) φ :=
  kuramotoGrad_eq_symPart (rowNormalizedAffinity W) φ

/-! ### Node records — formal operator seam only, no routing-capability promotion. -/

def node_expScoreAffinity_symm : NodeMeta :=
  { decl := ``expScoreAffinity_symm, rung := 0, kind := .proven, root := .mathematics,
    title := "CONTENT-AFFINITY RAW RECIPROCITY: a symmetric pair score passed through exp(beta * score) produces a symmetric raw affinity W_ij=W_ji",
    paper := "parent mine commit 16f469589c46948ab15b5cee2a02616f8dd93a09; experiments/router_test/router_test.py:111-123; Foundation kernelization only" }

def node_maskedExpScoreAffinity_symm : NodeMeta :=
  { decl := ``maskedExpScoreAffinity_symm, rung := 0, kind := .proven, root := .mathematics,
    title := "MASKED CONTENT-AFFINITY RECIPROCITY: a symmetric sparse mask preserves the symmetry of exp(beta * symmetric-score) before row normalization",
    paper := "parent mine commit 16f469589c46948ab15b5cee2a02616f8dd93a09; MASK-multiplied raw affinity in experiments/router_test/router_test.py" }

def node_rowNormalizedAffinity_row_sum : NodeMeta :=
  { decl := ``rowNormalizedAffinity_row_sum, rung := 0, kind := .proven, root := .mathematics,
    title := "ROW-STOCHASTIC NORMALIZATION: if a finite affinity row has nonzero mass, its row-normalized weights sum exactly to one",
    paper := "parent mine commit 16f469589c46948ab15b5cee2a02616f8dd93a09; attention-form operator seam" }

def node_epsilonRowNormalizedAffinity_row_sum_lt_one : NodeMeta :=
  { decl := ``epsilonRowNormalizedAffinity_row_sum_lt_one, rung := 0, kind := .proven, root := .mathematics,
    title := "RUNTIME NORMALIZATION BOUNDARY: division by rowMass + positive epsilon is strictly sub-stochastic, not the exact row-stochastic idealization",
    paper := "parent mine commit 16f469589c46948ab15b5cee2a02616f8dd93a09; router_test.py uses denominator Kraw.sum(axis=1)+1e-12" }

def node_rowNormalizedAffinity_ne_transpose_of_rowSum_ne : NodeMeta :=
  { decl := ``rowNormalizedAffinity_ne_transpose_of_rowSum_ne, rung := 0, kind := .proven, root := .mathematics,
    title := "ROW NORMALIZATION CAN CREATE TRANSPOSE ASYMMETRY: symmetric raw W, a nonzero shared edge, and unequal nonzero row masses force A_ij != A_ji, without yet proving an irreversible causal arrow",
    paper := "formal mechanism audit of parent mine router commit 16f469589c46948ab15b5cee2a02616f8dd93a09" }

def node_rowNormalizedAffinity_detailedBalance : NodeMeta :=
  { decl := ``rowNormalizedAffinity_detailedBalance, rung := 0, kind := .proven, root := .mathematics,
    title := "REVERSIBLE NORMALIZATION BOUNDARY: row-normalizing symmetric raw affinity obeys detailed balance with raw row masses, so transpose asymmetry alone is not operational directionality",
    paper := "hostile formal review of parent mine router commit 16f469589c46948ab15b5cee2a02616f8dd93a09" }

def node_threeNode_rowNormalizedAffinity_not_symm : NodeMeta :=
  { decl := ``threeNode_rowNormalizedAffinity_not_symm, rung := 0, kind := .proven, root := .mathematics,
    title := "FINITE TRANSPOSE-ASYMMETRY WITNESS: symmetric 3-node raw affinity with row masses (2,3,3) normalizes to A_01=1/2 and A_10=1/3 while remaining detailed-balanced",
    paper := "constructive witness for the content-addressed WIRE energy boundary" }

def node_rowNormalizedAffinity_kuramotoGrad_eq_symPart : NodeMeta :=
  { decl := ``rowNormalizedAffinity_kuramotoGrad_eq_symPart, rung := 0, kind := .proven, root := .mathematics,
    title := "CONTENT-WIRE ENERGY BOUNDARY: with coupling frozen during differentiation, a row-normalized affinity in the reciprocal Kuramoto gradient is identical to its symmetric part; an operational directed wire is a separate out-of-energy law",
    paper := "specializes Foundation.Rung0.kuramotoGrad_eq_symPart; Living Mind C1 reciprocal learning / C2 directed-wire split" }

end Foundation.Rung0

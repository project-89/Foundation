/-
Rung 0 (substrate) — THE MAXWELL STEP (PHASE 4):
LIVING-SHEET SPONTANEOUS ORGANOGENESIS, EXACT PERMUTATION & SUBSPACE-TRAPPING NO-GOS,
K_N BIFURCATION THRESHOLD, PERSISTENT-YET-REVISABLE CARVED NEIGHBORHOODS,
LIVING VS. FROZEN CONDITIONAL & FINITE-TIME SHOCK QUARANTINE,
O(D)-INVARIANT OPERATOR-COMMUTANT MULTI-SENSE AFFINITY,
EXACT COARSE-SCALE META-OSCILLATOR REDUCTION, AND CONDITIONAL 4-TIER TIMESCALE SEPARATION.

Phase 4 formalization of `docs/MAXWELL_PHASE4_ORGANOGENESIS.md` (5 Rung-0 nodes):
  1. `undifferentiated_sheet_symmetry_invariance_and_bifurcation_threshold` (`.rooted`, `spine_law_strict`)
  2. `living_sheet_carved_neighborhoods_shock_quarantine_and_revisability` (`.rooted`, `spine_law_strict`)
  3. `operator_commutant_affinity_and_multi_sense_subspace_quarantine_math` (`.mathematics`, `standalone_mathematics`)
  4. `coarse_scale_meta_oscillator_reduction_and_timescale_hierarchy` (`.rooted`, `spine_law_strict`)
  5. `organogenesis_boundary_preservation_and_concrete_witness_math` (`.mathematics`, `standalone_mathematics`)

Strictly Rung 0 (zero Rung-1/Rung-2 imports), zero `sorry`, zero `admit`, zero `native_decide`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.MaxwellMetriplecticCore
import Foundation.Rung0_Substrate.MaxwellMetriplecticDissipation
import Foundation.Rung0_Substrate.MaxwellMetriplecticUnification
import Foundation.Rung0_Substrate.SpectralFreeCoherenceCapital

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.MaxwellOrganogenesisAndScaleLaws

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Rung0.LivingLLGGyrotropicCoherence
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.SpectralLoheNystrom
open Foundation.Rung0.CoherenceCapitalLohe
open Foundation.Rung0.HankelRealizationEntanglement
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.MaxwellMetriplecticCore
open Foundation.Rung0.MaxwellMetriplecticDissipation
open Foundation.Rung0.MaxwellMetriplecticUnification
open Foundation.Rung0.SpectralFreeCoherenceCapital
open Foundation.Bessel
open Filter Topology
open scoped BigOperators Matrix RealInnerProductSpace

noncomputable section

/-! ## Section 0 — Undifferentiated Complete Sheet `completeGraph N` & Shared Calculus Helpers -/

section CompleteSheetInfrastructure

/-- All strictly ordered unordered-edge pairs `(i, j)` with `i < j` on `Fin N`. -/
def strictPairs (N : ℕ) : Finset (Fin N × Fin N) :=
  Finset.univ.filter fun p => p.1 < p.2

/-- Canonical bijection between edge indices `Fin (strictPairs N).card` and strictly ordered pairs. -/
def strictPairsEquiv (N : ℕ) : Fin (strictPairs N).card ≃ { p : Fin N × Fin N // p ∈ strictPairs N } :=
  (strictPairs N).equivFin.symm

/-- Completely undifferentiated loopless all-to-all bond graph `K_N` (every unordered pair `{i, j}`
with `i < j` appears once; zero organ labels, zero planted partitions). -/
def completeGraph (N : ℕ) : BondGraph N (strictPairs N).card where
  src e := (strictPairsEquiv N e).1.1
  dst e := (strictPairsEquiv N e).1.2

lemma completeGraph_src_lt_dst {N : ℕ} (e : Fin (strictPairs N).card) :
    (completeGraph N).src e < (completeGraph N).dst e :=
  (Finset.mem_filter.mp (strictPairsEquiv N e).2).2

lemma completeGraph_loopless {N : ℕ} (e : Fin (strictPairs N).card) :
    (completeGraph N).src e ≠ (completeGraph N).dst e :=
  (completeGraph_src_lt_dst e).ne

/-- Ordered unordered-pair helper `(min a b, max a b) ∈ strictPairs N` for distinct `a ≠ b`. -/
def mkStrictPair {N : ℕ} (a b : Fin N) (hab : a ≠ b) : { p : Fin N × Fin N // p ∈ strictPairs N } :=
  if h : a < b then
    ⟨(a, b), Finset.mem_filter.mpr ⟨Finset.mem_univ _, h⟩⟩
  else
    ⟨(b, a), Finset.mem_filter.mpr ⟨Finset.mem_univ _, lt_of_le_of_ne (not_lt.mp h) hab.symm⟩⟩

/-- Induced edge permutation on `completeGraph N` for any site permutation `σ : Equiv.Perm (Fin N)`. -/
def edgePerm (N : ℕ) (σ : Equiv.Perm (Fin N)) : Equiv.Perm (Fin (strictPairs N).card) where
  toFun e := (strictPairsEquiv N).symm
    (mkStrictPair (σ ((completeGraph N).src e)) (σ ((completeGraph N).dst e))
      (σ.injective.ne (completeGraph_loopless e)))
  invFun e := (strictPairsEquiv N).symm
    (mkStrictPair (σ.symm ((completeGraph N).src e)) (σ.symm ((completeGraph N).dst e))
      (σ.symm.injective.ne (completeGraph_loopless e)))
  left_inv e := by
    apply (strictPairsEquiv N).injective
    apply Subtype.ext
    have hlt := completeGraph_src_lt_dst e
    unfold mkStrictPair completeGraph
    simp only [Equiv.apply_symm_apply]
    split_ifs with h1 h2 h3
    · simp
    · exfalso; simp only [Equiv.symm_apply_apply] at h2; exact h2 hlt
    · exfalso; simp only [Equiv.symm_apply_apply] at h3; exact lt_asymm hlt h3
    · simp
  right_inv e := by
    apply (strictPairsEquiv N).injective
    apply Subtype.ext
    have hlt := completeGraph_src_lt_dst e
    unfold mkStrictPair completeGraph
    simp only [Equiv.apply_symm_apply]
    split_ifs with h1 h2 h3
    · simp
    · exfalso; simp only [Equiv.apply_symm_apply] at h2; exact h2 hlt
    · exfalso; simp only [Equiv.apply_symm_apply] at h3; exact lt_asymm hlt h3
    · simp

lemma edgePerm_endpoints {N : ℕ} (σ : Equiv.Perm (Fin N)) (e : Fin (strictPairs N).card) :
    ((completeGraph N).src (edgePerm N σ e) = σ ((completeGraph N).src e) ∧
      (completeGraph N).dst (edgePerm N σ e) = σ ((completeGraph N).dst e)) ∨
    ((completeGraph N).src (edgePerm N σ e) = σ ((completeGraph N).dst e) ∧
      (completeGraph N).dst (edgePerm N σ e) = σ ((completeGraph N).src e)) := by
  unfold edgePerm mkStrictPair completeGraph
  simp only [Equiv.coe_fn_mk, Equiv.apply_symm_apply]
  split_ifs
  · exact Or.inl ⟨rfl, rfl⟩
  · exact Or.inr ⟨rfl, rfl⟩

lemma sum_completeGraph_eq_sum_strictPairs {N : ℕ} {α : Type*} [AddCommMonoid α]
    (f : Fin N → Fin N → α) :
    (∑ e : Fin (strictPairs N).card, f ((completeGraph N).src e) ((completeGraph N).dst e)) =
      ∑ p ∈ strictPairs N, f p.1 p.2 := by
  rw [← Finset.sum_attach (strictPairs N) (fun p => f p.1 p.2)]
  exact Fintype.sum_equiv (strictPairsEquiv N) _ _ fun _ => rfl

lemma two_mul_sum_completeGraph_symm {N : ℕ} (f : Fin N → Fin N → ℝ)
    (hsym : ∀ i j, f i j = f j i) :
    2 * (∑ e : Fin (strictPairs N).card, f ((completeGraph N).src e) ((completeGraph N).dst e)) =
      ∑ i : Fin N, ∑ j : Fin N, if i ≠ j then f i j else 0 := by
  rw [sum_completeGraph_eq_sum_strictPairs]
  have hgt : ∑ p ∈ Finset.univ.filter (fun p : Fin N × Fin N => p.2 < p.1), f p.1 p.2 =
      ∑ p ∈ strictPairs N, f p.1 p.2 := by
    refine Finset.sum_nbij (fun p => (p.2, p.1)) ?_ ?_ ?_ ?_
    · intro p hp; simp only [Finset.mem_filter, Finset.mem_univ, true_and, strictPairs] at hp ⊢; exact hp
    · intro p _ q _ h; exact Prod.ext (congrArg Prod.snd h) (congrArg Prod.fst h)
    · intro p hp
      simp only [Finset.mem_coe, strictPairs, Finset.mem_filter, Finset.mem_univ, true_and] at hp
      exact ⟨(p.2, p.1), Finset.mem_coe.mpr (Finset.mem_filter.mpr ⟨Finset.mem_univ _, hp⟩), rfl⟩
    · intro p _; exact hsym p.1 p.2
  have hdisj : Disjoint (strictPairs N)
      (Finset.univ.filter fun p : Fin N × Fin N => p.2 < p.1) := by
    unfold strictPairs
    rw [Finset.disjoint_filter]
    intro p _ h1 h2; exact lt_asymm h1 h2
  have hunion : strictPairs N ∪ Finset.univ.filter (fun p : Fin N × Fin N => p.2 < p.1) =
      Finset.univ.filter (fun p : Fin N × Fin N => p.1 ≠ p.2) := by
    ext p
    simp only [strictPairs, Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]
    exact ne_iff_lt_or_gt.symm
  have htot : (∑ p ∈ strictPairs N, f p.1 p.2) +
      (∑ p ∈ Finset.univ.filter (fun p : Fin N × Fin N => p.2 < p.1), f p.1 p.2) =
      ∑ p ∈ Finset.univ.filter (fun p : Fin N × Fin N => p.1 ≠ p.2), f p.1 p.2 := by
    rw [← Finset.sum_union hdisj, hunion]
  rw [hgt] at htot
  have hprod : ∑ p ∈ Finset.univ.filter (fun p : Fin N × Fin N => p.1 ≠ p.2), f p.1 p.2 =
      ∑ i : Fin N, ∑ j : Fin N, if i ≠ j then f i j else 0 := by
    rw [Finset.sum_filter, Fintype.sum_prod_type]
  linarith

lemma siteField_completeGraph {D N : ℕ} (k : Fin (strictPairs N).card → ℝ)
    (x : Fin N → Fin D → ℝ) (i : Fin N) :
    siteField (completeGraph N) k x i =
      ∑ j : Fin N, if h : i ≠ j then
        k ((strictPairsEquiv N).symm (mkStrictPair i j h)) • x j
      else 0 := by
  ext a
  unfold siteField
  rw [Finset.sum_apply, Finset.sum_apply]
  have hsplit : (∑ e : Fin (strictPairs N).card,
      (((if (completeGraph N).src e = i then k e else 0) • x ((completeGraph N).dst e) +
        (if (completeGraph N).dst e = i then k e else 0) • x ((completeGraph N).src e)) a)) =
      (∑ e ∈ Finset.univ.filter (fun e : Fin (strictPairs N).card => (completeGraph N).src e = i),
        k e * x ((completeGraph N).dst e) a) +
      (∑ e ∈ Finset.univ.filter (fun e : Fin (strictPairs N).card => (completeGraph N).dst e = i),
        k e * x ((completeGraph N).src e) a) := by
    simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, ite_mul, zero_mul]
    rw [Finset.sum_add_distrib, Finset.sum_filter, Finset.sum_filter]
  rw [hsplit]
  have h1 : (∑ e ∈ Finset.univ.filter (fun e : Fin (strictPairs N).card => (completeGraph N).src e = i),
      k e * x ((completeGraph N).dst e) a) =
      ∑ j ∈ Finset.univ.filter (fun j : Fin N => i < j),
        (if h : i ≠ j then k ((strictPairsEquiv N).symm (mkStrictPair i j h)) * x j a else 0) := by
    refine Finset.sum_nbij (fun e => (completeGraph N).dst e) ?_ ?_ ?_ ?_
    · intro e he
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at he ⊢
      rw [← he]; exact completeGraph_src_lt_dst e
    · intro e₁ he₁ e₂ he₂ hdst
      simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at he₁ he₂
      apply (strictPairsEquiv N).injective
      apply Subtype.ext
      exact Prod.ext (he₁.trans he₂.symm) hdst
    · intro j hj
      simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at hj
      refine ⟨(strictPairsEquiv N).symm ⟨(i, j), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩⟩, ?_, ?_⟩
      · simp [completeGraph]
      · simp [completeGraph]
    · intro e he
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at he
      have hlt : i < (completeGraph N).dst e := by rw [← he]; exact completeGraph_src_lt_dst e
      rw [dif_pos hlt.ne]
      congr 2
      apply (strictPairsEquiv N).injective
      apply Subtype.ext
      simp only [Equiv.apply_symm_apply, mkStrictPair, dif_pos hlt]
      exact Prod.ext he rfl
  have h2 : (∑ e ∈ Finset.univ.filter (fun e : Fin (strictPairs N).card => (completeGraph N).dst e = i),
      k e * x ((completeGraph N).src e) a) =
      ∑ j ∈ Finset.univ.filter (fun j : Fin N => j < i),
        (if h : i ≠ j then k ((strictPairsEquiv N).symm (mkStrictPair i j h)) * x j a else 0) := by
    refine Finset.sum_nbij (fun e => (completeGraph N).src e) ?_ ?_ ?_ ?_
    · intro e he
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at he ⊢
      rw [← he]; exact completeGraph_src_lt_dst e
    · intro e₁ he₁ e₂ he₂ hsrc
      simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at he₁ he₂
      apply (strictPairsEquiv N).injective
      apply Subtype.ext
      exact Prod.ext hsrc (he₁.trans he₂.symm)
    · intro j hj
      simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_univ, true_and] at hj
      refine ⟨(strictPairsEquiv N).symm ⟨(j, i), Finset.mem_filter.mpr ⟨Finset.mem_univ _, hj⟩⟩, ?_, ?_⟩
      · simp [completeGraph]
      · simp [completeGraph]
    · intro e he
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at he
      have hlt : (completeGraph N).src e < i := by rw [← he]; exact completeGraph_src_lt_dst e
      rw [dif_pos hlt.ne']
      congr 2
      apply (strictPairsEquiv N).injective
      apply Subtype.ext
      simp only [Equiv.apply_symm_apply, mkStrictPair, dif_neg (not_lt.mpr hlt.le)]
      exact Prod.ext rfl he
  rw [h1, h2]
  have hdisj : Disjoint (Finset.univ.filter fun j : Fin N => i < j)
      (Finset.univ.filter fun j : Fin N => j < i) := by
    rw [Finset.disjoint_filter]; intro j _ h1 h2; exact lt_asymm h1 h2
  have hunion : Finset.univ.filter (fun j : Fin N => i < j) ∪
      Finset.univ.filter (fun j : Fin N => j < i) =
      Finset.univ.filter (fun j : Fin N => i ≠ j) := by
    ext j
    simp only [Finset.mem_union, Finset.mem_filter, Finset.mem_univ, true_and]
    exact ne_iff_lt_or_gt.symm
  rw [← Finset.sum_union hdisj, hunion, Finset.sum_filter]
  refine Finset.sum_congr rfl fun j _ => ?_
  by_cases h : i ≠ j <;> simp [h]

lemma siteField_completeGraph_uniform {D N : ℕ} (k₀ : ℝ) (x : Fin N → Fin D → ℝ) (i : Fin N) :
    siteField (completeGraph N) (fun _ => k₀) x i = k₀ • ((∑ j : Fin N, x j) - x i) := by
  rw [siteField_completeGraph]
  ext a
  simp only [Pi.smul_apply, Pi.sub_apply, Finset.sum_apply, smul_eq_mul]
  have hsub : (∑ j : Fin N, if i ≠ j then k₀ * x j a else 0) =
      k₀ * ((∑ j : Fin N, x j a) - x i a) := by
    have h1 : (∑ j : Fin N, if i ≠ j then k₀ * x j a else 0) + k₀ * x i a =
        ∑ j : Fin N, k₀ * x j a := by
      have hite : ∀ j : Fin N, k₀ * x j a =
          (if i ≠ j then k₀ * x j a else 0) + (if i = j then k₀ * x j a else 0) := by
        intro j; by_cases h : i = j <;> simp [h]
      conv_rhs => rw [Finset.sum_congr rfl fun j _ => hite j, Finset.sum_add_distrib]
      simp [Finset.sum_ite_eq]
    rw [← Finset.mul_sum] at h1
    linarith
  have hrew : (∑ j : Fin N, (if _ : i ≠ j then k₀ • x j else (0 : Fin D → ℝ)) a) =
      ∑ j : Fin N, if i ≠ j then k₀ * x j a else 0 :=
    Finset.sum_congr rfl fun j _ => by by_cases h : i ≠ j <;> simp [h]
  rw [hrew]; exact hsub

lemma siteField_completeGraph_perm {D N : ℕ} (σ : Equiv.Perm (Fin N))
    (k : Fin (strictPairs N).card → ℝ) (x : Fin N → Fin D → ℝ) (i : Fin N) :
    siteField (completeGraph N) (k ∘ edgePerm N σ) (x ∘ σ) i =
      siteField (completeGraph N) k x (σ i) := by
  rw [siteField_completeGraph, siteField_completeGraph]
  ext a
  simp only [Finset.sum_apply, Function.comp_apply]
  refine Fintype.sum_equiv σ _ _ fun j => ?_
  by_cases h : i ≠ j
  · have hσ : σ i ≠ σ j := σ.injective.ne h
    rw [dif_pos h, dif_pos hσ]
    simp only [Pi.smul_apply, smul_eq_mul]
    congr 2
    apply (strictPairsEquiv N).injective
    apply Subtype.ext
    unfold edgePerm mkStrictPair completeGraph
    simp only [Equiv.coe_fn_mk, Equiv.apply_symm_apply]
    by_cases hij : i < j
    · rw [dif_pos hij]
    · rw [dif_neg hij]
      by_cases hσij : σ i < σ j
      · have hnot : ¬ (σ j < σ i) := not_lt.mpr hσij.le
        simp [hσij, hnot]
      · have hji : σ j < σ i := lt_of_le_of_ne (not_lt.mp hσij) hσ.symm
        simp [hσij, hji]
  · have hσ : ¬ (σ i ≠ σ j) := fun hc => h (σ.injective.ne_iff.mp hc)
    rw [dif_neg h, dif_neg hσ]

lemma dot_eq_dotProduct {D : ℕ} (u v : Fin D → ℝ) : dot u v = dotProduct u v := rfl

lemma mkStrictPair_comm {N : ℕ} (a b : Fin N) (hab : a ≠ b) :
    mkStrictPair a b hab = mkStrictPair b a hab.symm := by
  apply Subtype.ext; unfold mkStrictPair
  rcases lt_or_gt_of_ne hab with hlt | hgt
  · simp [hlt, not_lt.mpr hlt.le]
  · simp [hgt, not_lt.mpr hgt.le]

lemma nematicCov_mulVec_eq {D N : ℕ} (z : Fin N → Fin D → ℝ) (w : Fin D → ℝ) (a : Fin D) :
    (nematicCov z *ᵥ w) a = (1 / (N : ℝ)) * ∑ j : Fin N, dotProduct w (z j) * z j a := by
  unfold nematicCov Matrix.mulVec dotProduct
  simp_rw [div_eq_mul_inv, Finset.sum_mul, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  refine Finset.sum_congr rfl fun b _ => by ring

lemma gramDensity_transpose_p4 {D N : ℕ} (z : Fin N → Fin D → ℝ) :
    (gramDensity z)ᵀ = gramDensity z := by
  ext i j
  unfold gramDensity gramMatrix dot
  simp only [Matrix.transpose_apply, Matrix.smul_apply, Matrix.of_apply, smul_eq_mul]
  congr 1
  exact Finset.sum_congr rfl fun a _ => mul_comm _ _

lemma trace_sq_eq_frobSq_p4 {N : ℕ} {A : Matrix (Fin N) (Fin N) ℝ} (hA : Aᵀ = A) :
    Matrix.trace (A * A) = frobSq A := by
  unfold Matrix.trace Matrix.diag frobSq
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Matrix.mul_apply]
  refine Finset.sum_congr rfl fun j _ => ?_
  have hji : A j i = A i j := by simpa [Matrix.transpose_apply] using congrFun (congrFun hA i) j
  rw [hji, sq]

lemma gramMatrix_perm_frobSq {D N : ℕ} (σ : Equiv.Perm (Fin N)) (x : Fin N → Fin D → ℝ) :
    frobSq (gramMatrix (x ∘ σ)) = frobSq (gramMatrix x) := by
  unfold frobSq gramMatrix
  simp only [Matrix.of_apply, Function.comp_apply]
  exact Fintype.sum_equiv σ _ _ fun i => Fintype.sum_equiv σ _ _ fun j => rfl

lemma gramMatrix_perm_trace {D N : ℕ} (σ : Equiv.Perm (Fin N)) (x : Fin N → Fin D → ℝ) :
    Matrix.trace (gramMatrix (x ∘ σ)) = Matrix.trace (gramMatrix x) := by
  unfold Matrix.trace Matrix.diag gramMatrix
  simp only [Matrix.of_apply, Function.comp_apply]
  exact Fintype.sum_equiv σ _ _ fun i => rfl

lemma participationRatio_perm {D N : ℕ} (σ : Equiv.Perm (Fin N)) (x : Fin N → Fin D → ℝ) :
    participationRatio (gramMatrix (x ∘ σ)) = participationRatio (gramMatrix x) := by
  unfold participationRatio
  rw [gramMatrix_perm_trace, gramMatrix_perm_frobSq]

lemma nematicCov_perm {D N : ℕ} (σ : Equiv.Perm (Fin N)) (x : Fin N → Fin D → ℝ) :
    nematicCov (x ∘ σ) = nematicCov x := by
  ext a b
  unfold nematicCov
  simp only [Function.comp_apply]
  congr 1
  exact Fintype.sum_equiv σ _ _ fun i => rfl

lemma spectralRepulsionField_perm {D N : ℕ} (σ : Equiv.Perm (Fin N)) (T_spec : ℝ)
    (x : Fin N → Fin D → ℝ) (i : Fin N) :
    spectralRepulsionField T_spec (x ∘ σ) i = spectralRepulsionField T_spec x (σ i) := by
  unfold spectralRepulsionField
  rw [participationRatio_perm, nematicCov_perm]
  rfl

lemma specFreeField_completeGraph_perm {D N : ℕ} (σ : Equiv.Perm (Fin N)) (T_spec : ℝ)
    (h : Fin N → Fin D → ℝ) (x : Fin N → Fin D → ℝ) (k : Fin (strictPairs N).card → ℝ) (i : Fin N) :
    specFreeField (completeGraph N) T_spec (h ∘ σ) (x ∘ σ) (k ∘ edgePerm N σ) i =
      specFreeField (completeGraph N) T_spec h x k (σ i) := by
  unfold specFreeField effField
  rw [siteField_completeGraph_perm, spectralRepulsionField_perm]
  rfl

lemma s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (r : ℝ) (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ)
    (hx : ∀ i, vecNormSq (x i) = 1) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) :
    s2NetworkFreeCap P g r h x hx k = sdNetworkFreeCap P g r h x k := by
  have hinner : ∀ u v : Fin 3 → ℝ, ⟪spinQuat u, spinQuat v⟫ = dotProduct u v := by
    intro u v
    rw [Quaternion.inner_def]
    unfold spinQuat dotProduct
    rw [Fin.sum_univ_three]
    simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
      Quaternion.imK_star]
    ring
  have hsu2 :
      SpineSU2.su2Energy (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) =
        -2 * ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
    unfold spinSU2State
    rw [su2Energy_ofQuat]
    unfold quatEnergy Kr bondCoupling
    simp only [NNReal.coe_one, one_smul, one_mul, NNReal.coe_sum, hinner]
    rw [mul_neg, show -(2 : ℝ) * _ = -(2 * _) by ring, neg_inj, Finset.mul_sum]
    have hterm : ∀ (e : Fin m) (i j : Fin n),
        ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ) *
          dotProduct (x i) (x j) =
        if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0 := by
      intro e i j
      by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = j <;>
        simp [h1, h2, Real.coe_toNNReal (k e) (hk e)]
    have hsum : ∑ i : Fin n, ∑ j : Fin n,
          (∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ)) *
            dotProduct (x i) (x j) =
        ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
      simp_rw [Finset.sum_mul, hterm]
      calc
        ∑ i : Fin n, ∑ j : Fin n, ∑ e : Fin m,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0)
          = ∑ i : Fin n, ∑ e : Fin m, ∑ j : Fin n,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
              Finset.sum_congr rfl fun _ _ => Finset.sum_comm
        _ = ∑ e : Fin m, ∑ i : Fin n, ∑ j : Fin n,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
              Finset.sum_comm
        _ = ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
              refine Finset.sum_congr rfl fun e _ => ?_
              simp [Finset.sum_ite_eq]
    rw [← Finset.mul_sum, hsum]
  unfold s2NetworkFreeCap sdNetworkFreeCap
  rw [hsu2]
  ring

private lemma r0Profile_costSlopeExt_continuousOn_p4 {r : ℝ} (hr : 0 < r) :
    ContinuousOn (profileCostSlopeExt r0Profile r) (Set.Ici (0 : ℝ)) := by
  have hR0_div : Tendsto (fun s : ℝ => R0 s / s) (𝓝[>] 0) (nhds (1 / 2 : ℝ)) := by
    have hlo : Tendsto (fun s : ℝ => (1 - R0 s ^ 2) / 2) (𝓝[>] 0) (nhds (1 / 2 : ℝ)) := by
      have hc : Continuous (fun s : ℝ => (1 - R0 s ^ 2) / 2) :=
        ((continuous_const.sub (Bessel.continuous_R0.pow 2)).div_const 2)
      have h0 := (hc.continuousAt (x := (0 : ℝ))).tendsto.mono_left
        (nhdsWithin_le_nhds (s := Set.Ioi (0 : ℝ)))
      simpa [Foundation.Rung0.R0_zero] using h0
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo tendsto_const_nhds ?_ ?_
    · filter_upwards [self_mem_nhdsWithin] with s hs
      have hsc := Foundation.Bessel.scha_sharp s hs
      rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 2) hs]; linarith
    · filter_upwards [self_mem_nhdsWithin] with s hs
      have hlt := SettledLattice.R0_lt_half hs
      rw [div_le_div_iff₀ hs (by norm_num : (0 : ℝ) < 2)]; linarith
  have hslope_lim : Tendsto (profileCostSlopeExt r0Profile r) (𝓝[>] 0) (nhds (4 / r)) := by
    have hinv : Tendsto (fun s : ℝ => (2 / r) / (R0 s / s)) (𝓝[>] 0) (nhds ((2 / r) / (1 / 2 : ℝ))) :=
      tendsto_const_nhds.div hR0_div (by norm_num)
    have hval : (2 / r) / (1 / 2 : ℝ) = 4 / r := by field_simp [hr.ne']; ring
    rw [hval] at hinv
    refine hinv.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with s hs
    have hs_pos : 0 < s := hs
    have hRne : R0 s ≠ 0 := (div_pos (I1_pos s hs_pos) (I0_pos s)).ne'
    unfold profileCostSlopeExt profileCostSlope r0Profile
    rw [if_neg hs_pos.ne']
    field_simp [hr.ne', hs_pos.ne', hRne]
  intro x hx
  rcases eq_or_lt_of_le (show (0 : ℝ) ≤ x from hx) with rfl | hpos
  · rw [ContinuousWithinAt, profileCostSlopeExt, if_pos rfl]
    have hsplit : 𝓝[Set.Ici (0 : ℝ)] (0 : ℝ) = 𝓝[>] (0 : ℝ) ⊔ pure (0 : ℝ) := by
      have : Set.Ici (0 : ℝ) = Set.Ioi (0 : ℝ) ∪ {(0 : ℝ)} := by ext y; simp [le_iff_lt_or_eq, eq_comm]
      rw [this, nhdsWithin_union, nhdsWithin_singleton]
    rw [hsplit, tendsto_sup]
    refine ⟨hslope_lim, ?_⟩
    rw [tendsto_pure_left]; intro s hs; rw [profileCostSlopeExt, if_pos rfl]; exact mem_of_mem_nhds hs
  · have hcont : ContinuousAt (fun s => 2 * s / (r * R0 s)) x :=
      (continuousAt_id.const_mul 2).div (Bessel.continuous_R0.continuousAt.const_mul r)
        (mul_ne_zero hr.ne' (div_pos (I1_pos x hpos) (I0_pos x)).ne')
    have hev : profileCostSlopeExt r0Profile r =ᶠ[𝓝 x] fun s => 2 * s / (r * R0 s) := by
      filter_upwards [Ioi_mem_nhds hpos] with s hs
      have hs_pos : 0 < s := hs
      simp [profileCostSlopeExt, profileCostSlope, r0Profile, hs_pos.ne']
    exact (hcont.congr hev.symm).continuousWithinAt

private lemma profileCost0_r0_ge_linear {r k : ℝ} (hr : 0 < r) (hk : 0 ≤ k) :
    (4 / r) * k ≤ profileCost0 r0Profile r k := by
  have hcont := r0Profile_costSlopeExt_continuousOn_p4 hr
  have hint : IntervalIntegrable (profileCostSlopeExt r0Profile r) MeasureTheory.volume 0 k :=
    (hcont.mono (by rw [Set.uIcc_of_le hk]; exact Set.Icc_subset_Ici_self)).intervalIntegrable
  have hge : ∀ u ∈ Set.Icc (0 : ℝ) k, 4 / r ≤ profileCostSlopeExt r0Profile r u := by
    intro u hu
    rcases eq_or_lt_of_le hu.1 with rfl | hupos
    · simp [profileCostSlopeExt]
    · unfold profileCostSlopeExt profileCostSlope r0Profile
      rw [if_neg hupos.ne']
      have hRpos : 0 < R0 u := div_pos (I1_pos u hupos) (I0_pos u)
      have hRlt : R0 u < u / 2 := SettledLattice.R0_lt_half hupos
      rw [div_le_div_iff₀ hr (mul_pos hr hRpos)]
      nlinarith
  have hmono := intervalIntegral.integral_mono_on hk intervalIntegrable_const hint hge
  rw [intervalIntegral.integral_const, smul_eq_mul, sub_zero] at hmono
  unfold profileCost0
  linarith

private lemma hasDerivAt_mul_of_zero {f g : ℝ → ℝ} {f' : ℝ}
    (hf0 : f 0 = 0) (hf : HasDerivAt f f' 0) (hg : ContinuousAt g 0) :
    HasDerivAt (fun ε => f ε * g ε) (f' * g 0) 0 := by
  rw [hasDerivAt_iff_tendsto_slope_zero] at hf ⊢
  have hmul := hf.mul (hg.tendsto.mono_left nhdsWithin_le_nhds)
  refine hmul.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with ε _
  simp only [hf0, zero_add, zero_mul, sub_zero, smul_eq_mul, mul_assoc]

private lemma llgRHS_eq_tangent_sub_cross (γ α : ℝ) {m H : Fin 3 → ℝ} (hm : vecNormSq m = 1) :
    llgRHS γ α m H = α • tangentProjVec m H - γ • cross3 m (tangentProjVec m H) := by
  have hm_sum : m 0 * m 0 + m 1 * m 1 + m 2 * m 2 = 1 := by
    unfold vecNormSq dotProduct at hm; rwa [Fin.sum_univ_three] at hm
  ext a
  unfold llgRHS tangentProjVec cross3 dotProduct
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul, Fin.sum_univ_three]
  fin_cases a
  · simp; linear_combination α * H 0 * hm_sum
  · simp; linear_combination α * H 1 * hm_sum
  · simp; linear_combination α * H 2 * hm_sum

private lemma llgRHS_hasDerivAt_at_stationary (γ α : ℝ)
    (m H : ℝ → Fin 3 → ℝ) (L : Fin 3 → ℝ)
    (hm_unit : ∀ ε, vecNormSq (m ε) = 1)
    (hm_cont : ∀ a : Fin 3, ContinuousAt (fun ε => m ε a) 0)
    (hG0 : tangentProjVec (m 0) (H 0) = 0)
    (hG_d : ∀ a : Fin 3, HasDerivAt (fun ε => tangentProjVec (m ε) (H ε) a) (L a) 0) :
    ∀ a : Fin 3, HasDerivAt (fun ε => llgRHS γ α (m ε) (H ε) a)
      ((α • L - γ • cross3 (m 0) L) a) 0 := by
  set G : ℝ → Fin 3 → ℝ := fun ε => tangentProjVec (m ε) (H ε)
  have hG0a : ∀ a : Fin 3, G 0 a = 0 := fun a => by simpa [G] using congr_fun hG0 a
  have hcross_d : ∀ a : Fin 3, HasDerivAt (fun ε => cross3 (m ε) (G ε) a) (cross3 (m 0) L a) 0 := by
    intro a
    fin_cases a
    · have h1 := hasDerivAt_mul_of_zero (hG0a 2) (hG_d 2) (hm_cont 1)
      have h2 := hasDerivAt_mul_of_zero (hG0a 1) (hG_d 1) (hm_cont 2)
      have hsub := h1.fun_sub h2
      refine hsub.congr_of_eventuallyEq (Filter.Eventually.of_forall fun ε => ?_) |>.congr_deriv ?_
      · simp [G, cross3, mul_comm]
      · simp [cross3]; ring
    · have h1 := hasDerivAt_mul_of_zero (hG0a 0) (hG_d 0) (hm_cont 2)
      have h2 := hasDerivAt_mul_of_zero (hG0a 2) (hG_d 2) (hm_cont 0)
      have hsub := h1.fun_sub h2
      refine hsub.congr_of_eventuallyEq (Filter.Eventually.of_forall fun ε => ?_) |>.congr_deriv ?_
      · simp [G, cross3, mul_comm]
      · simp [cross3]; ring
    · have h1 := hasDerivAt_mul_of_zero (hG0a 1) (hG_d 1) (hm_cont 0)
      have h2 := hasDerivAt_mul_of_zero (hG0a 0) (hG_d 0) (hm_cont 1)
      have hsub := h1.fun_sub h2
      refine hsub.congr_of_eventuallyEq (Filter.Eventually.of_forall fun ε => ?_) |>.congr_deriv ?_
      · simp [G, cross3, mul_comm]
      · simp [cross3]; ring
  intro a
  have hrew : (fun ε => llgRHS γ α (m ε) (H ε) a) =
      fun ε => α * G ε a - γ * cross3 (m ε) (G ε) a := by
    funext ε
    rw [llgRHS_eq_tangent_sub_cross γ α (hm_unit ε)]
    simp [G]
  rw [hrew]
  exact ((hG_d a).const_mul α).fun_sub ((hcross_d a).const_mul γ)

/-- Exact first derivative of `s2SpectralFreeCap` along any smooth unit-sphere curve `x(ε)` at fixed
nonnegative bonds `k ≥ 0` and zero external field `h = 0`. -/
private lemma s2SpectralFreeCap_hasDerivAt_curve {N m : ℕ} (hN : 0 < N)
    (g : BondGraph N m) (r T_spec : ℝ) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e)
    (x x' : ℝ → Fin N → Fin 3 → ℝ)
    (hx_unit : ∀ ε i, vecNormSq (x ε i) = 1)
    (hx_d : ∀ ε i a, HasDerivAt (fun s => x s i a) (x' ε i a) ε) (ε : ℝ) :
    HasDerivAt
      (fun s => s2SpectralFreeCap r0Profile g r T_spec 0 (x s) (hx_unit s) k)
      (∑ i : Fin N, dotProduct (tangentProjVec (x ε i) (specFreeField g T_spec 0 (x ε) k i)) (x' ε i))
      ε := by
  have hdot_d : ∀ i j : Fin N,
      HasDerivAt (fun s => dotProduct (x s i) (x s j))
        (dotProduct (x' ε i) (x ε j) + dotProduct (x ε i) (x' ε j)) ε := by
    intro i j
    have hcoord : ∀ a : Fin 3, HasDerivAt (fun s => x s i a * x s j a)
        (x' ε i a * x ε j a + x ε i a * x' ε j a) ε := fun a =>
      (hx_d ε i a).fun_mul (hx_d ε j a)
    have hs := HasDerivAt.fun_sum (u := Finset.univ) fun a _ => hcoord a
    refine hs.congr_deriv ?_
    unfold dotProduct; rw [Finset.sum_add_distrib]
  have horth : ∀ i : Fin N, dotProduct (x ε i) (x' ε i) = 0 := by
    intro i
    have h1 := hdot_d i i
    have hconst : (fun s => dotProduct (x s i) (x s i)) = fun _ => (1 : ℝ) :=
      funext fun s => hx_unit s i
    rw [hconst] at h1
    have h0 := h1.unique (hasDerivAt_const ε (1 : ℝ))
    rw [dotProduct_comm (x' ε i) (x ε i)] at h0
    linarith
  have hbond_d : HasDerivAt (fun s => ∑ e : Fin m, k e * dotProduct (x s (g.src e)) (x s (g.dst e)))
      (∑ i : Fin N, dotProduct (siteField g k (x ε) i) (x' ε i)) ε := by
    have hraw : HasDerivAt (fun s => ∑ e : Fin m, k e * dotProduct (x s (g.src e)) (x s (g.dst e)))
        (∑ e : Fin m, k e * (dotProduct (x' ε (g.src e)) (x ε (g.dst e)) +
          dotProduct (x ε (g.src e)) (x' ε (g.dst e)))) ε :=
      HasDerivAt.fun_sum fun e _ => (hdot_d (g.src e) (g.dst e)).const_mul (k e)
    refine hraw.congr_deriv ?_
    unfold siteField
    have hpt : ∀ i : Fin N,
        dotProduct (∑ e : Fin m, ((if g.src e = i then k e else 0) • x ε (g.dst e) +
          (if g.dst e = i then k e else 0) • x ε (g.src e))) (x' ε i) =
        ∑ e : Fin m, ((if g.src e = i then k e * dotProduct (x' ε i) (x ε (g.dst e)) else 0) +
          (if g.dst e = i then k e * dotProduct (x ε (g.src e)) (x' ε i) else 0)) := by
      intro i
      rw [sum_dotProduct]
      refine Finset.sum_congr rfl fun e _ => ?_
      rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul,
        dotProduct_comm (x ε (g.dst e)) (x' ε i)]
      split_ifs <;> ring
    simp_rw [hpt]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun e _ => ?_
    rw [Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.sum_ite_eq]
    simp [mul_add]
  have hfrob_pos : ∀ s, 0 < frobSq (gramMatrix (x s)) := by
    intro s
    unfold frobSq gramMatrix
    have h0 : Fin N := ⟨0, hN⟩
    have hdiag : (1 : ℝ) ≤ ∑ j : Fin N, (dotProduct (x s h0) (x s j)) ^ 2 := by
      have h1 : (dotProduct (x s h0) (x s h0)) ^ 2 = 1 := by
        have := hx_unit s h0; unfold vecNormSq at this; rw [this]; norm_num
      calc (1 : ℝ) = (dotProduct (x s h0) (x s h0)) ^ 2 := h1.symm
        _ ≤ ∑ j : Fin N, (dotProduct (x s h0) (x s j)) ^ 2 :=
          Finset.single_le_sum (f := fun j => (dotProduct (x s h0) (x s j)) ^ 2)
            (fun j _ => sq_nonneg _) (Finset.mem_univ h0)
    have htot : (1 : ℝ) ≤ ∑ i : Fin N, ∑ j : Fin N, (dotProduct (x s i) (x s j)) ^ 2 :=
      le_trans hdiag (Finset.single_le_sum (f := fun i => ∑ j : Fin N, (dotProduct (x s i) (x s j)) ^ 2)
        (fun i _ => Finset.sum_nonneg fun j _ => sq_nonneg _) (Finset.mem_univ h0))
    simpa [Matrix.of_apply, dot_eq_dotProduct] using lt_of_lt_of_le zero_lt_one htot
  have hfrob_d : HasDerivAt (fun s => frobSq (gramMatrix (x s)))
      (4 * ∑ i : Fin N, ∑ j : Fin N, dotProduct (x ε i) (x ε j) * dotProduct (x' ε i) (x ε j)) ε := by
    have hraw : HasDerivAt (fun s => ∑ i : Fin N, ∑ j : Fin N, (dotProduct (x s i) (x s j)) ^ 2)
        (∑ i : Fin N, ∑ j : Fin N,
          2 * dotProduct (x ε i) (x ε j) *
            (dotProduct (x' ε i) (x ε j) + dotProduct (x ε i) (x' ε j))) ε :=
      HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ => by
        simpa using (hdot_d i j).fun_pow 2
    have hraw' : HasDerivAt (fun s => frobSq (gramMatrix (x s)))
        (∑ i : Fin N, ∑ j : Fin N,
          2 * dotProduct (x ε i) (x ε j) *
            (dotProduct (x' ε i) (x ε j) + dotProduct (x ε i) (x' ε j))) ε := by
      simpa [frobSq, gramMatrix, Matrix.of_apply, dot_eq_dotProduct] using hraw
    refine hraw'.congr_deriv ?_
    have hsplit : (∑ i : Fin N, ∑ j : Fin N,
        2 * dotProduct (x ε i) (x ε j) *
          (dotProduct (x' ε i) (x ε j) + dotProduct (x ε i) (x' ε j))) =
        (∑ i : Fin N, ∑ j : Fin N, 2 * dotProduct (x ε i) (x ε j) * dotProduct (x' ε i) (x ε j)) +
        (∑ i : Fin N, ∑ j : Fin N, 2 * dotProduct (x ε i) (x ε j) * dotProduct (x ε i) (x' ε j)) := by
      simp_rw [mul_add, Finset.sum_add_distrib]
    have hswap : (∑ i : Fin N, ∑ j : Fin N,
        2 * dotProduct (x ε i) (x ε j) * dotProduct (x ε i) (x' ε j)) =
        ∑ i : Fin N, ∑ j : Fin N, 2 * dotProduct (x ε i) (x ε j) * dotProduct (x' ε i) (x ε j) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [dotProduct_comm (x ε j) (x ε i), dotProduct_comm (x ε j) (x' ε i)]
    rw [hsplit, hswap]
    have h2 : ∀ a : ℝ, a + a = 2 * a := fun a => by ring
    rw [h2, show (4 : ℝ) * _ = 2 * (2 * _) by ring]
    congr 1
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => by ring
  have hlog_eq : ∀ s, Real.log (participationRatio (gramMatrix (x s))) =
      Real.log ((N : ℝ) ^ 2) - Real.log (frobSq (gramMatrix (x s))) := by
    intro s
    unfold participationRatio
    have htr : Matrix.trace (gramMatrix (x s)) = (N : ℝ) := by
      unfold Matrix.trace Matrix.diag gramMatrix
      have h1 : ∀ i : Fin N, dotProduct (x s i) (x s i) = 1 := fun i => hx_unit s i
      simp only [Matrix.of_apply, dot_eq_dotProduct, h1, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul, mul_one]
    rw [htr, Real.log_div (pow_ne_zero 2 (Nat.cast_ne_zero.mpr hN.ne')) (hfrob_pos s).ne']
  have hspec_d : HasDerivAt (fun s => T_spec * Real.log (participationRatio (gramMatrix (x s))))
      (∑ i : Fin N, dotProduct (spectralRepulsionField T_spec (x ε) i) (x' ε i)) ε := by
    have h1 := ((hasDerivAt_const ε (Real.log ((N : ℝ) ^ 2))).fun_sub
      (hfrob_d.log (hfrob_pos ε).ne')).const_mul T_spec
    have hfn : (fun s => T_spec * (Real.log ((N : ℝ) ^ 2) - Real.log (frobSq (gramMatrix (x s))))) =
        fun s => T_spec * Real.log (participationRatio (gramMatrix (x s))) :=
      funext fun s => by rw [hlog_eq s]
    rw [hfn] at h1
    refine h1.congr_deriv ?_
    have hNne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN.ne'
    have hPR : participationRatio (gramMatrix (x ε)) = (N : ℝ) ^ 2 / frobSq (gramMatrix (x ε)) := by
      unfold participationRatio
      have htr : Matrix.trace (gramMatrix (x ε)) = (N : ℝ) := by
        unfold Matrix.trace Matrix.diag gramMatrix
        have h1 : ∀ i : Fin N, dotProduct (x ε i) (x ε i) = 1 := fun i => hx_unit ε i
        simp only [Matrix.of_apply, dot_eq_dotProduct, h1, Finset.sum_const, Finset.card_univ,
          Fintype.card_fin, nsmul_eq_mul, mul_one]
      rw [htr]
    have hnem : ∀ i : Fin N, dotProduct (nematicCov (x ε) *ᵥ x ε i) (x' ε i) =
        (1 / (N : ℝ)) * ∑ j : Fin N, dotProduct (x ε i) (x ε j) * dotProduct (x' ε i) (x ε j) := by
      intro i
      change (∑ a : Fin 3, (nematicCov (x ε) *ᵥ x ε i) a * x' ε i a) = _
      simp_rw [nematicCov_mulVec_eq, mul_assoc, ← Finset.mul_sum]
      congr 1
      simp_rw [Finset.sum_mul]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => ?_
      change (∑ a : Fin 3, dotProduct (x ε i) (x ε j) * x ε j a * x' ε i a) =
        dotProduct (x ε i) (x ε j) * ∑ a : Fin 3, x' ε i a * x ε j a
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => by ring
    have hrhs : (∑ i : Fin N, dotProduct (spectralRepulsionField T_spec (x ε) i) (x' ε i)) =
        -(4 * T_spec / frobSq (gramMatrix (x ε))) *
          ∑ i : Fin N, ∑ j : Fin N, dotProduct (x ε i) (x ε j) * dotProduct (x' ε i) (x ε j) := by
      unfold spectralRepulsionField
      simp only [smul_dotProduct, smul_eq_mul, hnem, hPR]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      have hfne : frobSq (gramMatrix (x ε)) ≠ 0 := (hfrob_pos ε).ne'
      field_simp [hNne, hfne]
    rw [hrhs]
    have hfne : frobSq (gramMatrix (x ε)) ≠ 0 := (hfrob_pos ε).ne'
    field_simp [hfne]; ring
  have htot_eq : (fun s => s2SpectralFreeCap r0Profile g r T_spec 0 (x s) (hx_unit s) k) =
      fun s => (∑ e : Fin m, k e * dotProduct (x s (g.src e)) (x s (g.dst e))) -
        (∑ e : Fin m, profileCost0 r0Profile r (k e)) +
        T_spec * Real.log (participationRatio (gramMatrix (x s))) := by
    funext s
    unfold s2SpectralFreeCap
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile g r 0 (x s) (hx_unit s) k hk]
    unfold sdNetworkFreeCap
    simp
  rw [htot_eq]
  have hcomb := (hbond_d.fun_sub (hasDerivAt_const ε (∑ e : Fin m, profileCost0 r0Profile r (k e)))).fun_add hspec_d
  refine hcomb.congr_deriv ?_
  rw [sub_zero, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  unfold specFreeField effField tangentProjVec
  rw [Pi.zero_apply, add_zero, sub_dotProduct, smul_dotProduct, smul_eq_mul, horth i, mul_zero,
    sub_zero, add_dotProduct]

/-- Master second-derivative lemma at any stationary unit-sphere configuration `x(0)`:
given exact first derivatives `L i` of the tangent field `tangentProjVec (x ε i) (specFreeField ... i)`
at `ε = 0`, proves `F'(0) = 0` and `F''(0) = ∑ i, ⟨L i, x'(0) i⟩` cleanly via `hasDerivAt_mul_of_zero`. -/
private lemma s2SpectralFreeCap_second_deriv_at_stationary {N m : ℕ} (hN : 0 < N)
    (g : BondGraph N m) (r T_spec : ℝ) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e)
    (x x' : ℝ → Fin N → Fin 3 → ℝ) (L : Fin N → Fin 3 → ℝ)
    (hx_unit : ∀ ε i, vecNormSq (x ε i) = 1)
    (hx_d : ∀ ε i a, HasDerivAt (fun s => x s i a) (x' ε i a) ε)
    (hx'_cont : ∀ i a, ContinuousAt (fun ε => x' ε i a) 0)
    (hstat : ∀ i, tangentProjVec (x 0 i) (specFreeField g T_spec 0 (x 0) k i) = 0)
    (hL : ∀ i a, HasDerivAt (fun ε => tangentProjVec (x ε i) (specFreeField g T_spec 0 (x ε) k i) a) (L i a) 0) :
    HasDerivAt (fun ε => s2SpectralFreeCap r0Profile g r T_spec 0 (x ε) (hx_unit ε) k) 0 0 ∧
    HasDerivAt
      (deriv fun ε => s2SpectralFreeCap r0Profile g r T_spec 0 (x ε) (hx_unit ε) k)
      (∑ i : Fin N, dotProduct (L i) (x' 0 i)) 0 := by
  have hd_all : ∀ ε, HasDerivAt
      (fun s => s2SpectralFreeCap r0Profile g r T_spec 0 (x s) (hx_unit s) k)
      (∑ i : Fin N, dotProduct (tangentProjVec (x ε i) (specFreeField g T_spec 0 (x ε) k i)) (x' ε i))
      ε := fun ε => s2SpectralFreeCap_hasDerivAt_curve hN g r T_spec k hk x x' hx_unit hx_d ε
  have hd0 : HasDerivAt (fun ε => s2SpectralFreeCap r0Profile g r T_spec 0 (x ε) (hx_unit ε) k) 0 0 := by
    refine (hd_all 0).congr_deriv ?_
    simp [hstat]
  have hderiv_eq : (deriv fun ε => s2SpectralFreeCap r0Profile g r T_spec 0 (x ε) (hx_unit ε) k) =
      fun ε => ∑ i : Fin N, ∑ a : Fin 3,
        tangentProjVec (x ε i) (specFreeField g T_spec 0 (x ε) k i) a * x' ε i a := by
    funext ε
    exact (hd_all ε).deriv
  refine ⟨hd0, ?_⟩
  rw [hderiv_eq]
  refine HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun a _ => ?_
  have h0 : tangentProjVec (x 0 i) (specFreeField g T_spec 0 (x 0) k i) a = 0 := by
    simpa using congr_fun (hstat i) a
  exact hasDerivAt_mul_of_zero h0 (hL i a) (hx'_cont i a)

/-- Smooth rational unit-sphere curve `x(ε) = (u + ε v) / √(1 + ε² ‖v‖²)` for `‖u‖ = 1, v ⊥ u`. -/
def sphCurve (u v : Fin 3 → ℝ) (ε : ℝ) : Fin 3 → ℝ :=
  (1 / Real.sqrt (1 + ε ^ 2 * vecNormSq v)) • (u + ε • v)

/-- Exact velocity `d/dε sphCurve u v ε` for all `ε : ℝ`. -/
def sphCurveDeriv (u v : Fin 3 → ℝ) (ε : ℝ) : Fin 3 → ℝ :=
  let s := 1 + ε ^ 2 * vecNormSq v
  let invSqrt := 1 / Real.sqrt s
  (-(ε * vecNormSq v) / (s * Real.sqrt s)) • (u + ε • v) + invSqrt • v

lemma sphCurve_denom_pos (v : Fin 3 → ℝ) (ε : ℝ) : 0 < 1 + ε ^ 2 * vecNormSq v := by
  have hnn : 0 ≤ vecNormSq v := by unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
  nlinarith [sq_nonneg ε]

lemma sphCurve_unit {u v : Fin 3 → ℝ} (hu : vecNormSq u = 1) (hvu : dotProduct v u = 0) (ε : ℝ) :
    vecNormSq (sphCurve u v ε) = 1 := by
  have hs : 0 < 1 + ε ^ 2 * vecNormSq v := sphCurve_denom_pos v ε
  have hnum : vecNormSq (u + ε • v) = 1 + ε ^ 2 * vecNormSq v := by
    unfold vecNormSq
    rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, dotProduct_comm u v, hvu]
    have huu : dotProduct u u = 1 := hu
    rw [huu]; simp only [smul_eq_mul, mul_zero, add_zero, zero_add]; ring
  unfold sphCurve vecNormSq
  rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
  change (1 / Real.sqrt (1 + ε ^ 2 * vecNormSq v)) *
    ((1 / Real.sqrt (1 + ε ^ 2 * vecNormSq v)) * vecNormSq (u + ε • v)) = 1
  rw [hnum]
  have hsq : Real.sqrt (1 + ε ^ 2 * vecNormSq v) * Real.sqrt (1 + ε ^ 2 * vecNormSq v) =
      1 + ε ^ 2 * vecNormSq v := Real.mul_self_sqrt hs.le
  have hne : Real.sqrt (1 + ε ^ 2 * vecNormSq v) ≠ 0 := (Real.sqrt_pos.mpr hs).ne'
  field_simp [hne]
  linarith [hsq]

lemma sphCurve_zero (u v : Fin 3 → ℝ) : sphCurve u v 0 = u := by
  ext a; simp [sphCurve]

lemma sphCurveDeriv_zero (u v : Fin 3 → ℝ) : sphCurveDeriv u v 0 = v := by
  ext a; simp [sphCurveDeriv]

lemma sphCurve_hasDerivAt (u v : Fin 3 → ℝ) (ε : ℝ) (a : Fin 3) :
    HasDerivAt (fun s => sphCurve u v s a) (sphCurveDeriv u v ε a) ε := by
  have hs_pos : 0 < 1 + ε ^ 2 * vecNormSq v := sphCurve_denom_pos v ε
  have h1 : HasDerivAt (fun s => 1 + s ^ 2 * vecNormSq v) (2 * ε * vecNormSq v) ε := by
    have hsq := ((hasDerivAt_id ε).fun_pow 2).mul_const (vecNormSq v)
    simpa [pow_one] using (hasDerivAt_const ε (1 : ℝ)).fun_add hsq
  have hsqrt : HasDerivAt (fun s => Real.sqrt (1 + s ^ 2 * vecNormSq v))
      ((2 * ε * vecNormSq v) / (2 * Real.sqrt (1 + ε ^ 2 * vecNormSq v))) ε :=
    h1.sqrt hs_pos.ne'
  have hinv : HasDerivAt (fun s => 1 / Real.sqrt (1 + s ^ 2 * vecNormSq v))
      (-(ε * vecNormSq v) / ((1 + ε ^ 2 * vecNormSq v) * Real.sqrt (1 + ε ^ 2 * vecNormSq v))) ε := by
    have h2 := hsqrt.fun_inv (Real.sqrt_pos.mpr hs_pos).ne'
    have hrew : (fun s => (Real.sqrt (1 + s ^ 2 * vecNormSq v))⁻¹) =
        fun s => 1 / Real.sqrt (1 + s ^ 2 * vecNormSq v) := funext fun _ => by rw [one_div]
    rw [hrew] at h2
    refine h2.congr_deriv ?_
    have hsq : Real.sqrt (1 + ε ^ 2 * vecNormSq v) ^ 2 = 1 + ε ^ 2 * vecNormSq v :=
      Real.sq_sqrt hs_pos.le
    have hne : Real.sqrt (1 + ε ^ 2 * vecNormSq v) ≠ 0 := (Real.sqrt_pos.mpr hs_pos).ne'
    rw [hsq]
    field_simp [hs_pos.ne', hne]
  have hlin : HasDerivAt (fun s => u a + s * v a) (v a) ε := by
    simpa using (hasDerivAt_const ε (u a)).fun_add ((hasDerivAt_id ε).mul_const (v a))
  have hprod := hinv.fun_mul hlin
  refine hprod.congr_deriv ?_
  unfold sphCurveDeriv
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]

lemma sphCurveDeriv_continuousAt (u v : Fin 3 → ℝ) (a : Fin 3) :
    ContinuousAt (fun ε => sphCurveDeriv u v ε a) 0 := by
  unfold sphCurveDeriv
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  have hs0 : (1 : ℝ) + (0 : ℝ) ^ 2 * vecNormSq v ≠ 0 := by norm_num
  have hsqrt0 : Real.sqrt ((1 : ℝ) + (0 : ℝ) ^ 2 * vecNormSq v) ≠ 0 := by norm_num
  have hc_s : ContinuousAt (fun ε : ℝ => 1 + ε ^ 2 * vecNormSq v) 0 := by fun_prop
  have hc_sqrt : ContinuousAt (fun ε : ℝ => Real.sqrt (1 + ε ^ 2 * vecNormSq v)) 0 :=
    hc_s.sqrt
  have h1 : ContinuousAt (fun ε : ℝ => -(ε * vecNormSq v) / ((1 + ε ^ 2 * vecNormSq v) *
      Real.sqrt (1 + ε ^ 2 * vecNormSq v)) * (u a + ε * v a)) 0 :=
    ((continuousAt_id.mul continuousAt_const).neg.div (hc_s.mul hc_sqrt)
      (mul_ne_zero hs0 hsqrt0)).mul (continuousAt_const.add (continuousAt_id.mul continuousAt_const))
  have h2 : ContinuousAt (fun ε : ℝ => 1 / Real.sqrt (1 + ε ^ 2 * vecNormSq v) * v a) 0 :=
    (continuousAt_const.div hc_sqrt hsqrt0).mul continuousAt_const
  exact h1.add h2

/-- Helper for linearizing `tangentProjVec (x ε i) (specFreeField ... ε)` at `ε = 0` when `x(0) = u`
and `H(0) = c₀ • u`. -/
private lemma tangentProjVec_hasDerivAt_radial {u v H' : Fin 3 → ℝ} {c₀ : ℝ}
    (x H : ℝ → Fin 3 → ℝ)
    (hu : vecNormSq u = 1) (hvu : dotProduct v u = 0)
    (hx0 : x 0 = u) (hH0 : H 0 = c₀ • u)
    (hxd : ∀ a, HasDerivAt (fun ε => x ε a) (v a) 0)
    (hHd : ∀ a, HasDerivAt (fun ε => H ε a) (H' a) 0) :
    ∀ a : Fin 3, HasDerivAt (fun ε => tangentProjVec (x ε) (H ε) a)
      ((tangentProjVec u H' - c₀ • v) a) 0 := by
  have hdot_d : HasDerivAt (fun ε => dotProduct (x ε) (H ε)) (dotProduct u H') 0 := by
    have hcoord : ∀ b : Fin 3, HasDerivAt (fun ε => x ε b * H ε b) (v b * H 0 b + x 0 b * H' b) 0 :=
      fun b => (hxd b).fun_mul (hHd b)
    refine (HasDerivAt.fun_sum fun b _ => hcoord b).congr_deriv ?_
    rw [hx0, hH0]
    have hv_sum : (∑ b : Fin 3, v b * (c₀ • u) b) = 0 := by
      have : (∑ b : Fin 3, v b * (c₀ • u) b) = c₀ * dotProduct v u := by
        unfold dotProduct; rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun b _ => by simp; ring
      rw [this, hvu, mul_zero]
    rw [Finset.sum_add_distrib, hv_sum, zero_add]; rfl
  have hdot0 : dotProduct (x 0) (H 0) = c₀ := by
    rw [hx0, hH0, dotProduct_smul, smul_eq_mul]
    have : dotProduct u u = 1 := hu
    rw [this, mul_one]
  intro a
  unfold tangentProjVec
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  have hprod := hdot_d.fun_mul (hxd a)
  rw [hdot0, hx0] at hprod
  refine ((hHd a).fun_sub hprod).congr_deriv ?_
  ring

end CompleteSheetInfrastructure

/-! ## Section 1 — Node 1: Exact `S_N` Symmetry No-Go, Planar Trapping & `K_N` Bifurcation Threshold -/

section Node1SymmetryAndBifurcation

private lemma completeGraph_uniform_specFreeField {N : ℕ} (hN : 0 < N)
    (T_spec : ℝ) (h₀ : Fin 3 → ℝ) (u₀ : Fin 3 → ℝ) (hu₀ : vecNormSq u₀ = 1) (k₀ : ℝ) (i : Fin N) :
    specFreeField (completeGraph N) T_spec (fun _ => h₀) (fun _ => u₀) (fun _ => k₀) i =
      (((N : ℝ) - 1) * k₀ - 4 * T_spec / (N : ℝ)) • u₀ + h₀ := by
  unfold specFreeField effField spectralRepulsionField
  rw [siteField_completeGraph_uniform]
  have hsum_u : (∑ _ : Fin N, u₀) - u₀ = ((N : ℝ) - 1) • u₀ := by
    ext a; simp [sub_mul]
  rw [hsum_u, smul_smul]
  have hPR : participationRatio (gramMatrix (fun _ : Fin N => u₀)) = 1 := by
    unfold participationRatio frobSq Matrix.trace Matrix.diag gramMatrix
    have hu1 : dotProduct u₀ u₀ = 1 := hu₀
    simp only [Matrix.of_apply, dot_eq_dotProduct, hu1, one_pow, Finset.sum_const, Finset.card_univ,
      Fintype.card_fin, nsmul_eq_mul, mul_one]
    have hNne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN.ne'
    field_simp [hNne]
  have hnem : nematicCov (fun _ : Fin N => u₀) *ᵥ u₀ = u₀ := by
    ext a
    rw [nematicCov_mulVec_eq]
    have hu1 : dotProduct u₀ u₀ = 1 := hu₀
    simp only [hu1, one_mul, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    have hNne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN.ne'
    field_simp [hNne]
  rw [hPR, hnem]
  ext a
  simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]
  ring

private lemma completeGraph_uniform_linearization {N : ℕ} (hN : 0 < N)
    (T_spec k₀ : ℝ) (u₀ : Fin 3 → ℝ) (hu₀ : vecNormSq u₀ = 1)
    (v : Fin N → Fin 3 → ℝ) (hv_orth : ∀ i, dotProduct (v i) u₀ = 0)
    (hv_zero : ∑ i : Fin N, v i = 0) :
    let x_eps : ℝ → Fin N → Fin 3 → ℝ := fun ε i => sphCurve u₀ (v i) ε
    ∀ i a, HasDerivAt
      (fun ε => tangentProjVec (x_eps ε i)
        (specFreeField (completeGraph N) T_spec 0 (x_eps ε) (fun _ => k₀) i) a)
      (((4 * T_spec / (N : ℝ) - (N : ℝ) * k₀) • v i) a) 0 := by
  intro x_eps i
  have hx0 : ∀ j, x_eps 0 j = u₀ := fun j => sphCurve_zero u₀ (v j)
  have hx_unit : ∀ ε j, vecNormSq (x_eps ε j) = 1 := fun ε j => sphCurve_unit hu₀ (hv_orth j) ε
  have hxd : ∀ j a, HasDerivAt (fun ε => x_eps ε j a) (v j a) 0 := fun j a => by
    have := sphCurve_hasDerivAt u₀ (v j) 0 a
    rwa [sphCurveDeriv_zero] at this
  -- Derivative of siteField at ε = 0: ∑_{j ≠ i} k₀ v_j = -k₀ v_i
  have hbond_d : ∀ a, HasDerivAt
      (fun ε => siteField (completeGraph N) (fun _ => k₀) (x_eps ε) i a)
      ((-k₀ • v i) a) 0 := by
    intro a
    have hrew : (fun ε => siteField (completeGraph N) (fun _ => k₀) (x_eps ε) i a) =
        fun ε => k₀ * ((∑ j : Fin N, x_eps ε j a) - x_eps ε i a) := by
      funext ε; rw [siteField_completeGraph_uniform]; simp [Finset.sum_apply]
    rw [hrew]
    have hsum_d := HasDerivAt.fun_sum (u := Finset.univ) fun j _ => hxd j a
    have hsum_v : ∑ j : Fin N, v j a = 0 := by
      have := congr_fun hv_zero a; simpa [Finset.sum_apply] using this
    rw [hsum_v] at hsum_d
    refine ((hsum_d.fun_sub (hxd i a)).const_mul k₀).congr_deriv ?_
    simp
  -- Derivative of frobSq (gramMatrix (x_eps ε)) at ε = 0 is 0!
  have hfrob_d0 : HasDerivAt (fun ε => frobSq (gramMatrix (x_eps ε))) 0 0 := by
    have hdot_d : ∀ j l, HasDerivAt (fun ε => dotProduct (x_eps ε j) (x_eps ε l)) 0 0 := by
      intro j l
      have hcoord : ∀ b : Fin 3, HasDerivAt (fun ε => x_eps ε j b * x_eps ε l b)
          (v j b * u₀ b + u₀ b * v l b) 0 := fun b => by
        simpa [hx0] using (hxd j b).fun_mul (hxd l b)
      refine (HasDerivAt.fun_sum fun b _ => hcoord b).congr_deriv ?_
      rw [Finset.sum_add_distrib]
      have h1 : (∑ b : Fin 3, v j b * u₀ b) = 0 := hv_orth j
      have h2 : (∑ b : Fin 3, u₀ b * v l b) = 0 := by
        change dotProduct u₀ (v l) = 0; rw [dotProduct_comm]; exact hv_orth l
      linarith
    have hraw : HasDerivAt (fun ε => ∑ j : Fin N, ∑ l : Fin N, (dotProduct (x_eps ε j) (x_eps ε l)) ^ 2)
        (∑ j : Fin N, ∑ l : Fin N, 2 * dotProduct (x_eps 0 j) (x_eps 0 l) * 0) 0 :=
      HasDerivAt.fun_sum fun j _ => HasDerivAt.fun_sum fun l _ => by
        simpa using (hdot_d j l).fun_pow 2
    simpa [frobSq, gramMatrix, Matrix.of_apply, dot_eq_dotProduct] using hraw
  have hfrob0 : frobSq (gramMatrix (x_eps 0)) = (N : ℝ) ^ 2 := by
    unfold frobSq gramMatrix
    have hu1 : dotProduct u₀ u₀ = 1 := hu₀
    simp only [Matrix.of_apply, dot_eq_dotProduct, hx0, hu1, one_pow, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    ring
  have hPR_d0 : HasDerivAt (fun ε => participationRatio (gramMatrix (x_eps ε))) 0 0 := by
    have hrew : (fun ε => participationRatio (gramMatrix (x_eps ε))) =
        fun ε => (N : ℝ) ^ 2 / frobSq (gramMatrix (x_eps ε)) := by
      funext ε
      unfold participationRatio Matrix.trace Matrix.diag gramMatrix
      have h1 : ∀ j : Fin N, dotProduct (x_eps ε j) (x_eps ε j) = 1 := fun j => hx_unit ε j
      simp only [Matrix.of_apply, dot_eq_dotProduct, h1, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul, mul_one]
    rw [hrew]
    have hdiv := (hasDerivAt_const (0 : ℝ) ((N : ℝ) ^ 2)).fun_div hfrob_d0 (by rw [hfrob0]; positivity)
    refine hdiv.congr_deriv ?_; simp
  -- Derivative of (nematicCov (x_eps ε) *ᵥ x_eps ε i) at ε = 0 is 0!
  have hnem_d0 : ∀ a, HasDerivAt (fun ε => (nematicCov (x_eps ε) *ᵥ x_eps ε i) a) 0 0 := by
    intro a
    have hrew : (fun ε => (nematicCov (x_eps ε) *ᵥ x_eps ε i) a) =
        fun ε => (1 / (N : ℝ)) * ∑ j : Fin N, dotProduct (x_eps ε i) (x_eps ε j) * x_eps ε j a :=
      funext fun ε => nematicCov_mulVec_eq (x_eps ε) (x_eps ε i) a
    rw [hrew]
    have hdot_d : ∀ j, HasDerivAt (fun ε => dotProduct (x_eps ε i) (x_eps ε j)) 0 0 := by
      intro j
      have hcoord : ∀ b : Fin 3, HasDerivAt (fun ε => x_eps ε i b * x_eps ε j b)
          (v i b * u₀ b + u₀ b * v j b) 0 := fun b => by
        simpa [hx0] using (hxd i b).fun_mul (hxd j b)
      refine (HasDerivAt.fun_sum fun b _ => hcoord b).congr_deriv ?_
      rw [Finset.sum_add_distrib]
      have h1 : (∑ b : Fin 3, v i b * u₀ b) = 0 := hv_orth i
      have h2 : (∑ b : Fin 3, u₀ b * v j b) = 0 := by
        change dotProduct u₀ (v j) = 0; rw [dotProduct_comm]; exact hv_orth j
      linarith
    have hterm : ∀ j, HasDerivAt (fun ε => dotProduct (x_eps ε i) (x_eps ε j) * x_eps ε j a) (v j a) 0 := by
      intro j
      have h1 := (hdot_d j).fun_mul (hxd j a)
      refine h1.congr_deriv ?_
      have hu1 : dotProduct (x_eps 0 i) (x_eps 0 j) = 1 := by rw [hx0, hx0]; exact hu₀
      rw [hu1]; ring
    have hsum := (HasDerivAt.fun_sum (u := Finset.univ) fun j _ => hterm j).const_mul (1 / (N : ℝ))
    refine hsum.congr_deriv ?_
    have hsum_v : ∑ j : Fin N, v j a = 0 := by
      have := congr_fun hv_zero a; simpa [Finset.sum_apply] using this
    rw [hsum_v, mul_zero]
  -- Derivative of spectralRepulsionField at ε = 0 is 0!
  have hspec_d0 : ∀ a, HasDerivAt (fun ε => spectralRepulsionField T_spec (x_eps ε) i a) 0 0 := by
    intro a
    unfold spectralRepulsionField
    simp only [Pi.smul_apply, smul_eq_mul]
    have hcoeff : HasDerivAt (fun ε => -(4 * T_spec * participationRatio (gramMatrix (x_eps ε)) / (N : ℝ))) 0 0 := by
      simpa using (((hPR_d0.const_mul (4 * T_spec)).div_const (N : ℝ)).fun_neg)
    have hmul := hcoeff.fun_mul (hnem_d0 a)
    refine hmul.congr_deriv ?_; simp
  -- Combine into specFreeField derivative = -k₀ • v i
  have hH_d : ∀ a, HasDerivAt
      (fun ε => specFreeField (completeGraph N) T_spec 0 (x_eps ε) (fun _ => k₀) i a)
      ((-k₀ • v i) a) 0 := by
    intro a
    unfold specFreeField effField
    simp only [Pi.add_apply, Pi.zero_apply, add_zero]
    simpa using (hbond_d a).fun_add (hspec_d0 a)
  have hH0 : specFreeField (completeGraph N) T_spec 0 (x_eps 0) (fun _ => k₀) i =
      (((N : ℝ) - 1) * k₀ - 4 * T_spec / (N : ℝ)) • u₀ := by
    have hfn : x_eps 0 = fun _ => u₀ := funext hx0
    rw [hfn, show (0 : Fin N → Fin 3 → ℝ) = fun _ => (0 : Fin 3 → ℝ) from rfl,
      completeGraph_uniform_specFreeField hN T_spec 0 u₀ hu₀ k₀ i, add_zero]
  have htan := tangentProjVec_hasDerivAt_radial (x := fun ε => x_eps ε i)
    (H := fun ε => specFreeField (completeGraph N) T_spec 0 (x_eps ε) (fun _ => k₀) i)
    hu₀ (hv_orth i) (hx0 i) hH0 (hxd i) hH_d
  intro a
  refine (htan a).congr_deriv ?_
  have htv : tangentProjVec u₀ (-k₀ • v i) = -k₀ • v i := by
    unfold tangentProjVec
    rw [dotProduct_smul, dotProduct_comm u₀ (v i), hv_orth i, smul_zero, zero_smul, sub_zero]
  rw [htv]
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  ring

/-- **Node 1 (`undifferentiated_sheet_symmetry_invariance_and_bifurcation_threshold`, `.rooted`,
`spine_law_strict`):**
Establishes the exact symmetry no-go side AND exact linear bifurcation threshold on an initially
completely undifferentiated all-to-all living sheet `completeGraph N` (`N ≥ 2`, zero organ labels,
zero planted partitions), rooted directly in `s2SpectralFreeCap`, `specFreeField`, `llgRHS`, and
`Spine.clr`:
1. **Exact `S_N` Permutation Equivariance & Undifferentiated Manifold Invariance (No-Go 1):**
   (a) For every `σ : Equiv.Perm (Fin N)` and equal site parameters `(γ, α)`, `specFreeField`,
       `llgRHS`, and `s2SpectralFreeCap` on `completeGraph N` are strictly `σ`-equivariant/invariant;
   (b) On the undifferentiated uniform diagonal `x ≡ u₀, k ≡ k₀, h ≡ 0`, ALL spin velocities vanish
       identically (`llgRHS γ α u₀ (specFreeField ...) = 0`), ALL bond drifts collapse identically
       across every edge (`vecProfileClr = Spine.clr η r⁻¹ 0 k₀`), and `PR = 1`, `S₂ = 0` (full
       diagonal ODE trajectory invariance follows under ODE flow uniqueness; uniform nonzero drive
       `h ≡ h₀ ≠ 0` preserves identical site dynamics when `α, γ` are equal);
   (c) **Planar / Rank-Limited Zero-Normal-Velocity Trapping (`D = 3, γ = 0`):** If all spins and
       drives lie in the 2D plane `x_i 2 = h_i 2 = 0`, then `llgRHS 0 α (x i) (specFreeField ... i) 2 = 0`
       for every `i` (full-trajectory planar confinement `PR ≤ 2 < 3` and general proper-subspace
       `W ⊂ ℝ^D` confinement follow under ODE flow uniqueness).
2. **Exact `K_N` Linear Bifurcation Threshold `T_crit = N² k_* / 4` (Spontaneous Perturbation Growth):**
   At the uniform supercritical equilibrium `(u₀, k_*)` (`r > 4`, `Spine.clr 1 r⁻¹ 0 k_* = 0`), along the
   exact spherical curve `sphCurve u₀ (v i) ε` for ANY mean-zero transverse perturbation `v`
   (`∑ v_i = 0`, `v_i ⊥ u₀`):
   - `HasDerivAt F_eps 0 0` and `HasDerivAt (deriv F_eps) ((4 T_spec / N - N k_*) * ∑ ‖v_i‖²) 0`;
   - Exact full-`γ` linearized `llgRHS` derivative
     `HasDerivAt (fun ε => llgRHS γ α (x_eps ε i) (specFreeField ... i) a)
       (((4 T_spec / N - N k_*) • (α • v i - γ • cross3 u₀ (v i))) a) 0`,
     whose radial projection along `v i` is `α * (4 T_spec / N - N k_*) * vecNormSq (v i)` for ALL `γ`;
   - Sharp sign dichotomy (`∑ ‖v_i‖² > 0`, `α > 0`):
     `T_spec < N² k_* / 4 → F''(0) < 0` (subcritical stability no-go) AND
     `N² k_* / 4 < T_spec → 0 < F''(0)` (supercritical linear instability — spontaneous growth of
     infinitesimal perturbations without organ labels or external drives!). -/
theorem undifferentiated_sheet_symmetry_invariance_and_bifurcation_threshold :
    (∀ {N : ℕ}, 0 < N →
      (∀ (σ : Equiv.Perm (Fin N)) (r T_spec γ α : ℝ)
        (h x : Fin N → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
        (k : Fin (strictPairs N).card → ℝ), (∀ e, 0 ≤ k e) →
        (∀ i, specFreeField (completeGraph N) T_spec (h ∘ σ) (x ∘ σ) (k ∘ edgePerm N σ) i =
          specFreeField (completeGraph N) T_spec h x k (σ i)) ∧
        (∀ i, llgRHS γ α ((x ∘ σ) i) (specFreeField (completeGraph N) T_spec (h ∘ σ) (x ∘ σ) (k ∘ edgePerm N σ) i) =
          llgRHS γ α (x (σ i)) (specFreeField (completeGraph N) T_spec h x k (σ i))) ∧
        s2SpectralFreeCap r0Profile (completeGraph N) r T_spec (h ∘ σ) (x ∘ σ) (fun i => hx (σ i)) (k ∘ edgePerm N σ) =
          s2SpectralFreeCap r0Profile (completeGraph N) r T_spec h x hx k) ∧
      (∀ (r T_spec γ α η : ℝ) (u₀ : Fin 3 → ℝ), vecNormSq u₀ = 1 →
        ∀ (k : ℝ → ℝ) (t : ℝ), 0 < r → 0 ≤ k t →
        HasDerivAt k (Spine.clr η r⁻¹ 0 (k t)) t →
        (∀ i, llgRHS γ α u₀ (specFreeField (completeGraph N) T_spec 0 (fun _ => u₀) (fun _ => k t) i) = 0) ∧
        (∀ i a, HasDerivAt (fun _ : ℝ => u₀ a)
          (llgRHS γ α u₀ (specFreeField (completeGraph N) T_spec 0 (fun _ => u₀) (fun _ => k t) i) a) t) ∧
        (∀ _ : Fin (strictPairs N).card, HasDerivAt k (vecProfileClr r0Profile η r u₀ u₀ (k t)) t) ∧
        participationRatio (gramMatrix (fun _ : Fin N => u₀)) = 1 ∧
        renyi2Entropy (gramDensity (fun _ : Fin N => u₀)) = 0) ∧
      (∀ (T_spec α : ℝ) (h x : Fin N → Fin 3 → ℝ), (∀ i, vecNormSq (x i) = 1) →
        ∀ (k : Fin (strictPairs N).card → ℝ),
        (∀ i, x i 2 = 0) → (∀ i, h i 2 = 0) →
        ∀ i, llgRHS 0 α (x i) (specFreeField (completeGraph N) T_spec h x k i) 2 = 0)) ∧
    (∀ {N : ℕ}, 0 < N → ∀ (r T_spec γ α k_star : ℝ)
      (u₀ : Fin 3 → ℝ) (hu₀ : vecNormSq u₀ = 1)
      (v : Fin N → Fin 3 → ℝ),
      4 < r → 0 < α → 0 < k_star → Spine.clr 1 r⁻¹ 0 k_star = 0 →
      (hv_orth : ∀ i, dotProduct (v i) u₀ = 0) → (∑ i : Fin N, v i = 0) →
      let x_eps : ℝ → Fin N → Fin 3 → ℝ := fun ε i => sphCurve u₀ (v i) ε
      let hx_eps : ∀ ε i, vecNormSq (x_eps ε i) = 1 := fun ε i => sphCurve_unit hu₀ (hv_orth i) ε
      let F_eps : ℝ → ℝ := fun ε =>
        s2SpectralFreeCap r0Profile (completeGraph N) r T_spec 0 (x_eps ε) (hx_eps ε) (fun _ => k_star)
      HasDerivAt F_eps 0 0 ∧
      HasDerivAt (deriv F_eps) ((4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) * ∑ i : Fin N, vecNormSq (v i)) 0 ∧
      (∀ i a, HasDerivAt
        (fun ε => llgRHS γ α (x_eps ε i) (specFreeField (completeGraph N) T_spec 0 (x_eps ε) (fun _ => k_star) i) a)
        (((4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) • (α • v i - γ • cross3 u₀ (v i))) a) 0) ∧
      (∀ i, dotProduct (v i) ((4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) • (α • v i - γ • cross3 u₀ (v i))) =
        α * (4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) * vecNormSq (v i)) ∧
      (0 < ∑ i : Fin N, vecNormSq (v i) →
        (T_spec < (N : ℝ) ^ 2 * k_star / 4 → deriv (deriv F_eps) 0 < 0 ∧
          α * (4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) < 0) ∧
        ((N : ℝ) ^ 2 * k_star / 4 < T_spec → 0 < deriv (deriv F_eps) 0 ∧
          0 < α * (4 * T_spec / (N : ℝ) - (N : ℝ) * k_star)))) := by
  refine ⟨?_, ?_⟩
  · intro N hN
    refine ⟨?_, ?_, ?_⟩
    · intro σ r T_spec γ α h x hx k hk
      refine ⟨fun i => specFreeField_completeGraph_perm σ T_spec h x k i,
        fun i => by rw [specFreeField_completeGraph_perm]; rfl, ?_⟩
      unfold s2SpectralFreeCap
      rw [participationRatio_perm,
        s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile (completeGraph N) r (h ∘ σ) (x ∘ σ)
          (fun i => hx (σ i)) (k ∘ edgePerm N σ) (fun e => hk (edgePerm N σ e)),
        s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile (completeGraph N) r h x hx k hk]
      unfold sdNetworkFreeCap
      have hbond : (∑ e : Fin (strictPairs N).card,
          (k ∘ edgePerm N σ) e *
            dotProduct ((x ∘ σ) ((completeGraph N).src e)) ((x ∘ σ) ((completeGraph N).dst e))) =
          ∑ e : Fin (strictPairs N).card,
            k e * dotProduct (x ((completeGraph N).src e)) (x ((completeGraph N).dst e)) := by
        refine Fintype.sum_equiv (edgePerm N σ) _ _ fun e => ?_
        simp only [Function.comp_apply]
        rcases edgePerm_endpoints σ e with ⟨h1, h2⟩ | ⟨h1, h2⟩
        · rw [h1, h2]
        · rw [h1, h2, dotProduct_comm]
      have hfield : (∑ i : Fin N, dotProduct ((h ∘ σ) i) ((x ∘ σ) i)) =
          ∑ i : Fin N, dotProduct (h i) (x i) :=
        Fintype.sum_equiv σ _ _ fun _ => rfl
      have hcost : (∑ e : Fin (strictPairs N).card, profileCost0 r0Profile r ((k ∘ edgePerm N σ) e)) =
          ∑ e : Fin (strictPairs N).card, profileCost0 r0Profile r (k e) :=
        Fintype.sum_equiv (edgePerm N σ) _ _ fun _ => rfl
      rw [hbond, hfield, hcost]
    · intro r T_spec γ α η u₀ hu₀ k t _ _ hk_d
      have htan : ∀ i : Fin N,
          tangentProjVec u₀ (specFreeField (completeGraph N) T_spec 0 (fun _ => u₀) (fun _ => k t) i) = 0 := by
        intro i
        rw [show (0 : Fin N → Fin 3 → ℝ) = fun _ => (0 : Fin 3 → ℝ) from rfl,
          completeGraph_uniform_specFreeField hN T_spec 0 u₀ hu₀ (k t) i, add_zero]
        unfold tangentProjVec
        rw [dotProduct_smul, smul_eq_mul]
        have : dotProduct u₀ u₀ = 1 := hu₀
        rw [this, mul_one, sub_self]
      have hllg : ∀ i : Fin N,
          llgRHS γ α u₀ (specFreeField (completeGraph N) T_spec 0 (fun _ => u₀) (fun _ => k t) i) = 0 := by
        intro i
        rw [llgRHS_eq_tangent_sub_cross γ α hu₀, htan i]
        ext a; fin_cases a <;> simp [cross3]
      have hbond : ∀ _ : Fin (strictPairs N).card,
          vecProfileClr r0Profile η r u₀ u₀ (k t) = Spine.clr η r⁻¹ 0 (k t) := by
        intro _
        unfold vecProfileClr vecBondAngle profileClr r0Profile Spine.clr
        have : dotProduct u₀ u₀ = 1 := hu₀
        rw [this, Real.arccos_one]
      have hPR1 : participationRatio (gramMatrix (fun _ : Fin N => u₀)) = 1 := by
        unfold participationRatio frobSq Matrix.trace Matrix.diag gramMatrix
        have hu1 : dotProduct u₀ u₀ = 1 := hu₀
        simp only [Matrix.of_apply, dot_eq_dotProduct, hu1, one_pow, Finset.sum_const,
          Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
        have hNne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN.ne'
        field_simp [hNne]
      have hS2 : renyi2Entropy (gramDensity (fun _ : Fin N => u₀)) = 0 := by
        unfold renyi2Entropy
        rw [trace_sq_eq_frobSq_p4 (gramDensity_transpose_p4 (fun _ : Fin N => u₀))]
        unfold gramDensity frobSq gramMatrix
        have hu1 : dotProduct u₀ u₀ = 1 := hu₀
        simp only [Matrix.smul_apply, Matrix.of_apply, smul_eq_mul, dot_eq_dotProduct, hu1,
          mul_one, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        have hNne : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN.ne'
        have h1 : (N : ℝ) * ((N : ℝ) * (1 / (N : ℝ)) ^ 2) = 1 := by field_simp [hNne]
        rw [h1, Real.log_one, neg_zero]
      refine ⟨hllg, fun i a => by rw [hllg i]; exact hasDerivAt_const t (u₀ a),
        fun e => by rwa [hbond e], hPR1, hS2⟩
    · intro T_spec α h x hx k hx2 hh2 i
      rw [llgRHS_eq_tangent_sub_cross 0 α (hx i)]
      simp only [zero_smul, sub_zero, Pi.smul_apply, smul_eq_mul]
      have hH2 : specFreeField (completeGraph N) T_spec h x k i 2 = 0 := by
        unfold specFreeField effField siteField spectralRepulsionField
        simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, hh2 i, add_zero]
        rw [nematicCov_mulVec_eq]
        have h1 : (∑ e : Fin (strictPairs N).card,
            ((if (completeGraph N).src e = i then k e else 0) * x ((completeGraph N).dst e) 2 +
              (if (completeGraph N).dst e = i then k e else 0) * x ((completeGraph N).src e) 2)) = 0 :=
          Finset.sum_eq_zero fun e _ => by rw [hx2 _, hx2 _]; ring
        have h2 : (∑ j : Fin N, dotProduct (x i) (x j) * x j 2) = 0 :=
          Finset.sum_eq_zero fun j _ => by rw [hx2 j, mul_zero]
        rw [h1, h2]; ring
      unfold tangentProjVec
      simp [hH2, hx2 i]
  · intro N hN r T_spec γ α k_star u₀ hu₀ v _ hα hkpos _ hv_orth hv_zero x_eps hx_eps F_eps
    have hstat : ∀ i, tangentProjVec (x_eps 0 i)
        (specFreeField (completeGraph N) T_spec 0 (x_eps 0) (fun _ => k_star) i) = 0 := by
      intro i
      have hfn : x_eps 0 = fun _ => u₀ := funext fun j => sphCurve_zero u₀ (v j)
      rw [hfn, show (0 : Fin N → Fin 3 → ℝ) = fun _ => (0 : Fin 3 → ℝ) from rfl,
        completeGraph_uniform_specFreeField hN T_spec 0 u₀ hu₀ k_star i, add_zero]
      unfold tangentProjVec
      rw [dotProduct_smul, smul_eq_mul]
      have : dotProduct u₀ u₀ = 1 := hu₀
      rw [this, mul_one, sub_self]
    have hL := completeGraph_uniform_linearization hN T_spec k_star u₀ hu₀ v hv_orth hv_zero
    have h2nd := s2SpectralFreeCap_second_deriv_at_stationary hN (completeGraph N) r T_spec
      (fun _ => k_star) (fun _ => hkpos.le) x_eps (fun ε i => sphCurveDeriv u₀ (v i) ε)
      (fun i => (4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) • v i)
      hx_eps (fun ε i a => sphCurve_hasDerivAt u₀ (v i) ε a)
      (fun i a => sphCurveDeriv_continuousAt u₀ (v i) a) hstat hL
    have hsum_eq : (∑ i : Fin N, dotProduct ((4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) • v i)
        (sphCurveDeriv u₀ (v i) 0)) =
        (4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) * ∑ i : Fin N, vecNormSq (v i) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [sphCurveDeriv_zero, smul_dotProduct, smul_eq_mul]; rfl
    rw [hsum_eq] at h2nd
    have hllg_d : ∀ i a, HasDerivAt
        (fun ε => llgRHS γ α (x_eps ε i)
          (specFreeField (completeGraph N) T_spec 0 (x_eps ε) (fun _ => k_star) i) a)
        (((4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) • (α • v i - γ • cross3 u₀ (v i))) a) 0 := by
      intro i a
      have hd := llgRHS_hasDerivAt_at_stationary γ α (fun ε => x_eps ε i)
        (fun ε => specFreeField (completeGraph N) T_spec 0 (x_eps ε) (fun _ => k_star) i)
        ((4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) • v i)
        (fun ε => hx_eps ε i)
        (fun b => (sphCurve_hasDerivAt u₀ (v i) 0 b).continuousAt)
        (hstat i) (hL i) a
      refine hd.congr_deriv ?_
      have hx0 : x_eps 0 i = u₀ := sphCurve_zero u₀ (v i)
      rw [hx0]
      have hlin_c : ∀ c : ℝ, cross3 u₀ (c • v i) = c • cross3 u₀ (v i) := fun c => by
        ext b; fin_cases b <;> simp [cross3] <;> ring
      rw [hlin_c]
      simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
      ring
    have hrad : ∀ i, dotProduct (v i)
        ((4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) • (α • v i - γ • cross3 u₀ (v i))) =
        α * (4 * T_spec / (N : ℝ) - (N : ℝ) * k_star) * vecNormSq (v i) := by
      intro i
      have hvc : dotProduct (v i) (cross3 u₀ (v i)) = 0 := by
        unfold dotProduct cross3; rw [Fin.sum_univ_three]; simp; ring
      rw [dotProduct_smul, dotProduct_sub, dotProduct_smul, dotProduct_smul, hvc, smul_zero, sub_zero]
      simp only [smul_eq_mul]; unfold vecNormSq; ring
    refine ⟨h2nd.1, h2nd.2, hllg_d, hrad, fun hvpos => ?_⟩
    have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
    constructor
    · intro hlt
      have hlam : 4 * T_spec / (N : ℝ) - (N : ℝ) * k_star < 0 := by
        rw [sub_lt_zero, div_lt_iff₀ hNpos]; nlinarith
      rw [h2nd.2.deriv]
      exact ⟨mul_neg_of_neg_of_pos hlam hvpos, mul_neg_of_pos_of_neg hα hlam⟩
    · intro hgt
      have hlam : 0 < 4 * T_spec / (N : ℝ) - (N : ℝ) * k_star := by
        rw [sub_pos, lt_div_iff₀ hNpos]; nlinarith
      rw [h2nd.2.deriv]
      exact ⟨mul_pos hlam hvpos, mul_pos hα hlam⟩

end Node1SymmetryAndBifurcation

/-! ## Section 2 — Node 2: Living Carved Neighborhoods, Stability Regimes, Shock Quarantine & Revisability -/

section Node2CarvedNeighborhoods

/-- Orthonormal basis vectors `e₀, e₁, e₂` of `ℝ³`. -/
def orthAxis3 : Fin 3 → Fin 3 → ℝ :=
  ![![1, 0, 0], ![0, 1, 0], ![0, 0, 1]]

lemma orthAxis3_dot (a b : Fin 3) :
    dotProduct (orthAxis3 a) (orthAxis3 b) = if a = b then 1 else 0 := by
  fin_cases a <;> fin_cases b <;> simp [orthAxis3, dotProduct, Fin.sum_univ_three]

lemma orthAxis3_unit (a : Fin 3) : vecNormSq (orthAxis3 a) = 1 := by
  unfold vecNormSq; rw [orthAxis3_dot]; simp

/-- Block assignment `i ↦ ⌊i / M⌋` partitioning `K * M` sites into `K` equal neighborhoods of size `M`. -/
def blockOf {K M : ℕ} (_hM : 0 < M) (i : Fin (K * M)) : Fin K :=
  ⟨i.val / M, Nat.div_lt_of_lt_mul (lt_of_lt_of_eq i.isLt (mul_comm K M))⟩

/-- Canonical `K`-neighborhood orthogonal spin configuration on `S²` (`K ≤ 3`). -/
def blockSpin {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M) (i : Fin (K * M)) : Fin 3 → ℝ :=
  orthAxis3 ⟨(blockOf hM i).val, lt_of_lt_of_le (blockOf hM i).isLt hK⟩

lemma blockSpin_unit {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M) (i : Fin (K * M)) :
    vecNormSq (blockSpin hK hM i) = 1 :=
  orthAxis3_unit _

lemma blockSpin_dot {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M) (i j : Fin (K * M)) :
    dotProduct (blockSpin hK hM i) (blockSpin hK hM j) =
      if blockOf hM i = blockOf hM j then 1 else 0 := by
  unfold blockSpin
  rw [orthAxis3_dot]
  have hiff : (⟨(blockOf hM i).val, lt_of_lt_of_le (blockOf hM i).isLt hK⟩ : Fin 3) =
      ⟨(blockOf hM j).val, lt_of_lt_of_le (blockOf hM j).isLt hK⟩ ↔ blockOf hM i = blockOf hM j := by
    simp [Fin.ext_iff]
  simp [hiff]

/-- Block-structured coupling vector on `completeGraph (K * M)`: `k_intra` inside each neighborhood,
`k_inter` across distinct neighborhoods (ideal carved living state: `k_inter = 0`; frozen control: `k_inter = k_intra`). -/
def blockK {K M : ℕ} (hM : 0 < M) (k_intra k_inter : ℝ) (e : Fin (strictPairs (K * M)).card) : ℝ :=
  if blockOf hM ((completeGraph (K * M)).src e) = blockOf hM ((completeGraph (K * M)).dst e) then
    k_intra
  else k_inter

/-- Explicit equivalence `Fin K × Fin M ≃ Fin (K * M)` via `c * M + r`. -/
def blockEquiv (K M : ℕ) : Fin K × Fin M ≃ Fin (K * M) :=
  finProdFinEquiv

lemma blockOf_blockEquiv {K M : ℕ} (hM : 0 < M) (p : Fin K × Fin M) :
    blockOf hM (blockEquiv K M p) = p.1 := by
  ext
  simp only [blockOf, blockEquiv, finProdFinEquiv, Equiv.coe_fn_mk, Fin.val_mk]
  rw [Nat.add_mul_div_left _ _ hM, Nat.div_eq_of_lt p.2.isLt, zero_add]

lemma mod_blockEquiv {K M : ℕ} (c : Fin K) (r : Fin M) :
    (blockEquiv K M (c, r)).val % M = r.val := by
  simp only [blockEquiv, finProdFinEquiv, Equiv.coe_fn_mk, Fin.val_mk]
  rw [Nat.add_mul_mod_self_left, Nat.mod_eq_of_lt r.isLt]

lemma sum_fin_KM_eq_blocks {K M : ℕ} {α : Type*} [AddCommMonoid α]
    (f : Fin (K * M) → α) :
    (∑ i : Fin (K * M), f i) = ∑ c : Fin K, ∑ r : Fin M, f (blockEquiv K M (c, r)) :=
  (Fintype.sum_equiv (blockEquiv K M) _ _ fun _ => rfl).symm.trans (Fintype.sum_prod_type _)

lemma card_block_eq {K M : ℕ} (hM : 0 < M) (c : Fin K) :
    (Finset.univ.filter fun i : Fin (K * M) => blockOf hM i = c).card = M := by
  have hbij : (∑ i : Fin (K * M), if blockOf hM i = c then (1 : ℕ) else 0) = M := by
    rw [sum_fin_KM_eq_blocks]
    simp only [blockOf_blockEquiv]
    rw [Finset.sum_eq_single c]
    · simp
    · intro c' _ hne; exact Finset.sum_eq_zero fun _ _ => if_neg hne
    · intro hc; exact absurd (Finset.mem_univ c) hc
  simpa [Finset.sum_boole] using hbij

lemma card_inter_edges_eq {K M : ℕ} (hM : 0 < M) :
    2 * (Finset.univ.filter fun e : Fin (strictPairs (K * M)).card =>
      blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e)).card =
      K * (K - 1) * M ^ 2 := by
  have hreal : (2 : ℝ) * ((Finset.univ.filter fun e : Fin (strictPairs (K * M)).card =>
      blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e)).card : ℝ) =
      (K : ℝ) * ((K : ℝ) - 1) * (M : ℝ) ^ 2 := by
    have hsym := two_mul_sum_completeGraph_symm (N := K * M)
      (fun i j => if blockOf hM i ≠ blockOf hM j then (1 : ℝ) else 0)
      (fun i j => by by_cases h : blockOf hM i = blockOf hM j <;> simp [h, eq_comm])
    have hLHS : (∑ e : Fin (strictPairs (K * M)).card,
        if blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e)
        then (1 : ℝ) else 0) =
        ((Finset.univ.filter fun e : Fin (strictPairs (K * M)).card =>
          blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e)).card : ℝ) := by
      rw [Finset.sum_boole]
    rw [hLHS] at hsym
    rw [hsym, sum_fin_KM_eq_blocks]
    simp_rw [sum_fin_KM_eq_blocks, blockOf_blockEquiv]
    have hinner : ∀ (c : Fin K) (r : Fin M),
        (∑ c' : Fin K, ∑ r' : Fin M,
          if blockEquiv K M (c, r) ≠ blockEquiv K M (c', r') then
            (if c ≠ c' then (1 : ℝ) else 0) else 0) = ((K : ℝ) - 1) * (M : ℝ) := by
      intro c r
      have hterm : ∀ c' : Fin K, (∑ r' : Fin M,
          if blockEquiv K M (c, r) ≠ blockEquiv K M (c', r') then
            (if c ≠ c' then (1 : ℝ) else 0) else 0) = if c ≠ c' then (M : ℝ) else 0 := by
        intro c'
        by_cases hc : c = c'
        · subst hc; simp
        · rw [if_pos hc]
          have hne : ∀ r' : Fin M, blockEquiv K M (c, r) ≠ blockEquiv K M (c', r') := by
            intro r' heq
            have := congrArg (blockOf hM) heq
            rw [blockOf_blockEquiv, blockOf_blockEquiv] at this
            exact hc this
          simp [hne, hc]
      simp_rw [hterm]
      have h1 : (∑ c' : Fin K, if c ≠ c' then (M : ℝ) else 0) + (M : ℝ) = ∑ _ : Fin K, (M : ℝ) := by
        have hite : ∀ c' : Fin K, (M : ℝ) = (if c ≠ c' then (M : ℝ) else 0) + (if c = c' then (M : ℝ) else 0) := by
          intro c'; by_cases h : c = c' <;> simp [h]
        conv_rhs => rw [Finset.sum_congr rfl fun c' _ => hite c', Finset.sum_add_distrib]
        simp [Finset.sum_ite_eq]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h1
      linarith
    simp_rw [hinner]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    ring
  rcases K with _ | K
  · simp at hreal ⊢; exact hreal
  · have hcast : ((K + 1 : ℕ) : ℝ) - 1 = (K : ℝ) := by push_cast; ring
    rw [hcast] at hreal
    have hnat : (2 * (Finset.univ.filter fun e : Fin (strictPairs ((K + 1) * M)).card =>
        blockOf hM ((completeGraph ((K + 1) * M)).src e) ≠
          blockOf hM ((completeGraph ((K + 1) * M)).dst e)).card : ℝ) =
        (((K + 1) * K * M ^ 2 : ℕ) : ℝ) := by
      push_cast at hreal ⊢; linarith
    exact_mod_cast hnat

private lemma blockSpin_PR_and_S2 {K M : ℕ} (hK0 : 0 < K) (hK : K ≤ 3) (hM : 0 < M) :
    participationRatio (gramMatrix (blockSpin hK hM)) = (K : ℝ) ∧
    renyi2Entropy (gramDensity (blockSpin hK hM)) = Real.log (K : ℝ) := by
  have htr : Matrix.trace (gramMatrix (blockSpin hK hM)) = ((K * M : ℕ) : ℝ) := by
    unfold Matrix.trace Matrix.diag gramMatrix
    simp only [Matrix.of_apply, dot_eq_dotProduct, blockSpin_dot, ↓reduceIte, Finset.sum_const,
      Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
  have hfrob : frobSq (gramMatrix (blockSpin hK hM)) = (K : ℝ) * (M : ℝ) ^ 2 := by
    unfold frobSq gramMatrix
    simp only [Matrix.of_apply, dot_eq_dotProduct, blockSpin_dot]
    rw [sum_fin_KM_eq_blocks]
    simp_rw [sum_fin_KM_eq_blocks, blockOf_blockEquiv]
    have hinner : ∀ c : Fin K, (∑ _ : Fin M, ∑ c' : Fin K, ∑ _ : Fin M,
        (if c = c' then (1 : ℝ) else 0) ^ 2) = (M : ℝ) ^ 2 := by
      intro c
      have h1 : (∑ c' : Fin K, ∑ _ : Fin M, (if c = c' then (1 : ℝ) else 0) ^ 2) = (M : ℝ) := by
        rw [Finset.sum_eq_single c]
        · simp
        · intro c' _ hne; simp [Ne.symm hne]
        · intro hc; exact absurd (Finset.mem_univ c) hc
      simp_rw [h1]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    simp_rw [hinner]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK0.ne'
  have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM.ne'
  constructor
  · unfold participationRatio
    rw [htr, hfrob]
    push_cast; field_simp [hKne, hMne]
  · unfold renyi2Entropy
    rw [trace_sq_eq_frobSq_p4 (gramDensity_transpose_p4 (blockSpin hK hM))]
    unfold gramDensity frobSq
    simp only [Matrix.smul_apply, smul_eq_mul]
    have hpull : (∑ i : Fin (K * M), ∑ j : Fin (K * M),
        ((1 : ℝ) / ((K * M : ℕ) : ℝ) * gramMatrix (blockSpin hK hM) i j) ^ 2) =
        ((1 : ℝ) / ((K * M : ℕ) : ℝ)) ^ 2 * frobSq (gramMatrix (blockSpin hK hM)) := by
      unfold frobSq
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [hpull, hfrob]
    have hsimp : ((1 : ℝ) / ((K * M : ℕ) : ℝ)) ^ 2 * ((K : ℝ) * (M : ℝ) ^ 2) = (K : ℝ)⁻¹ := by
      push_cast; field_simp [hKne, hMne]
    rw [hsimp, Real.log_inv, neg_neg]

private lemma blockSpin_specRepulsion {K M : ℕ} (hK0 : 0 < K) (hK : K ≤ 3) (hM : 0 < M)
    (T_spec : ℝ) (i : Fin (K * M)) :
    spectralRepulsionField T_spec (blockSpin hK hM) i =
      (-(4 * T_spec / ((K * M : ℕ) : ℝ))) • blockSpin hK hM i := by
  have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK0.ne'
  have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM.ne'
  have hPR := (blockSpin_PR_and_S2 hK0 hK hM).1
  have hnem : nematicCov (blockSpin hK hM) *ᵥ blockSpin hK hM i =
      (1 / (K : ℝ)) • blockSpin hK hM i := by
    ext a
    rw [nematicCov_mulVec_eq]
    simp only [Pi.smul_apply, smul_eq_mul]
    simp_rw [blockSpin_dot]
    have hsum : (∑ j : Fin (K * M),
        (if blockOf hM i = blockOf hM j then (1 : ℝ) else 0) * blockSpin hK hM j a) =
        (M : ℝ) * blockSpin hK hM i a := by
      have hterm : ∀ j : Fin (K * M),
          (if blockOf hM i = blockOf hM j then (1 : ℝ) else 0) * blockSpin hK hM j a =
            if blockOf hM j = blockOf hM i then blockSpin hK hM i a else 0 := by
        intro j
        by_cases h : blockOf hM j = blockOf hM i
        · simp [h, blockSpin]
        · simp [h, Ne.symm h]
      simp_rw [hterm]
      rw [← Finset.sum_filter, Finset.sum_const, card_block_eq hM (blockOf hM i), nsmul_eq_mul]
    rw [hsum]
    push_cast; field_simp [hKne, hMne]
  unfold spectralRepulsionField
  rw [hPR, hnem, smul_smul]
  congr 1
  push_cast; field_simp [hKne, hMne]

private lemma blockSpin_siteField {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M)
    (k_intra k_inter : ℝ) (i : Fin (K * M)) :
    siteField (completeGraph (K * M)) (blockK hM k_intra k_inter) (blockSpin hK hM) i =
      (((M : ℝ) - 1) * k_intra) • blockSpin hK hM i +
        ((M : ℝ) * k_inter) • ∑ c : Fin K, if c ≠ blockOf hM i then
          orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ else 0 := by
  rw [siteField_completeGraph]
  have hval : ∀ j : Fin (K * M),
      (if h : i ≠ j then
        blockK hM k_intra k_inter ((strictPairsEquiv (K * M)).symm (mkStrictPair i j h)) •
          blockSpin hK hM j
       else 0) =
      (if i ≠ j ∧ blockOf hM i = blockOf hM j then k_intra • blockSpin hK hM i else 0) +
      (if blockOf hM i ≠ blockOf hM j then k_inter • blockSpin hK hM j else 0) := by
    intro j
    by_cases hne : i ≠ j
    · rw [dif_pos hne]
      have hsrc_dst : (blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne))) =
          blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne)))) ↔
          blockOf hM i = blockOf hM j := by
        unfold completeGraph mkStrictPair
        simp only [Equiv.apply_symm_apply]
        split_ifs <;> simp [eq_comm]
      unfold blockK
      by_cases hb : blockOf hM i = blockOf hM j
      · rw [if_pos (hsrc_dst.mpr hb), if_pos ⟨hne, hb⟩, if_neg (not_not.mpr hb), add_zero]
        unfold blockSpin; simp [hb]
      · rw [if_neg (mt hsrc_dst.mp hb), if_neg (fun h => hb h.2), if_pos hb, zero_add]
    · push Not at hne
      subst hne
      simp
  simp_rw [hval, Finset.sum_add_distrib]
  congr 1
  · ext a
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    have h1 : (∑ j : Fin (K * M), if i ≠ j ∧ blockOf hM i = blockOf hM j then
        k_intra * blockSpin hK hM i a else 0) + k_intra * blockSpin hK hM i a =
        ∑ j : Fin (K * M), if blockOf hM j = blockOf hM i then k_intra * blockSpin hK hM i a else 0 := by
      have hite : ∀ j : Fin (K * M),
          (if blockOf hM j = blockOf hM i then k_intra * blockSpin hK hM i a else 0) =
          (if i ≠ j ∧ blockOf hM i = blockOf hM j then k_intra * blockSpin hK hM i a else 0) +
          (if i = j then k_intra * blockSpin hK hM i a else 0) := by
        intro j
        by_cases h1 : i = j
        · subst h1; simp
        · by_cases h2 : blockOf hM j = blockOf hM i
          · simp [h1, h2]
          · simp [h1, h2, Ne.symm h2]
      conv_rhs => rw [Finset.sum_congr rfl fun j _ => hite j, Finset.sum_add_distrib]
      simp [Finset.sum_ite_eq]
    have htot : (∑ j : Fin (K * M), if blockOf hM j = blockOf hM i then k_intra * blockSpin hK hM i a else 0) =
        (M : ℝ) * (k_intra * blockSpin hK hM i a) := by
      rw [← Finset.sum_filter, Finset.sum_const, card_block_eq hM (blockOf hM i), nsmul_eq_mul]
    have hpush : (∑ j : Fin (K * M),
        (if i ≠ j ∧ blockOf hM i = blockOf hM j then k_intra • blockSpin hK hM i else 0) a) =
        ∑ j : Fin (K * M), if i ≠ j ∧ blockOf hM i = blockOf hM j then k_intra * blockSpin hK hM i a else 0 :=
      Finset.sum_congr rfl fun j _ => by split_ifs <;> simp
    rw [hpush]; linarith
  · rw [sum_fin_KM_eq_blocks]
    ext a
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, blockOf_blockEquiv]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun c _ => ?_
    by_cases hc : c = blockOf hM i
    · subst hc; simp
    · have hne : blockOf hM i ≠ c := Ne.symm hc
      simp only [hne, ne_eq, not_false_eq_true, ↓reduceIte, hc, Pi.smul_apply, smul_eq_mul]
      have hconst : ∀ r : Fin M, blockSpin hK hM (blockEquiv K M (c, r)) a =
          orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ a := by
        intro r; unfold blockSpin; simp [blockOf_blockEquiv]
      simp_rw [hconst]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      ring

/-- Symmetric angle-squeezing curve tilting Block 0 toward Block 1 and Block 1 toward Block 0 by `ε`. -/
def squeezeVec {K M : ℕ} (hM : 0 < M) (i : Fin (K * M)) : Fin 3 → ℝ :=
  if (blockOf hM i).val = 0 then orthAxis3 1
  else if (blockOf hM i).val = 1 then orthAxis3 0
  else 0

lemma squeezeVec_orth {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M) (i : Fin (K * M)) :
    dotProduct (squeezeVec hM i) (blockSpin hK hM i) = 0 := by
  unfold squeezeVec blockSpin
  split_ifs with h0 h1
  · rw [orthAxis3_dot]; simp [h0]
  · rw [orthAxis3_dot]; simp [h1]
  · simp

private lemma blockSpin_squeeze_linearization {K M : ℕ} (hK2 : 2 ≤ K) (hK : K ≤ 3) (hM : 0 < M)
    (T_spec k_star : ℝ) :
    let x_sq : ℝ → Fin (K * M) → Fin 3 → ℝ :=
      fun ε i => sphCurve (blockSpin hK hM i) (squeezeVec hM i) ε
    ∀ i a, HasDerivAt
      (fun ε => tangentProjVec (x_sq ε i)
        (specFreeField (completeGraph (K * M)) T_spec 0 (x_sq ε) (blockK hM k_star 0) i) a)
      (((-(8 * T_spec / ((K * M : ℕ) : ℝ))) • squeezeVec hM i) a) 0 := by
  intro x_sq i
  have hK0 : 0 < K := by omega
  have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK0.ne'
  have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM.ne'
  have hNne : ((K * M : ℕ) : ℝ) ≠ 0 := by push_cast; exact mul_ne_zero hKne hMne
  have hx0 : ∀ j, x_sq 0 j = blockSpin hK hM j := fun j => sphCurve_zero _ _
  have hx_unit : ∀ ε j, vecNormSq (x_sq ε j) = 1 := fun ε j =>
    sphCurve_unit (blockSpin_unit hK hM j) (squeezeVec_orth hK hM j) ε
  have hxd : ∀ j a, HasDerivAt (fun ε => x_sq ε j a) (squeezeVec hM j a) 0 := fun j a => by
    have := sphCurve_hasDerivAt (blockSpin hK hM j) (squeezeVec hM j) 0 a
    rwa [sphCurveDeriv_zero] at this
  -- Within each block, all spins move identically!
  have hsame_block : ∀ ε j l, blockOf hM j = blockOf hM l → x_sq ε j = x_sq ε l := by
    intro ε j l hbl
    dsimp only [x_sq]
    unfold blockSpin squeezeVec
    simp [hbl]
  -- Bond field for blockK hM k_star 0 is identically ((M - 1) * k_star) • x_sq ε i for ALL ε!
  have hbond_eq : ∀ ε, siteField (completeGraph (K * M)) (blockK hM k_star 0) (x_sq ε) i =
      (((M : ℝ) - 1) * k_star) • x_sq ε i := by
    intro ε
    rw [siteField_completeGraph]
    ext a
    simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
    have hterm : ∀ j : Fin (K * M),
        (if h : i ≠ j then
          blockK hM k_star 0 ((strictPairsEquiv (K * M)).symm (mkStrictPair i j h)) • x_sq ε j
        else 0) a =
        if i ≠ j ∧ blockOf hM i = blockOf hM j then k_star * x_sq ε i a else 0 := by
      intro j
      by_cases hne : i ≠ j
      · rw [dif_pos hne]
        simp only [Pi.smul_apply, smul_eq_mul]
        have hiff : (blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne))) =
            blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne)))) ↔
            blockOf hM i = blockOf hM j := by
          unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]; split_ifs <;> simp [eq_comm]
        unfold blockK
        by_cases hb : blockOf hM i = blockOf hM j
        · rw [if_pos (hiff.mpr hb), if_pos ⟨hne, hb⟩, hsame_block ε j i hb.symm]
        · rw [if_neg (mt hiff.mp hb), if_neg (fun h => hb h.2), zero_mul]
      · rw [dif_neg hne]; simp [hne]
    simp_rw [hterm]
    have h1 : (∑ j : Fin (K * M), if i ≠ j ∧ blockOf hM i = blockOf hM j then
        k_star * x_sq ε i a else 0) + k_star * x_sq ε i a =
        ∑ j : Fin (K * M), if blockOf hM j = blockOf hM i then k_star * x_sq ε i a else 0 := by
      have hite : ∀ j : Fin (K * M),
          (if blockOf hM j = blockOf hM i then k_star * x_sq ε i a else 0) =
          (if i ≠ j ∧ blockOf hM i = blockOf hM j then k_star * x_sq ε i a else 0) +
          (if i = j then k_star * x_sq ε i a else 0) := by
        intro j; by_cases h1 : i = j
        · subst h1; simp
        · by_cases h2 : blockOf hM j = blockOf hM i
          · simp [h1, h2]
          · simp [h1, h2, Ne.symm h2]
      conv_rhs => rw [Finset.sum_congr rfl fun j _ => hite j, Finset.sum_add_distrib]
      simp [Finset.sum_ite_eq]
    have htot : (∑ j : Fin (K * M), if blockOf hM j = blockOf hM i then k_star * x_sq ε i a else 0) =
        (M : ℝ) * (k_star * x_sq ε i a) := by
      rw [← Finset.sum_filter, Finset.sum_const, card_block_eq hM (blockOf hM i), nsmul_eq_mul]
    linarith
  -- Compute exact dot products at ε:
  have hdot_d : ∀ j l, HasDerivAt (fun ε => dotProduct (x_sq ε j) (x_sq ε l))
      (if ((blockOf hM j).val = 0 ∧ (blockOf hM l).val = 1) ∨
          ((blockOf hM j).val = 1 ∧ (blockOf hM l).val = 0) then 2 else 0) 0 := by
    intro j l
    have hcoord : ∀ b : Fin 3, HasDerivAt (fun ε => x_sq ε j b * x_sq ε l b)
        (squeezeVec hM j b * blockSpin hK hM l b + blockSpin hK hM j b * squeezeVec hM l b) 0 := fun b => by
      simpa [hx0] using (hxd j b).fun_mul (hxd l b)
    refine (HasDerivAt.fun_sum fun b _ => hcoord b).congr_deriv ?_
    rw [Finset.sum_add_distrib]
    change dotProduct (squeezeVec hM j) (blockSpin hK hM l) +
      dotProduct (blockSpin hK hM j) (squeezeVec hM l) = _
    unfold squeezeVec blockSpin
    have h9 : ∀ ca cb : Fin 3,
        dotProduct (if ca.val = 0 then orthAxis3 1 else if ca.val = 1 then orthAxis3 0 else 0) (orthAxis3 cb) +
          dotProduct (orthAxis3 ca) (if cb.val = 0 then orthAxis3 1 else if cb.val = 1 then orthAxis3 0 else 0) =
          if (ca.val = 0 ∧ cb.val = 1) ∨ (ca.val = 1 ∧ cb.val = 0) then 2 else 0 := by
      intro ca cb
      fin_cases ca <;> fin_cases cb <;> simp [orthAxis3, dotProduct, Fin.sum_univ_three] <;> norm_num
    exact h9 ⟨(blockOf hM j).val, lt_of_lt_of_le (blockOf hM j).isLt hK⟩
      ⟨(blockOf hM l).val, lt_of_lt_of_le (blockOf hM l).isLt hK⟩
  -- frobSq has derivative 0 at ε = 0 (since every cross-block dot is 0 at ε = 0, and intra-block dot has deriv 0!)
  have hfrob_d0 : HasDerivAt (fun ε => frobSq (gramMatrix (x_sq ε))) 0 0 := by
    have hraw : HasDerivAt (fun ε => ∑ j : Fin (K * M), ∑ l : Fin (K * M),
        (dotProduct (x_sq ε j) (x_sq ε l)) ^ 2)
        (∑ j : Fin (K * M), ∑ l : Fin (K * M),
          2 * dotProduct (x_sq 0 j) (x_sq 0 l) *
            (if ((blockOf hM j).val = 0 ∧ (blockOf hM l).val = 1) ∨
                ((blockOf hM j).val = 1 ∧ (blockOf hM l).val = 0) then 2 else 0)) 0 :=
      HasDerivAt.fun_sum fun j _ => HasDerivAt.fun_sum fun l _ => by
        simpa using (hdot_d j l).fun_pow 2
    have hraw' : HasDerivAt (fun ε => frobSq (gramMatrix (x_sq ε)))
        (∑ j : Fin (K * M), ∑ l : Fin (K * M),
          2 * dotProduct (x_sq 0 j) (x_sq 0 l) *
            (if ((blockOf hM j).val = 0 ∧ (blockOf hM l).val = 1) ∨
                ((blockOf hM j).val = 1 ∧ (blockOf hM l).val = 0) then 2 else 0)) 0 := by
      simpa [frobSq, gramMatrix, Matrix.of_apply, dot_eq_dotProduct] using hraw
    refine hraw'.congr_deriv ?_
    refine Finset.sum_eq_zero fun j _ => Finset.sum_eq_zero fun l _ => ?_
    rw [hx0, hx0, blockSpin_dot]
    split_ifs with h1 h2
    · exfalso; rcases h2 with ⟨ha, hb⟩ | ⟨ha, hb⟩ <;> simp [h1] at ha hb <;> omega
    · simp
    · simp
    · simp
  have hfrob0 : frobSq (gramMatrix (x_sq 0)) = (K : ℝ) * (M : ℝ) ^ 2 := by
    have hfn : x_sq 0 = blockSpin hK hM := funext hx0
    rw [hfn]
    have hPR := (blockSpin_PR_and_S2 hK0 hK hM).1
    have htr : Matrix.trace (gramMatrix (blockSpin hK hM)) = ((K * M : ℕ) : ℝ) := by
      unfold Matrix.trace Matrix.diag gramMatrix
      simp only [Matrix.of_apply, dot_eq_dotProduct, blockSpin_dot, ↓reduceIte, Finset.sum_const,
        Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    unfold participationRatio at hPR
    rw [htr] at hPR
    have hfpos : frobSq (gramMatrix (blockSpin hK hM)) ≠ 0 := by
      intro h0; rw [h0, div_zero] at hPR; exact hKne hPR.symm
    rw [div_eq_iff hfpos] at hPR
    have hKpos : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hK0
    push_cast at hPR; nlinarith
  have hPR_d0 : HasDerivAt (fun ε => participationRatio (gramMatrix (x_sq ε))) 0 0 := by
    have hrew : (fun ε => participationRatio (gramMatrix (x_sq ε))) =
        fun ε => ((K * M : ℕ) : ℝ) ^ 2 / frobSq (gramMatrix (x_sq ε)) := by
      funext ε
      unfold participationRatio Matrix.trace Matrix.diag gramMatrix
      have h1 : ∀ j : Fin (K * M), dotProduct (x_sq ε j) (x_sq ε j) = 1 := fun j => hx_unit ε j
      simp only [Matrix.of_apply, dot_eq_dotProduct, h1, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul, mul_one]
    rw [hrew]
    have hdiv := (hasDerivAt_const (0 : ℝ) (((K * M : ℕ) : ℝ) ^ 2)).fun_div hfrob_d0
      (by rw [hfrob0]; positivity)
    refine hdiv.congr_deriv ?_; simp
  -- Derivative of nematicCov (x_sq ε) *ᵥ x_sq ε i at ε = 0 is (3 / K) • squeezeVec hM i!
  have hnem_d : ∀ a, HasDerivAt (fun ε => (nematicCov (x_sq ε) *ᵥ x_sq ε i) a)
      (((3 / (K : ℝ)) • squeezeVec hM i) a) 0 := by
    intro a
    have hrew : (fun ε => (nematicCov (x_sq ε) *ᵥ x_sq ε i) a) =
        fun ε => (1 / ((K * M : ℕ) : ℝ)) *
          ∑ j : Fin (K * M), dotProduct (x_sq ε i) (x_sq ε j) * x_sq ε j a :=
      funext fun ε => nematicCov_mulVec_eq (x_sq ε) (x_sq ε i) a
    rw [hrew]
    have hsum := (HasDerivAt.fun_sum (u := Finset.univ) fun j _ => (hdot_d i j).fun_mul (hxd j a)).const_mul (1 / ((K * M : ℕ) : ℝ))
    refine hsum.congr_deriv ?_
    simp_rw [hx0, blockSpin_dot]
    rw [sum_fin_KM_eq_blocks]
    simp_rw [blockOf_blockEquiv]
    have h0lt : (0 : ℕ) < K := hK0
    have h1lt : (1 : ℕ) < K := by omega
    have hib := (blockOf hM i).isLt
    have hi3 : (blockOf hM i).val < 3 := lt_of_lt_of_le hib hK
    set ci := (blockOf hM i).val
    have hinner : ∀ c : Fin K,
        (∑ r : Fin M,
          ((if (ci = 0 ∧ c.val = 1) ∨ (ci = 1 ∧ c.val = 0) then (2 : ℝ) else 0) *
              blockSpin hK hM (blockEquiv K M (c, r)) a +
            (if blockOf hM i = c then (1 : ℝ) else 0) * squeezeVec hM (blockEquiv K M (c, r)) a)) =
        (M : ℝ) * ((if (ci = 0 ∧ c.val = 1) ∨ (ci = 1 ∧ c.val = 0) then 2 else 0) *
            orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ a +
          (if blockOf hM i = c then
            (if c.val = 0 then orthAxis3 1 a else if c.val = 1 then orthAxis3 0 a else 0) else 0)) := by
      intro c
      have hconst : ∀ r : Fin M,
          blockSpin hK hM (blockEquiv K M (c, r)) a = orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ a ∧
          squeezeVec hM (blockEquiv K M (c, r)) a =
            (if c.val = 0 then orthAxis3 1 a else if c.val = 1 then orthAxis3 0 a else 0) := by
        intro r
        constructor
        · unfold blockSpin; simp [blockOf_blockEquiv]
        · unfold squeezeVec; simp only [blockOf_blockEquiv]; split_ifs <;> rfl
      simp_rw [fun r => (hconst r).1, fun r => (hconst r).2]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      by_cases hbc : blockOf hM i = c <;> simp [hbc]
    simp_rw [hinner]
    rw [← Finset.mul_sum]
    have hsum_c : (∑ c : Fin K,
        ((if (ci = 0 ∧ c.val = 1) ∨ (ci = 1 ∧ c.val = 0) then (2 : ℝ) else 0) *
            orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ a +
          (if blockOf hM i = c then
            (if c.val = 0 then orthAxis3 1 a else if c.val = 1 then orthAxis3 0 a else 0) else 0))) =
        3 * squeezeVec hM i a := by
      rw [Finset.sum_add_distrib]
      have hpart2 : (∑ c : Fin K, if blockOf hM i = c then
          (if c.val = 0 then orthAxis3 1 a else if c.val = 1 then orthAxis3 0 a else 0) else 0) =
          squeezeVec hM i a := by
        rw [Finset.sum_eq_single (blockOf hM i)]
        · rw [if_pos rfl]; unfold squeezeVec; split_ifs <;> rfl
        · intro c _ hne; exact if_neg (Ne.symm hne)
        · intro hc; exact absurd (Finset.mem_univ _) hc
      rw [hpart2]
      have hpart1 : (∑ c : Fin K,
          (if (ci = 0 ∧ c.val = 1) ∨ (ci = 1 ∧ c.val = 0) then (2 : ℝ) else 0) *
            orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ a) = 2 * squeezeVec hM i a := by
        unfold squeezeVec
        have hsq_a : (if (blockOf hM i).val = 0 then orthAxis3 1 else
            if (blockOf hM i).val = 1 then orthAxis3 0 else 0) a =
            if ci = 0 then orthAxis3 1 a else if ci = 1 then orthAxis3 0 a else 0 := by
          change (if ci = 0 then orthAxis3 1 else if ci = 1 then orthAxis3 0 else 0) a = _
          split_ifs <;> rfl
        rw [hsq_a]
        interval_cases ci
        · rw [Finset.sum_eq_single ⟨1, h1lt⟩]
          · simp
          · intro c _ hne
            have h1 : c.val ≠ 1 := fun hv => hne (Fin.ext hv)
            simp [h1]
          · intro h; exact absurd (Finset.mem_univ _) h
        · rw [Finset.sum_eq_single ⟨0, h0lt⟩]
          · simp
          · intro c _ hne
            have h0 : c.val ≠ 0 := fun hv => hne (Fin.ext hv)
            simp [h0]
          · intro h; exact absurd (Finset.mem_univ _) h
        · simp
      rw [hpart1]; ring
    rw [hsum_c]
    simp only [Pi.smul_apply, smul_eq_mul]
    push_cast; field_simp [hKne, hMne]
  have hspec_d : ∀ a, HasDerivAt (fun ε => spectralRepulsionField T_spec (x_sq ε) i a)
      (((-(12 * T_spec / ((K * M : ℕ) : ℝ))) • squeezeVec hM i) a) 0 := by
    intro a
    unfold spectralRepulsionField
    simp only [Pi.smul_apply, smul_eq_mul]
    have hcoeff : HasDerivAt
        (fun ε => -(4 * T_spec * participationRatio (gramMatrix (x_sq ε)) / ((K * M : ℕ) : ℝ))) 0 0 := by
      simpa using (((hPR_d0.const_mul (4 * T_spec)).div_const ((K * M : ℕ) : ℝ)).fun_neg)
    have hmul := hcoeff.fun_mul (hnem_d a)
    refine hmul.congr_deriv ?_
    have hPR0 : participationRatio (gramMatrix (x_sq 0)) = (K : ℝ) := by
      have hfn : x_sq 0 = blockSpin hK hM := funext hx0
      rw [hfn]; exact (blockSpin_PR_and_S2 hK0 hK hM).1
    rw [hPR0]
    simp only [Pi.smul_apply, smul_eq_mul]
    field_simp [hKne, hNne]; ring
  have hH_d : ∀ a, HasDerivAt
      (fun ε => specFreeField (completeGraph (K * M)) T_spec 0 (x_sq ε) (blockK hM k_star 0) i a)
      (((((M : ℝ) - 1) * k_star - 12 * T_spec / ((K * M : ℕ) : ℝ)) • squeezeVec hM i) a) 0 := by
    intro a
    unfold specFreeField effField
    simp only [Pi.add_apply, Pi.zero_apply, add_zero]
    have hbd : HasDerivAt (fun ε => siteField (completeGraph (K * M)) (blockK hM k_star 0) (x_sq ε) i a)
        ((((M : ℝ) - 1) * k_star) * squeezeVec hM i a) 0 := by
      simp_rw [hbond_eq]
      exact (hxd i a).const_mul (((M : ℝ) - 1) * k_star)
    refine (hbd.fun_add (hspec_d a)).congr_deriv ?_
    simp only [Pi.smul_apply, smul_eq_mul]; ring
  have hH0 : specFreeField (completeGraph (K * M)) T_spec 0 (x_sq 0) (blockK hM k_star 0) i =
      (((M : ℝ) - 1) * k_star - 4 * T_spec / ((K * M : ℕ) : ℝ)) • blockSpin hK hM i := by
    have hfn : x_sq 0 = blockSpin hK hM := funext hx0
    rw [hfn]
    unfold specFreeField effField
    rw [blockSpin_siteField hK hM k_star 0 i, blockSpin_specRepulsion hK0 hK hM T_spec i]
    ext a; simp; ring
  have htan := tangentProjVec_hasDerivAt_radial (x := fun ε => x_sq ε i)
    (H := fun ε => specFreeField (completeGraph (K * M)) T_spec 0 (x_sq ε) (blockK hM k_star 0) i)
    (blockSpin_unit hK hM i) (squeezeVec_orth hK hM i) (hx0 i) hH0 (hxd i) hH_d
  intro a
  refine (htan a).congr_deriv ?_
  have htv : tangentProjVec (blockSpin hK hM i)
      ((((M : ℝ) - 1) * k_star - 12 * T_spec / ((K * M : ℕ) : ℝ)) • squeezeVec hM i) =
      (((M : ℝ) - 1) * k_star - 12 * T_spec / ((K * M : ℕ) : ℝ)) • squeezeVec hM i := by
    unfold tangentProjVec
    rw [dotProduct_smul, dotProduct_comm, squeezeVec_orth hK hM i, smul_zero, zero_smul, sub_zero]
  rw [htv]
  simp only [Pi.sub_apply, Pi.smul_apply, smul_eq_mul]; ring

/-- Intra-organ mean-zero perturbation of Block 0 along axis `axis : Fin 3` (`axis ≠ 0`). -/
def block0SplitVec {K M : ℕ} (hM : 0 < M) (axis : Fin 3) (w : Fin M → ℝ) (i : Fin (K * M)) : Fin 3 → ℝ :=
  if (blockOf hM i).val = 0 then w ⟨i.val % M, Nat.mod_lt _ hM⟩ • orthAxis3 axis else 0

lemma block0SplitVec_orth {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M) (axis : Fin 3) (hax : axis ≠ 0)
    (w : Fin M → ℝ) (i : Fin (K * M)) :
    dotProduct (block0SplitVec hM axis w i) (blockSpin hK hM i) = 0 := by
  unfold block0SplitVec blockSpin
  split_ifs with h0
  · rw [smul_dotProduct, orthAxis3_dot]
    have hne : axis ≠ ⟨(blockOf hM i).val, lt_of_lt_of_le (blockOf hM i).isLt hK⟩ := by
      intro heq; apply hax; exact Fin.ext (by simpa [h0] using congrArg Fin.val heq)
    simp [hne]
  · simp

private lemma blockSpin_intra_linearization {K M : ℕ} (hK0 : 0 < K) (hK : K ≤ 3) (hM : 0 < M)
    (axis : Fin 3) (hax : axis ≠ 0) (T_spec k_star : ℝ)
    (w : Fin M → ℝ) (hw_zero : ∑ r : Fin M, w r = 0) :
    let x_in : ℝ → Fin (K * M) → Fin 3 → ℝ :=
      fun ε i => sphCurve (blockSpin hK hM i) (block0SplitVec hM axis w i) ε
    let lam : ℝ := if axis.val < K then -(M : ℝ) * k_star
      else 4 * T_spec / ((K * M : ℕ) : ℝ) - (M : ℝ) * k_star
    ∀ i a, HasDerivAt
      (fun ε => tangentProjVec (x_in ε i)
        (specFreeField (completeGraph (K * M)) T_spec 0 (x_in ε) (blockK hM k_star 0) i) a)
      ((lam • block0SplitVec hM axis w i) a) 0 := by
  intro x_in lam i
  have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK0.ne'
  have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM.ne'
  have hNne : ((K * M : ℕ) : ℝ) ≠ 0 := by push_cast; exact mul_ne_zero hKne hMne
  have hx0 : ∀ j, x_in 0 j = blockSpin hK hM j := fun j => sphCurve_zero _ _
  have hx_unit : ∀ ε j, vecNormSq (x_in ε j) = 1 := fun ε j =>
    sphCurve_unit (blockSpin_unit hK hM j) (block0SplitVec_orth hK hM axis hax w j) ε
  have hxd : ∀ j a, HasDerivAt (fun ε => x_in ε j a) (block0SplitVec hM axis w j a) 0 := fun j a => by
    have := sphCurve_hasDerivAt (blockSpin hK hM j) (block0SplitVec hM axis w j) 0 a
    rwa [sphCurveDeriv_zero] at this
  have hmod_blockEquiv : ∀ (c : Fin K) (r : Fin M), (blockEquiv K M (c, r)).val % M = r.val :=
    mod_blockEquiv
  -- Derivative of intra-block bond field at ε = 0 is -k_star • block0SplitVec hM axis w i
  have hbond_d : ∀ a, HasDerivAt
      (fun ε => siteField (completeGraph (K * M)) (blockK hM k_star 0) (x_in ε) i a)
      ((-k_star • block0SplitVec hM axis w i) a) 0 := by
    intro a
    have hrew : (fun ε => siteField (completeGraph (K * M)) (blockK hM k_star 0) (x_in ε) i a) =
        fun ε => ∑ j : Fin (K * M),
          if i ≠ j ∧ blockOf hM i = blockOf hM j then k_star * x_in ε j a else 0 := by
      funext ε
      rw [siteField_completeGraph]
      simp only [Finset.sum_apply]
      refine Finset.sum_congr rfl fun j _ => ?_
      by_cases hne : i ≠ j
      · rw [dif_pos hne]
        simp only [Pi.smul_apply, smul_eq_mul]
        have hiff : (blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne))) =
            blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne)))) ↔
            blockOf hM i = blockOf hM j := by
          unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]; split_ifs <;> simp [eq_comm]
        unfold blockK
        by_cases hb : blockOf hM i = blockOf hM j
        · rw [if_pos (hiff.mpr hb), if_pos ⟨hne, hb⟩]
        · rw [if_neg (mt hiff.mp hb), if_neg (fun h => hb h.2), zero_mul]
      · rw [dif_neg hne]; simp [hne]
    rw [hrew]
    have hraw := HasDerivAt.fun_sum (u := Finset.univ) fun j _ =>
      show HasDerivAt (fun ε => if i ≠ j ∧ blockOf hM i = blockOf hM j then k_star * x_in ε j a else 0)
        (if i ≠ j ∧ blockOf hM i = blockOf hM j then k_star * block0SplitVec hM axis w j a else 0) 0 by
        split_ifs
        · exact (hxd j a).const_mul k_star
        · exact hasDerivAt_const 0 0
    refine hraw.congr_deriv ?_
    have hsum_block : (∑ j : Fin (K * M),
        if blockOf hM j = blockOf hM i then k_star * block0SplitVec hM axis w j a else 0) = 0 := by
      rw [sum_fin_KM_eq_blocks]
      simp_rw [blockOf_blockEquiv]
      rw [Finset.sum_eq_single (blockOf hM i)]
      · simp only [↓reduceIte]
        unfold block0SplitVec
        by_cases h0 : (blockOf hM i).val = 0
        · simp only [blockOf_blockEquiv, h0, ↓reduceIte, Pi.smul_apply, smul_eq_mul]
          have hpull : (∑ r : Fin M, k_star * (w ⟨(blockEquiv K M (blockOf hM i, r)).val % M, Nat.mod_lt _ hM⟩ *
              orthAxis3 axis a)) = (k_star * orthAxis3 axis a) * ∑ r : Fin M, w r := by
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun r _ => ?_
            have hidx : (⟨(blockEquiv K M (blockOf hM i, r)).val % M, Nat.mod_lt _ hM⟩ : Fin M) = r :=
              Fin.ext (hmod_blockEquiv _ _)
            rw [hidx]; ring
          rw [hpull, hw_zero, mul_zero]
        · simp only [blockOf_blockEquiv, h0, ↓reduceIte, Pi.zero_apply, mul_zero,
            Finset.sum_const_zero]
      · intro c _ hne; exact Finset.sum_eq_zero fun _ _ => if_neg hne
      · intro hc; exact absurd (Finset.mem_univ _) hc
    have hsplit : (∑ j : Fin (K * M),
        if i ≠ j ∧ blockOf hM i = blockOf hM j then k_star * block0SplitVec hM axis w j a else 0) +
        k_star * block0SplitVec hM axis w i a =
        ∑ j : Fin (K * M), if blockOf hM j = blockOf hM i then k_star * block0SplitVec hM axis w j a else 0 := by
      have hite : ∀ j : Fin (K * M),
          (if blockOf hM j = blockOf hM i then k_star * block0SplitVec hM axis w j a else 0) =
          (if i ≠ j ∧ blockOf hM i = blockOf hM j then k_star * block0SplitVec hM axis w j a else 0) +
          (if i = j then k_star * block0SplitVec hM axis w j a else 0) := by
        intro j; by_cases h1 : i = j
        · subst h1; simp
        · by_cases h2 : blockOf hM j = blockOf hM i
          · simp [h1, h2]
          · simp [h1, h2, Ne.symm h2]
      conv_rhs => rw [Finset.sum_congr rfl fun j _ => hite j, Finset.sum_add_distrib]
      simp [Finset.sum_ite_eq]
    rw [hsum_block] at hsplit
    simp only [Pi.smul_apply, smul_eq_mul]; linarith
  -- Dot products derivative at ε = 0:
  have hdot_d : ∀ j l, HasDerivAt (fun ε => dotProduct (x_in ε j) (x_in ε l))
      ((if (blockOf hM j).val = 0 ∧ (blockOf hM l).val = axis.val then
          w ⟨j.val % M, Nat.mod_lt _ hM⟩ else 0) +
       (if (blockOf hM l).val = 0 ∧ (blockOf hM j).val = axis.val then
          w ⟨l.val % M, Nat.mod_lt _ hM⟩ else 0)) 0 := by
    intro j l
    have hcoord : ∀ b : Fin 3, HasDerivAt (fun ε => x_in ε j b * x_in ε l b)
        (block0SplitVec hM axis w j b * blockSpin hK hM l b +
          blockSpin hK hM j b * block0SplitVec hM axis w l b) 0 := fun b => by
      simpa [hx0] using (hxd j b).fun_mul (hxd l b)
    refine (HasDerivAt.fun_sum fun b _ => hcoord b).congr_deriv ?_
    rw [Finset.sum_add_distrib]
    change dotProduct (block0SplitVec hM axis w j) (blockSpin hK hM l) +
      dotProduct (blockSpin hK hM j) (block0SplitVec hM axis w l) = _
    congr 1
    · unfold block0SplitVec blockSpin
      by_cases h0 : (blockOf hM j).val = 0
      · by_cases hl : (blockOf hM l).val = axis.val
        · rw [if_pos h0, if_pos ⟨h0, hl⟩, smul_dotProduct, orthAxis3_dot, smul_eq_mul]
          have hEq : axis = ⟨(blockOf hM l).val, lt_of_lt_of_le (blockOf hM l).isLt hK⟩ :=
            Fin.ext hl.symm
          simp [hEq]
        · rw [if_pos h0, if_neg (fun h => hl h.2), smul_dotProduct, orthAxis3_dot, smul_eq_mul]
          have hNe : axis ≠ ⟨(blockOf hM l).val, lt_of_lt_of_le (blockOf hM l).isLt hK⟩ :=
            fun heq => hl (congrArg Fin.val heq).symm
          simp [hNe]
      · rw [if_neg h0, if_neg (fun h => h0 h.1), zero_dotProduct]
    · unfold block0SplitVec blockSpin
      by_cases h0 : (blockOf hM l).val = 0
      · by_cases hj : (blockOf hM j).val = axis.val
        · rw [if_pos h0, if_pos ⟨h0, hj⟩, dotProduct_smul, orthAxis3_dot, smul_eq_mul]
          have hEq : (⟨(blockOf hM j).val, lt_of_lt_of_le (blockOf hM j).isLt hK⟩ : Fin 3) = axis :=
            Fin.ext hj
          simp [hEq]
        · rw [if_pos h0, if_neg (fun h => hj h.2), dotProduct_smul, orthAxis3_dot, smul_eq_mul]
          have hNe : (⟨(blockOf hM j).val, lt_of_lt_of_le (blockOf hM j).isLt hK⟩ : Fin 3) ≠ axis :=
            fun heq => hj (congrArg Fin.val heq)
          simp [hNe]
      · rw [if_neg h0, if_neg (fun h => h0 h.1), dotProduct_zero]
  -- frobSq derivative at ε = 0 is 0 (dot at 0 is 0 whenever block j ≠ block l; when block j = block l, both ifs are false since axis ≠ 0!)
  have hfrob_d0 : HasDerivAt (fun ε => frobSq (gramMatrix (x_in ε))) 0 0 := by
    have hraw : HasDerivAt (fun ε => ∑ j : Fin (K * M), ∑ l : Fin (K * M),
        (dotProduct (x_in ε j) (x_in ε l)) ^ 2)
        (∑ j : Fin (K * M), ∑ l : Fin (K * M),
          2 * dotProduct (x_in 0 j) (x_in 0 l) *
            ((if (blockOf hM j).val = 0 ∧ (blockOf hM l).val = axis.val then
                w ⟨j.val % M, Nat.mod_lt _ hM⟩ else 0) +
             (if (blockOf hM l).val = 0 ∧ (blockOf hM j).val = axis.val then
                w ⟨l.val % M, Nat.mod_lt _ hM⟩ else 0))) 0 :=
      HasDerivAt.fun_sum fun j _ => HasDerivAt.fun_sum fun l _ => by
        simpa using (hdot_d j l).fun_pow 2
    have hraw' : HasDerivAt (fun ε => frobSq (gramMatrix (x_in ε)))
        (∑ j : Fin (K * M), ∑ l : Fin (K * M),
          2 * dotProduct (x_in 0 j) (x_in 0 l) *
            ((if (blockOf hM j).val = 0 ∧ (blockOf hM l).val = axis.val then
                w ⟨j.val % M, Nat.mod_lt _ hM⟩ else 0) +
             (if (blockOf hM l).val = 0 ∧ (blockOf hM j).val = axis.val then
                w ⟨l.val % M, Nat.mod_lt _ hM⟩ else 0))) 0 := by
      simpa [frobSq, gramMatrix, Matrix.of_apply, dot_eq_dotProduct] using hraw
    refine hraw'.congr_deriv ?_
    refine Finset.sum_eq_zero fun j _ => Finset.sum_eq_zero fun l _ => ?_
    rw [hx0, hx0, blockSpin_dot]
    by_cases hb : blockOf hM j = blockOf hM l
    · rw [if_pos hb]
      have hne1 : ¬ ((blockOf hM j).val = 0 ∧ (blockOf hM l).val = axis.val) := by
        rintro ⟨h1, h2⟩; rw [hb] at h1; exact hax (Fin.ext (by omega))
      have hne2 : ¬ ((blockOf hM l).val = 0 ∧ (blockOf hM j).val = axis.val) := by
        rintro ⟨h1, h2⟩; rw [hb] at h2; exact hax (Fin.ext (by omega))
      simp [hne1, hne2]
    · simp [hb]
  have hfrob0 : frobSq (gramMatrix (x_in 0)) = (K : ℝ) * (M : ℝ) ^ 2 := by
    have hfn : x_in 0 = blockSpin hK hM := funext hx0
    rw [hfn]
    have hPR := (blockSpin_PR_and_S2 hK0 hK hM).1
    have htr : Matrix.trace (gramMatrix (blockSpin hK hM)) = ((K * M : ℕ) : ℝ) := by
      unfold Matrix.trace Matrix.diag gramMatrix
      simp only [Matrix.of_apply, dot_eq_dotProduct, blockSpin_dot, ↓reduceIte, Finset.sum_const,
        Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    unfold participationRatio at hPR
    rw [htr] at hPR
    have hfpos : frobSq (gramMatrix (blockSpin hK hM)) ≠ 0 := by
      intro h0; rw [h0, div_zero] at hPR; exact hKne hPR.symm
    rw [div_eq_iff hfpos] at hPR
    have hKpos : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hK0
    push_cast at hPR; nlinarith
  have hPR_d0 : HasDerivAt (fun ε => participationRatio (gramMatrix (x_in ε))) 0 0 := by
    have hrew : (fun ε => participationRatio (gramMatrix (x_in ε))) =
        fun ε => ((K * M : ℕ) : ℝ) ^ 2 / frobSq (gramMatrix (x_in ε)) := by
      funext ε
      unfold participationRatio Matrix.trace Matrix.diag gramMatrix
      have h1 : ∀ j : Fin (K * M), dotProduct (x_in ε j) (x_in ε j) = 1 := fun j => hx_unit ε j
      simp only [Matrix.of_apply, dot_eq_dotProduct, h1, Finset.sum_const, Finset.card_univ,
        Fintype.card_fin, nsmul_eq_mul, mul_one]
    rw [hrew]
    have hdiv := (hasDerivAt_const (0 : ℝ) (((K * M : ℕ) : ℝ) ^ 2)).fun_div hfrob_d0
      (by rw [hfrob0]; positivity)
    refine hdiv.congr_deriv ?_; simp
  -- Derivative of nematicCov (x_in ε) *ᵥ x_in ε i at ε = 0:
  -- = (1 / K) • block0SplitVec hM axis w i if axis.val < K (cancelling!), else 0!
  have hnem_d : ∀ a, HasDerivAt (fun ε => (nematicCov (x_in ε) *ᵥ x_in ε i) a)
      (((if axis.val < K then (1 / (K : ℝ)) else 0) • block0SplitVec hM axis w i) a) 0 := by
    intro a
    have hrew : (fun ε => (nematicCov (x_in ε) *ᵥ x_in ε i) a) =
        fun ε => (1 / ((K * M : ℕ) : ℝ)) *
          ∑ j : Fin (K * M), dotProduct (x_in ε i) (x_in ε j) * x_in ε j a :=
      funext fun ε => nematicCov_mulVec_eq (x_in ε) (x_in ε i) a
    rw [hrew]
    have hsum := (HasDerivAt.fun_sum (u := Finset.univ) fun j _ => (hdot_d i j).fun_mul (hxd j a)).const_mul (1 / ((K * M : ℕ) : ℝ))
    refine hsum.congr_deriv ?_
    simp_rw [hx0, blockSpin_dot]
    -- Second term ∑_j (if block i = block j then 1 else 0) * block0SplitVec j a = 0 (because ∑ w = 0!)
    have hpart2 : (∑ j : Fin (K * M),
        (if blockOf hM i = blockOf hM j then (1 : ℝ) else 0) * block0SplitVec hM axis w j a) = 0 := by
      rw [sum_fin_KM_eq_blocks]
      simp_rw [blockOf_blockEquiv]
      rw [Finset.sum_eq_single (blockOf hM i)]
      · simp only [↓reduceIte, one_mul]
        unfold block0SplitVec
        by_cases h0 : (blockOf hM i).val = 0
        · simp only [blockOf_blockEquiv, h0, ↓reduceIte, Pi.smul_apply, smul_eq_mul]
          have hpull : (∑ r : Fin M, w ⟨(blockEquiv K M (blockOf hM i, r)).val % M, Nat.mod_lt _ hM⟩ * orthAxis3 axis a) =
              (∑ r : Fin M, w r) * orthAxis3 axis a := by
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun r _ => ?_
            have hidx : (⟨(blockEquiv K M (blockOf hM i, r)).val % M, Nat.mod_lt _ hM⟩ : Fin M) = r :=
              Fin.ext (hmod_blockEquiv _ _)
            rw [hidx]
          rw [hpull, hw_zero, zero_mul]
        · simp [blockOf_blockEquiv, h0]
      · intro c _ hne; exact Finset.sum_eq_zero fun _ _ => by simp [Ne.symm hne]
      · intro hc; exact absurd (Finset.mem_univ _) hc
    -- First term: ∑_j (if block i = 0 ∧ block j = axis then w_i else 0) * blockSpin j a +
    --             ∑_j (if block j = 0 ∧ block i = axis then w_j else 0) * blockSpin j a
    -- The second piece sums w_j over Block 0 = 0!
    -- The first piece is M * w_i * orthAxis3 axis a when block i = 0 ∧ axis < K, else 0!
    have hsplit : (∑ j : Fin (K * M),
        (((if (blockOf hM i).val = 0 ∧ (blockOf hM j).val = axis.val then
            w ⟨i.val % M, Nat.mod_lt _ hM⟩ else 0) +
          (if (blockOf hM j).val = 0 ∧ (blockOf hM i).val = axis.val then
            w ⟨j.val % M, Nat.mod_lt _ hM⟩ else 0)) * blockSpin hK hM j a +
          (if blockOf hM i = blockOf hM j then (1 : ℝ) else 0) * block0SplitVec hM axis w j a)) =
        (if axis.val < K then (M : ℝ) else 0) * block0SplitVec hM axis w i a := by
      rw [Finset.sum_add_distrib, hpart2, add_zero]
      simp_rw [add_mul, Finset.sum_add_distrib]
      have htermB : (∑ j : Fin (K * M),
          (if (blockOf hM j).val = 0 ∧ (blockOf hM i).val = axis.val then
            w ⟨j.val % M, Nat.mod_lt _ hM⟩ else 0) * blockSpin hK hM j a) = 0 := by
        rw [sum_fin_KM_eq_blocks]
        simp_rw [blockOf_blockEquiv]
        rw [Finset.sum_eq_single ⟨0, hK0⟩]
        · by_cases hi : (blockOf hM i).val = axis.val
          · simp only [hi, and_self, ↓reduceIte]
            have hconst : ∀ r : Fin M, blockSpin hK hM (blockEquiv K M (⟨0, hK0⟩, r)) a =
                orthAxis3 0 a := fun r => by unfold blockSpin; simp [blockOf_blockEquiv]
            simp_rw [hconst]
            have hpull : (∑ r : Fin M, w ⟨(blockEquiv K M (⟨0, hK0⟩, r)).val % M, Nat.mod_lt _ hM⟩ * orthAxis3 0 a) =
                (∑ r : Fin M, w r) * orthAxis3 0 a := by
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun r _ => ?_
              have hidx : (⟨(blockEquiv K M (⟨0, hK0⟩, r)).val % M, Nat.mod_lt _ hM⟩ : Fin M) = r :=
                Fin.ext (hmod_blockEquiv _ _)
              rw [hidx]
            rw [hpull, hw_zero, zero_mul]
          · simp [hi]
        · intro c _ hne
          have hc0 : c.val ≠ 0 := fun hv => hne (Fin.ext hv)
          exact Finset.sum_eq_zero fun _ _ => by simp [hc0]
        · intro hc; exact absurd (Finset.mem_univ _) hc
      rw [htermB, add_zero]
      rw [sum_fin_KM_eq_blocks]
      simp_rw [blockOf_blockEquiv]
      by_cases haxK : axis.val < K
      · rw [if_pos haxK]
        rw [Finset.sum_eq_single ⟨axis.val, haxK⟩]
        · unfold block0SplitVec
          by_cases hi0 : (blockOf hM i).val = 0
          · simp only [hi0, and_self, ↓reduceIte, Pi.smul_apply, smul_eq_mul]
            have hconst : ∀ r : Fin M, blockSpin hK hM (blockEquiv K M (⟨axis.val, haxK⟩, r)) a =
                orthAxis3 axis a := fun r => by unfold blockSpin; simp [blockOf_blockEquiv]
            simp_rw [hconst]
            simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
          · simp [hi0]
        · intro c _ hne
          have hcv : c.val ≠ axis.val := fun hv => hne (Fin.ext hv)
          exact Finset.sum_eq_zero fun _ _ => by simp [hcv]
        · intro hc; exact absurd (Finset.mem_univ _) hc
      · rw [if_neg haxK, zero_mul]
        refine Finset.sum_eq_zero fun c _ => Finset.sum_eq_zero fun _ _ => ?_
        have hcv : c.val ≠ axis.val := fun hv => haxK (hv ▸ c.isLt)
        simp [hcv]
    rw [hsplit]
    simp only [Pi.smul_apply, smul_eq_mul]
    by_cases haxK : axis.val < K
    · rw [if_pos haxK, if_pos haxK]; push_cast; field_simp [hKne, hMne]
    · rw [if_neg haxK, if_neg haxK]; simp
  have hspec_d : ∀ a, HasDerivAt (fun ε => spectralRepulsionField T_spec (x_in ε) i a)
      (((if axis.val < K then -(4 * T_spec / ((K * M : ℕ) : ℝ)) else 0) •
        block0SplitVec hM axis w i) a) 0 := by
    intro a
    unfold spectralRepulsionField
    simp only [Pi.smul_apply, smul_eq_mul]
    have hcoeff : HasDerivAt
        (fun ε => -(4 * T_spec * participationRatio (gramMatrix (x_in ε)) / ((K * M : ℕ) : ℝ))) 0 0 := by
      simpa using (((hPR_d0.const_mul (4 * T_spec)).div_const ((K * M : ℕ) : ℝ)).fun_neg)
    have hmul := hcoeff.fun_mul (hnem_d a)
    refine hmul.congr_deriv ?_
    have hPR0 : participationRatio (gramMatrix (x_in 0)) = (K : ℝ) := by
      have hfn : x_in 0 = blockSpin hK hM := funext hx0
      rw [hfn]; exact (blockSpin_PR_and_S2 hK0 hK hM).1
    rw [hPR0]
    simp only [Pi.smul_apply, smul_eq_mul]
    split_ifs <;> (field_simp [hKne, hNne]; ring)
  have hH_d : ∀ a, HasDerivAt
      (fun ε => specFreeField (completeGraph (K * M)) T_spec 0 (x_in ε) (blockK hM k_star 0) i a)
      (((-k_star + if axis.val < K then -(4 * T_spec / ((K * M : ℕ) : ℝ)) else 0) •
        block0SplitVec hM axis w i) a) 0 := by
    intro a
    unfold specFreeField effField
    simp only [Pi.add_apply, Pi.zero_apply, add_zero]
    refine ((hbond_d a).fun_add (hspec_d a)).congr_deriv ?_
    simp only [Pi.smul_apply, smul_eq_mul]; ring
  have hH0 : specFreeField (completeGraph (K * M)) T_spec 0 (x_in 0) (blockK hM k_star 0) i =
      (((M : ℝ) - 1) * k_star - 4 * T_spec / ((K * M : ℕ) : ℝ)) • blockSpin hK hM i := by
    have hfn : x_in 0 = blockSpin hK hM := funext hx0
    rw [hfn]
    unfold specFreeField effField
    rw [blockSpin_siteField hK hM k_star 0 i, blockSpin_specRepulsion hK0 hK hM T_spec i]
    ext a; simp; ring
  have htan := tangentProjVec_hasDerivAt_radial (x := fun ε => x_in ε i)
    (H := fun ε => specFreeField (completeGraph (K * M)) T_spec 0 (x_in ε) (blockK hM k_star 0) i)
    (blockSpin_unit hK hM i) (block0SplitVec_orth hK hM axis hax w i) (hx0 i) hH0 (hxd i) hH_d
  intro a
  refine (htan a).congr_deriv ?_
  have htv : tangentProjVec (blockSpin hK hM i)
      ((-k_star + if axis.val < K then -(4 * T_spec / ((K * M : ℕ) : ℝ)) else 0) •
        block0SplitVec hM axis w i) =
      (-k_star + if axis.val < K then -(4 * T_spec / ((K * M : ℕ) : ℝ)) else 0) •
        block0SplitVec hM axis w i := by
    unfold tangentProjVec
    rw [dotProduct_smul, dotProduct_comm, block0SplitVec_orth hK hM axis hax w i, smul_zero,
      zero_smul, sub_zero]
  rw [htv]
  simp only [lam, Pi.sub_apply, Pi.smul_apply, smul_eq_mul]
  split_ifs <;> ring

/-- `180°` inversion shock on Organ 0 (`e₀ ↦ -e₀`), leaving all unshocked organs `c ≠ 0` unchanged. -/
def flipBlock0Spin {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M) (i : Fin (K * M)) : Fin 3 → ℝ :=
  if (blockOf hM i).val = 0 then -(blockSpin hK hM i) else blockSpin hK hM i

lemma flipBlock0Spin_unit {K M : ℕ} (hK : K ≤ 3) (hM : 0 < M) (i : Fin (K * M)) :
    vecNormSq (flipBlock0Spin hK hM i) = 1 := by
  unfold flipBlock0Spin
  split_ifs
  · unfold vecNormSq; rw [neg_dotProduct, dotProduct_neg, neg_neg]; exact blockSpin_unit hK hM i
  · exact blockSpin_unit hK hM i

/-- Effective block class after displacing site `0` (in Block 0) onto Block 1's axis `e₁`. -/
def swapClass {K M : ℕ} (hK2 : 2 ≤ K) (hM : 0 < M) (i : Fin (K * M)) : Fin K :=
  if i.val = 0 then ⟨1, by omega⟩ else blockOf hM i

/-- Single-member swap perturbation placing site `0` (originally in Block 0 at `e₀`) onto Block 1's axis `e₁`,
leaving all other sites unchanged. -/
def swapMember0To1 {K M : ℕ} (hK2 : 2 ≤ K) (hK : K ≤ 3) (hM : 0 < M) (i : Fin (K * M)) : Fin 3 → ℝ :=
  orthAxis3 ⟨(swapClass hK2 hM i).val, lt_of_lt_of_le (swapClass hK2 hM i).isLt hK⟩

lemma swapMember0To1_unit {K M : ℕ} (hK2 : 2 ≤ K) (hK : K ≤ 3) (hM : 0 < M) (i : Fin (K * M)) :
    vecNormSq (swapMember0To1 hK2 hK hM i) = 1 :=
  orthAxis3_unit _

lemma swapMember0To1_dot {K M : ℕ} (hK2 : 2 ≤ K) (hK : K ≤ 3) (hM : 0 < M) (i j : Fin (K * M)) :
    dotProduct (swapMember0To1 hK2 hK hM i) (swapMember0To1 hK2 hK hM j) =
      if swapClass hK2 hM i = swapClass hK2 hM j then 1 else 0 := by
  unfold swapMember0To1
  rw [orthAxis3_dot]
  have hiff : (⟨(swapClass hK2 hM i).val, lt_of_lt_of_le (swapClass hK2 hM i).isLt hK⟩ : Fin 3) =
      ⟨(swapClass hK2 hM j).val, lt_of_lt_of_le (swapClass hK2 hM j).isLt hK⟩ ↔
      swapClass hK2 hM i = swapClass hK2 hM j := by
    simp [Fin.ext_iff]
  simp [hiff]

/-- Memoryless instantaneous wiring control `k_mem(e) = k_* · max(⟨x_src, x_dst⟩, 0)`. -/
def memlessK {N : ℕ} (k_star : ℝ) (x : Fin N → Fin 3 → ℝ) (e : Fin (strictPairs N).card) : ℝ :=
  k_star * max (dotProduct (x ((completeGraph N).src e)) (x ((completeGraph N).dst e))) 0

/-- Discrete iterated `Spine.clr` trajectory at arbitrary alignment `c ∈ [-1, 1]`. -/
def spineAlignedTraj (η r c : ℝ) (T : ℕ) (k₀ : ℝ) : ℝ :=
  (fun k => k + Spine.clr η r⁻¹ (Real.arccos c) k)^[T] k₀

private lemma spineAligned_revisability {η r c : ℝ} (hη : 0 < η) (hr : 0 < r)
    (hstep : η ≤ r / 2) (hcl : 4 / r < c) (hcu : c ≤ 1) :
    Spine.clr η r⁻¹ (Real.arccos c) 0 = 0 ∧
    ∃! k_br : ℝ, 0 < k_br ∧ Spine.clr η r⁻¹ (Real.arccos c) k_br = 0 ∧
      ∀ k_seed : ℝ, 0 < k_seed → k_seed < k_br →
        0 < Spine.clr η r⁻¹ (Real.arccos c) k_seed ∧
        (∀ T : ℕ, spineAlignedTraj η r c T k_seed < spineAlignedTraj η r c (T + 1) k_seed ∧
          spineAlignedTraj η r c (T + 1) k_seed < k_br) ∧
        Tendsto (fun T : ℕ => spineAlignedTraj η r c T k_seed) atTop (nhds k_br) := by
  have hcpos : 0 < c := lt_trans (by positivity) hcl
  have hcos : Real.cos (Real.arccos c) = c := Real.cos_arccos (by linarith) hcu
  have h0 : Spine.clr η r⁻¹ (Real.arccos c) 0 = 0 := by
    unfold Spine.clr; rw [Foundation.Rung0.R0_zero]; ring
  have hcr : 4 < c * r := by rwa [div_lt_iff₀ hr] at hcl
  have hre : (0 : ℝ) < c * r := by positivity
  -- Reuse `cliffordCLR_U1_existsUnique_iff` at effective coordination `r_eff = c * r` and `η_eff = η * c`!
  have hηc : 0 < η * c := mul_pos hη hcpos
  have hexu := (cliffordCLR_U1_existsUnique_iff hηc hre).mpr hcr
  obtain ⟨k_br, ⟨hk_pos, hk_u1⟩, hk_uniq⟩ := hexu
  have hclr_eq : ∀ k : ℝ, Spine.clr η r⁻¹ (Real.arccos c) k =
      Spine.clr (η * c) (1 / (c * r)) 0 k := by
    intro k
    unfold Spine.clr
    rw [hcos, Real.cos_zero, mul_one]
    field_simp [hr.ne', hcpos.ne']
  have hk_clr : Spine.clr η r⁻¹ (Real.arccos c) k_br = 0 := by
    rw [hclr_eq, ← cliffordCLR_U1_eq_spine_clr]; exact hk_u1
  have hstep_eff : η * c ≤ (c * r) / 2 := by nlinarith
  have hnode13 := spine_clr_self_echo_latching_and_reafferent_cut_invariance.1 (η * c) (c * r)
    hηc hcr hstep_eff
  obtain ⟨Kstar, ⟨hKs_pos, hKs_clr, _, hKs_conv⟩, _⟩ := hnode13
  have hKs_eq : Kstar = k_br :=
    hk_uniq Kstar ⟨hKs_pos, by rwa [cliffordCLR_U1_eq_spine_clr]⟩
  rw [hKs_eq] at hKs_conv
  have htraj_eq : ∀ k₀ T, spineAlignedTraj η r c T k₀ = spineSelfEchoTraj (η * c) (c * r) T k₀ := by
    intro k₀ T
    unfold spineAlignedTraj spineSelfEchoTraj spineSelfEchoStep
    congr 1; funext k; rw [hclr_eq k]
  refine ⟨h0, k_br, ⟨hk_pos, hk_clr, fun k_seed hks hlt => ?_⟩, ?_⟩
  · have hconv := hKs_conv k_seed hks
    have hinc := hconv.2.1 hlt
    have hpos_step : 0 < Spine.clr η r⁻¹ (Real.arccos c) k_seed := by
      have h01 := (hinc 0).1
      rw [← htraj_eq k_seed 0, ← htraj_eq k_seed 1] at h01
      simp only [spineAlignedTraj, Function.iterate_zero, Function.iterate_one, id_eq] at h01
      linarith
    refine ⟨hpos_step, fun T => by simpa only [htraj_eq] using hinc T,
      by simpa only [htraj_eq] using hconv.2.2.2⟩
  · rintro k' ⟨hk'_pos, hk'_clr, _⟩
    exact hk_uniq k' ⟨hk'_pos, by rw [cliffordCLR_U1_eq_spine_clr, ← hclr_eq]; exact hk'_clr⟩

/-- **Node 2 (`living_sheet_carved_neighborhoods_shock_quarantine_and_revisability`, `.rooted`,
`spine_law_strict`):**
On an undifferentiated complete living sheet `completeGraph (K * M)` (`K ∈ {2, 3}`, `M ≥ 2`, `r > 4`,
`Spine.clr 1 r⁻¹ 0 k_* = 0`), separates living carved neighborhoods (`k_intra = k_*`, `k_inter = 0`)
from frozen-`K` controls (`k_intra = k_inter ≡ k_*`), separates forced (`β > 0`) vs. neutral
(`T_spec = 0, β = 0`) vs. Regime II directional (`0 < T_spec < (K M)² k_* / (4 K)`) vs. Regime III
saturated (`K = 3`, all `T_spec > 0`) stability along tested mode families (`K ∈ {2, 3}`, `D = 3`,
fixed `k`, `h = 0`, modulo global rotations), proves conditional ideal-wall (`h = 0`) AND uniform
finite-time residual-wall `180°` shock quarantine, separates persistent-wiring vs. memoryless
member-swap expression, and proves continuous fixed-`c = 0` cooling, instantaneous positive drift,
and fixed-alignment discrete `ℕ`-iteration `Spine.clr` revisability (honestly contrasting against
the absorbing `k = 0` rest point):
1. **Ideal Carved Living Equilibrium vs. Frozen-`K` Failure (`K ∈ {2, 3}`, `M ≥ 2`, `T_spec ≥ 0`, `β ≥ 0`):**
   - Ideal living (`k_inter = 0`): zero `Spine.clr` drift on every edge, zero `specFreeField` tangent force
     on every site (including `T_spec = 0, β = 0` neutral persistence AND `β > 0` forced specialization),
     `PR = K`, `S₂ = log K`, Maxwell Node 7 Stationary Ignorance wall decay on `|c| ≤ 4/r`, and exact
     continuous exponential cooling `k₀ exp(-2 η t / r) → 0` at fixed `c = 0`;
   - Frozen-`K` control (`k_inter = k_*`): NOT an equilibrium (`‖P^⊥ H_frozen‖² = (K - 1) M² k_*² > 0`)
     and strictly lower `s2SpectralFreeCap` by exact wasted maintenance
     `((K * (K - 1) / 2) * M²) * profileCost0 r0Profile r k_* > 0`.
2. **Exact Second-Derivative & Linearized-Velocity Directional Stability (Tested Mode Families, Fixed `k`, `h = 0`):**
   - Angle squeezing (`K ∈ {2, 3}`): `F''(0) = -(16 T_spec / K)`, velocity eigenvalue `-(8 α T_spec / (K M))`
     (strictly restoring for `T_spec > 0`, neutral `= 0` at `T_spec = 0`);
   - Unused-axis intra-organ split (`K = 2`, `e₂`): `F''(0) = (4 T_spec / (2 M) - M k_*) ∑ w_r²`
     (strictly `< 0` in the window `T_spec < M² k_* / 2 = N² k_* / (4 K)` for this tested split family;
     full coupled nonlinear local stability and basin selection remain open bridges);
   - Saturated intra-organ split (`K = D = 3`, `e₁`): exact spectral cancellation `S₂'' = 0` yielding
     `F''(0) = -(M k_*) ∑ w_r² < 0` for EVERY `T_spec ≥ 0` along this tested split family.
3. **TRUE Functional Prediction — Conditional Ideal-Wall (`h = 0`) & Uniform Finite-Time Wall `180°` Shock Quarantine + Swap Expression:**
   Under Organ-0 flip `e₀ ↦ -e₀` at `h = 0`, for every unshocked site `j` (`blockOf j ≠ 0`):
   - Ideal carved walls (`k_inter = 0`): exact `0` `s2SpectralFreeCap` change and exact `0` total bond +
     spectral field change (`ΔH_eff = 0`);
   - Uniform finite-time walls (`k_inter ≡ k_wall ≥ 0`): exact jump `‖ΔH_eff(j)‖² = 4 M² k_wall²` (vanishing
     exponentially when `c = 0` is maintained), vs. Frozen-uniform (`k_inter ≡ k_*`) permanent jump `4 M² k_*² > 0`;
   - Member-swap expression: persistent `blockK hMpos k_* 0` gives exact restoring tangent pull
     `((M - 1) k_*) • e₀` and strict `s2SpectralFreeCap` drop, whereas memoryless `memlessK k_* x_swap`
     makes `x_swap` an exact full-sheet stationary fixed point (`∀ i, tangentProjVec = 0`).
4. **Fixed-Alignment Discrete `Spine.clr` Revisability vs. Absorbing Zero Wall:**
   `Spine.clr η r⁻¹ (arccos c) 0 = 0` (exact `0` absorbing), while for every `c ∈ (4/r, 1]` and
   `0 < η ≤ r/2`, there is a unique `k_br > 0` such that EVERY `0 < k_seed < k_br` has strictly positive
   instantaneous drift `Spine.clr η r⁻¹ (arccos c) k_seed > 0` and strictly monotone discrete `ℕ`-iteration
   `spineAlignedTraj η r c T k_seed → k_br` (continuous coupled spin-bond rewriting remains an open bridge). -/
theorem living_sheet_carved_neighborhoods_shock_quarantine_and_revisability :
    (∀ {K M : ℕ} (hK2 : 2 ≤ K) (hK : K ≤ 3) (hM : 2 ≤ M)
      (r T_spec β η k_star : ℝ),
      4 < r → 0 ≤ T_spec → 0 ≤ β → 0 < η → 0 < k_star → Spine.clr 1 r⁻¹ 0 k_star = 0 →
      let hMpos : 0 < M := by omega
      let x := blockSpin hK hMpos
      let hx := blockSpin_unit hK hMpos
      let h_dr : Fin (K * M) → Fin 3 → ℝ := fun i => β • x i
      let k_liv := blockK hMpos k_star 0
      let k_frz := blockK hMpos k_star k_star
      (∀ e, Spine.clr η r⁻¹ (vecBondAngle (x ((completeGraph (K * M)).src e))
        (x ((completeGraph (K * M)).dst e))) (k_liv e) = 0) ∧
      (∀ i, tangentProjVec (x i) (specFreeField (completeGraph (K * M)) T_spec h_dr x k_liv i) = 0) ∧
      participationRatio (gramMatrix x) = (K : ℝ) ∧
      renyi2Entropy (gramDensity x) = Real.log (K : ℝ) ∧
      (∀ c k, -(4 / r) ≤ c → c ≤ 4 / r → -1 ≤ c → c ≤ 1 → 0 < k →
        Spine.clr η r⁻¹ (Real.arccos c) k < 0) ∧
      (∀ k₀ : ℝ, (∀ t, HasDerivAt (fun s => k₀ * Real.exp (-(2 * η * s / r)))
          (Spine.clr η r⁻¹ (Real.pi / 2) (k₀ * Real.exp (-(2 * η * t / r)))) t) ∧
        Tendsto (fun t => k₀ * Real.exp (-(2 * η * t / r))) atTop (nhds 0)) ∧
      (∀ i, vecNormSq (tangentProjVec (x i)
        (specFreeField (completeGraph (K * M)) T_spec h_dr x k_frz i)) =
          ((K : ℝ) - 1) * (M : ℝ) ^ 2 * k_star ^ 2 ∧
        0 < vecNormSq (tangentProjVec (x i)
          (specFreeField (completeGraph (K * M)) T_spec h_dr x k_frz i))) ∧
      (s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_frz +
          (((K * (K - 1) / 2 : ℕ) * M ^ 2 : ℕ) : ℝ) * profileCost0 r0Profile r k_star =
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_liv ∧
       s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_frz <
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_liv)) ∧
    ((∀ {K M : ℕ}, 2 ≤ K → ∀ (hK : K ≤ 3) (hM : 2 ≤ M)
        (r T_spec α k_star : ℝ),
        4 < r → 0 < α → 0 < k_star →
        let hMpos : 0 < M := by omega
        let x_sq : ℝ → Fin (K * M) → Fin 3 → ℝ :=
          fun ε i => sphCurve (blockSpin hK hMpos i) (squeezeVec hMpos i) ε
        let hx_sq : ∀ ε i, vecNormSq (x_sq ε i) = 1 :=
          fun ε i => sphCurve_unit (blockSpin_unit hK hMpos i) (squeezeVec_orth hK hMpos i) ε
        let F_sq : ℝ → ℝ := fun ε =>
          s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 (x_sq ε) (hx_sq ε)
            (blockK hMpos k_star 0)
        HasDerivAt F_sq 0 0 ∧
        HasDerivAt (deriv F_sq) (-(16 * T_spec / (K : ℝ))) 0 ∧
        (∀ i a, HasDerivAt
          (fun ε => α * tangentProjVec (x_sq ε i)
            (specFreeField (completeGraph (K * M)) T_spec 0 (x_sq ε) (blockK hMpos k_star 0) i) a)
          ((-(8 * α * T_spec / ((K * M : ℕ) : ℝ)) • squeezeVec hMpos i) a) 0)) ∧
     (∀ {K M : ℕ} (hK2 : 2 ≤ K) (hK : K ≤ 3) (hM : 2 ≤ M)
        (axis : Fin 3) (hax : axis ≠ 0) (r T_spec α k_star : ℝ) (w : Fin M → ℝ),
        4 < r → 0 < α → 0 < k_star → ∑ q : Fin M, w q = 0 →
        let hMpos : 0 < M := by omega
        let x_in : ℝ → Fin (K * M) → Fin 3 → ℝ :=
          fun ε i => sphCurve (blockSpin hK hMpos i) (block0SplitVec hMpos axis w i) ε
        let hx_in : ∀ ε i, vecNormSq (x_in ε i) = 1 :=
          fun ε i => sphCurve_unit (blockSpin_unit hK hMpos i) (block0SplitVec_orth hK hMpos axis hax w i) ε
        let F_in : ℝ → ℝ := fun ε =>
          s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 (x_in ε) (hx_in ε)
            (blockK hMpos k_star 0)
        let lam : ℝ := if axis.val < K then -(M : ℝ) * k_star
          else 4 * T_spec / ((K * M : ℕ) : ℝ) - (M : ℝ) * k_star
        HasDerivAt F_in 0 0 ∧
        HasDerivAt (deriv F_in) (lam * ∑ q : Fin M, (w q) ^ 2) 0 ∧
        (∀ i a, HasDerivAt
          (fun ε => α * tangentProjVec (x_in ε i)
            (specFreeField (completeGraph (K * M)) T_spec 0 (x_in ε) (blockK hMpos k_star 0) i) a)
          (((α * lam) • block0SplitVec hMpos axis w i) a) 0))) ∧
    (∀ {K M : ℕ} (hK2 : 2 ≤ K) (hK : K ≤ 3) (hM : 2 ≤ M)
      (r T_spec k_star k_wall : ℝ),
      4 < r → 0 ≤ T_spec → 0 < k_star → 0 ≤ k_wall →
      let hMpos : 0 < M := by omega
      let x := blockSpin hK hMpos
      let hx := blockSpin_unit hK hMpos
      let x_sh := flipBlock0Spin hK hMpos
      let hx_sh := flipBlock0Spin_unit hK hMpos
      let x_swap := swapMember0To1 hK2 hK hMpos
      let hx_swap := swapMember0To1_unit hK2 hK hMpos
      let i₀ : Fin (K * M) := ⟨0, by positivity⟩
      s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x_sh hx_sh (blockK hMpos k_star 0) =
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x hx (blockK hMpos k_star 0) ∧
      (∀ j : Fin (K * M), (blockOf hMpos j).val ≠ 0 →
        specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star 0) j =
          specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star 0) j ∧
        vecNormSq (tangentProjVec (x_sh j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star k_wall) j) -
          tangentProjVec (x j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star k_wall) j)) =
            4 * (M : ℝ) ^ 2 * k_wall ^ 2 ∧
        vecNormSq (tangentProjVec (x_sh j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star k_star) j) -
          tangentProjVec (x j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star k_star) j)) =
            4 * (M : ℝ) ^ 2 * k_star ^ 2 ∧
        0 < 4 * (M : ℝ) ^ 2 * k_star ^ 2) ∧
      (tangentProjVec (x_swap i₀)
        (specFreeField (completeGraph (K * M)) T_spec 0 x_swap (blockK hMpos k_star 0) i₀) =
          (((M : ℝ) - 1) * k_star) • orthAxis3 0 ∧
       0 < dotProduct (orthAxis3 0) (tangentProjVec (x_swap i₀)
        (specFreeField (completeGraph (K * M)) T_spec 0 x_swap (blockK hMpos k_star 0) i₀)) ∧
       s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x_swap hx_swap (blockK hMpos k_star 0) <
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x hx (blockK hMpos k_star 0) ∧
       ∀ i : Fin (K * M),
        tangentProjVec (x_swap i)
          (specFreeField (completeGraph (K * M)) T_spec 0 x_swap (memlessK k_star x_swap) i) = 0)) ∧
    (∀ (η r c : ℝ), 0 < η → 4 < r → η ≤ r / 2 → 4 / r < c → c ≤ 1 →
      Spine.clr η r⁻¹ (Real.arccos c) 0 = 0 ∧
      ∃! k_br : ℝ, 0 < k_br ∧ Spine.clr η r⁻¹ (Real.arccos c) k_br = 0 ∧
        ∀ k_seed : ℝ, 0 < k_seed → k_seed < k_br →
          0 < Spine.clr η r⁻¹ (Real.arccos c) k_seed ∧
          (∀ T : ℕ, spineAlignedTraj η r c T k_seed < spineAlignedTraj η r c (T + 1) k_seed ∧
            spineAlignedTraj η r c (T + 1) k_seed < k_br) ∧
          Tendsto (fun T : ℕ => spineAlignedTraj η r c T k_seed) atTop (nhds k_br)) := by
  refine ⟨?_, ⟨?_, ?_⟩, ?_, fun η r c hη hr4 hstep hcl hcu =>
    spineAligned_revisability hη (by linarith) hstep hcl hcu⟩
  · -- Part 1: Ideal carved equilibrium vs Frozen-K failure
    intro K M hK2 hK hM r T_spec β η k_star hr4 _ _ hη hkpos hk_eq hMpos x hx h_dr k_liv k_frz
    have hK0 : 0 < K := by omega
    have hr : 0 < r := by linarith
    have hclr_zero : ∀ e, Spine.clr η r⁻¹ (vecBondAngle (x ((completeGraph (K * M)).src e))
        (x ((completeGraph (K * M)).dst e))) (k_liv e) = 0 := by
      intro e
      unfold k_liv blockK vecBondAngle
      by_cases hb : blockOf hMpos ((completeGraph (K * M)).src e) =
          blockOf hMpos ((completeGraph (K * M)).dst e)
      · rw [if_pos hb, show dotProduct (x _) (x _) = 1 by rw [blockSpin_dot]; simp [hb],
          Real.arccos_one]
        unfold Spine.clr at hk_eq ⊢
        have hbal : R0 k_star * Real.cos 0 - 2 * r⁻¹ * k_star = 0 := by simpa using hk_eq
        rw [hbal, mul_zero]
      · rw [if_neg hb]
        unfold Spine.clr; rw [Foundation.Rung0.R0_zero]; ring
    have htan_liv : ∀ i, tangentProjVec (x i)
        (specFreeField (completeGraph (K * M)) T_spec h_dr x k_liv i) = 0 := by
      intro i
      unfold specFreeField effField
      rw [blockSpin_siteField hK hMpos k_star 0 i, blockSpin_specRepulsion hK0 hK hMpos T_spec i]
      set off : Fin 3 → ℝ := ∑ c : Fin K, if c ≠ blockOf hMpos i then
        orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ else 0
      have hrad : (((M : ℝ) - 1) * k_star) • x i + ((M : ℝ) * 0) • off + h_dr i +
          (-(4 * T_spec / ((K * M : ℕ) : ℝ))) • x i =
          (((M : ℝ) - 1) * k_star + β - 4 * T_spec / ((K * M : ℕ) : ℝ)) • x i := by
        ext a; simp [h_dr]; ring
      rw [hrad]
      unfold tangentProjVec
      rw [dotProduct_smul, smul_eq_mul]
      have : dotProduct (x i) (x i) = 1 := hx i
      rw [this, mul_one, sub_self]
    have hPR_S2 := blockSpin_PR_and_S2 hK0 hK hMpos
    have hSI : ∀ c k, -(4 / r) ≤ c → c ≤ 4 / r → -1 ≤ c → c ≤ 1 → 0 < k →
        Spine.clr η r⁻¹ (Real.arccos c) k < 0 := by
      intro c k hcl hcu hc1 hc2 hk
      exact ((su2_clr_profile_opponent_channels_and_signed_spine_obstruction.2.2.2.1
        η η r r c k 1 hη hη hr hr hcl hcu hc1 hc2).1 hk).1
    have hcool : ∀ k₀ : ℝ,
        (∀ t, HasDerivAt (fun s => k₀ * Real.exp (-(2 * η * s / r)))
          (Spine.clr η r⁻¹ (Real.pi / 2) (k₀ * Real.exp (-(2 * η * t / r)))) t) ∧
        Tendsto (fun t => k₀ * Real.exp (-(2 * η * t / r))) atTop (nhds 0) := by
      intro k₀
      constructor
      · intro t
        have h1 := (((hasDerivAt_id t).const_mul (2 * η)).div_const r).fun_neg.exp.const_mul k₀
        refine h1.congr_deriv ?_
        unfold Spine.clr; rw [Real.cos_pi_div_two]; simp; ring
      · have hlin : Tendsto (fun t : ℝ => -(2 * η * t / r)) atTop atBot := by
          have hpos : 0 < 2 * η / r := by positivity
          have h1 : Tendsto (fun t : ℝ => -(2 * η / r) * t) atTop atBot :=
            Tendsto.const_mul_atTop_of_neg (neg_lt_zero.mpr hpos) tendsto_id
          refine h1.congr fun t => by ring
        have hexp : Tendsto (fun t : ℝ => Real.exp (-(2 * η * t / r))) atTop (nhds 0) :=
          Real.tendsto_exp_atBot.comp hlin
        simpa using hexp.const_mul k₀
    have hfrz_tan : ∀ i,
        vecNormSq (tangentProjVec (x i)
          (specFreeField (completeGraph (K * M)) T_spec h_dr x k_frz i)) =
          ((K : ℝ) - 1) * (M : ℝ) ^ 2 * k_star ^ 2 ∧
        0 < vecNormSq (tangentProjVec (x i)
          (specFreeField (completeGraph (K * M)) T_spec h_dr x k_frz i)) := by
      intro i
      set off : Fin 3 → ℝ := ∑ c : Fin K, if c ≠ blockOf hMpos i then
        orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ else 0
      have hoff_orth : dotProduct (x i) off = 0 := by
        unfold off x blockSpin
        rw [dotProduct_sum]
        refine Finset.sum_eq_zero fun c _ => ?_
        split_ifs with hc
        · rw [orthAxis3_dot]
          have hne : (⟨(blockOf hMpos i).val, lt_of_lt_of_le (blockOf hMpos i).isLt hK⟩ : Fin 3) ≠
              ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ := fun heq => hc (Fin.ext (congrArg Fin.val heq).symm)
          simp [hne]
        · simp
      have hoff_sq : vecNormSq off = (K : ℝ) - 1 := by
        unfold vecNormSq off
        rw [sum_dotProduct]
        have hterm : ∀ c : Fin K, dotProduct (if c ≠ blockOf hMpos i then
            orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ else 0)
            (∑ c' : Fin K, if c' ≠ blockOf hMpos i then
              orthAxis3 ⟨c'.val, lt_of_lt_of_le c'.isLt hK⟩ else 0) =
            if c ≠ blockOf hMpos i then 1 else 0 := by
          intro c
          by_cases hc : c ≠ blockOf hMpos i
          · rw [if_pos hc, if_pos hc, dotProduct_sum, Finset.sum_eq_single c]
            · rw [if_pos hc, orthAxis3_dot]; simp
            · intro c' _ hne
              split_ifs
              · rw [orthAxis3_dot]
                have hne3 : (⟨c.val, lt_of_lt_of_le c.isLt hK⟩ : Fin 3) ≠
                    ⟨c'.val, lt_of_lt_of_le c'.isLt hK⟩ := fun heq => hne (Fin.ext (congrArg Fin.val heq).symm)
                simp [hne3]
              · simp
            · intro hmem; exact absurd (Finset.mem_univ c) hmem
          · rw [if_neg hc, if_neg hc, zero_dotProduct]
        simp_rw [hterm]
        have h1 : (∑ c : Fin K, if c ≠ blockOf hMpos i then (1 : ℝ) else 0) + 1 = (K : ℝ) := by
          have hite : ∀ c : Fin K, (1 : ℝ) = (if c ≠ blockOf hMpos i then 1 else 0) +
              (if c = blockOf hMpos i then 1 else 0) := by
            intro c; by_cases h : c = blockOf hMpos i <;> simp [h]
          have hs := Finset.sum_congr rfl fun c (_ : c ∈ Finset.univ) => hite c
          rw [Finset.sum_add_distrib] at hs
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one,
            Finset.sum_ite_eq'] at hs
          simp only [Finset.mem_univ, ↓reduceIte] at hs
          linarith
        linarith
      have htp : tangentProjVec (x i)
          (specFreeField (completeGraph (K * M)) T_spec h_dr x k_frz i) =
          ((M : ℝ) * k_star) • off := by
        unfold specFreeField effField
        rw [blockSpin_siteField hK hMpos k_star k_star i,
          blockSpin_specRepulsion hK0 hK hMpos T_spec i]
        have hrew : (((M : ℝ) - 1) * k_star) • x i + ((M : ℝ) * k_star) • off + h_dr i +
            (-(4 * T_spec / ((K * M : ℕ) : ℝ))) • x i =
            (((M : ℝ) - 1) * k_star + β - 4 * T_spec / ((K * M : ℕ) : ℝ)) • x i +
              ((M : ℝ) * k_star) • off := by
          ext a; simp [h_dr]; ring
        rw [hrew]
        unfold tangentProjVec
        rw [dotProduct_add, dotProduct_smul, dotProduct_smul, hoff_orth, smul_zero, add_zero]
        have : dotProduct (x i) (x i) = 1 := hx i
        rw [smul_eq_mul, this, mul_one]
        ext a; simp
      rw [htp]
      have hsq : vecNormSq (((M : ℝ) * k_star) • off) = ((K : ℝ) - 1) * (M : ℝ) ^ 2 * k_star ^ 2 := by
        unfold vecNormSq
        rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
        change (M : ℝ) * k_star * ((M : ℝ) * k_star * vecNormSq off) = _
        rw [hoff_sq]; ring
      have hKm1 : (0 : ℝ) < (K : ℝ) - 1 := by
        have : (2 : ℝ) ≤ (K : ℝ) := Nat.ofNat_le_cast.mpr hK2
        linarith
      have : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hMpos
      exact ⟨hsq, by rw [hsq]; positivity⟩
    have hcap_diff : s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_frz +
          (((K * (K - 1) / 2 : ℕ) * M ^ 2 : ℕ) : ℝ) * profileCost0 r0Profile r k_star =
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_liv ∧
      s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_frz <
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_dr x hx k_liv := by
      have hk_liv_nn : ∀ e, 0 ≤ k_liv e := fun e => by unfold k_liv blockK; split_ifs <;> linarith
      have hk_frz_nn : ∀ e, 0 ≤ k_frz e := fun e => by unfold k_frz blockK; split_ifs <;> linarith
      unfold s2SpectralFreeCap
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile _ r h_dr x hx k_frz hk_frz_nn,
        s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile _ r h_dr x hx k_liv hk_liv_nn]
      unfold sdNetworkFreeCap
      have halign : (∑ e : Fin (strictPairs (K * M)).card,
          k_frz e * dotProduct (x ((completeGraph (K * M)).src e)) (x ((completeGraph (K * M)).dst e))) =
          ∑ e : Fin (strictPairs (K * M)).card,
            k_liv e * dotProduct (x ((completeGraph (K * M)).src e)) (x ((completeGraph (K * M)).dst e)) := by
        refine Finset.sum_congr rfl fun e _ => ?_
        unfold k_frz k_liv blockK
        rw [blockSpin_dot]
        split_ifs <;> ring
      have hcost0 : profileCost0 r0Profile r 0 = 0 := by
        unfold profileCost0; exact intervalIntegral.integral_same
      have hcost_diff : (∑ e : Fin (strictPairs (K * M)).card, profileCost0 r0Profile r (k_frz e)) -
          (∑ e : Fin (strictPairs (K * M)).card, profileCost0 r0Profile r (k_liv e)) =
          (((K * (K - 1) / 2 : ℕ) * M ^ 2 : ℕ) : ℝ) * profileCost0 r0Profile r k_star := by
        rw [← Finset.sum_sub_distrib]
        have hterm : ∀ e : Fin (strictPairs (K * M)).card,
            profileCost0 r0Profile r (k_frz e) - profileCost0 r0Profile r (k_liv e) =
            if blockOf hMpos ((completeGraph (K * M)).src e) ≠
              blockOf hMpos ((completeGraph (K * M)).dst e)
            then profileCost0 r0Profile r k_star else 0 := by
          intro e
          unfold k_frz k_liv blockK
          by_cases hb : blockOf hMpos ((completeGraph (K * M)).src e) =
              blockOf hMpos ((completeGraph (K * M)).dst e)
          · simp [hb]
          · simp [hb, hcost0]
        simp_rw [hterm]
        rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul]
        congr 1
        have hcard := card_inter_edges_eq (K := K) (M := M) hMpos
        have heven : 2 ∣ K * (K - 1) := by
          rcases Nat.even_or_odd K with ⟨t, rfl⟩ | ⟨t, rfl⟩
          · exact ⟨t * (t + t - 1), by ring⟩
          · exact ⟨(2 * t + 1) * t, by rw [Nat.add_sub_cancel]; ring⟩
        have hdiv : (Finset.univ.filter fun e : Fin (strictPairs (K * M)).card =>
            blockOf hMpos ((completeGraph (K * M)).src e) ≠
              blockOf hMpos ((completeGraph (K * M)).dst e)).card =
            (K * (K - 1) / 2) * M ^ 2 := by
          rcases heven with ⟨q, hq⟩
          have h1 : K * (K - 1) / 2 = q := by rw [hq]; omega
          rw [h1]
          rw [hq] at hcard
          have : 2 * (q * M ^ 2) = 2 * q * M ^ 2 := by ring
          omega
        rw [hdiv]
      have hcost_pos : 0 < profileCost0 r0Profile r k_star :=
        lt_of_lt_of_le (by positivity) (profileCost0_r0_ge_linear hr hkpos.le)
      have hcnt_pos : 0 < (K * (K - 1) / 2) * M ^ 2 := by
        have h1 : 1 ≤ K * (K - 1) / 2 := by
          have hKm1 : 1 ≤ K - 1 := by omega
          have : 2 ≤ K * (K - 1) := by simpa using Nat.mul_le_mul hK2 hKm1
          omega
        have h2 : 1 ≤ M ^ 2 := by nlinarith
        nlinarith
      have hcnt_posR : (0 : ℝ) < (((K * (K - 1) / 2 : ℕ) * M ^ 2 : ℕ) : ℝ) :=
        Nat.cast_pos.mpr hcnt_pos
      have hdiff_pos : 0 < (((K * (K - 1) / 2 : ℕ) * M ^ 2 : ℕ) : ℝ) * profileCost0 r0Profile r k_star :=
        mul_pos hcnt_posR hcost_pos
      exact ⟨by linarith [halign, hcost_diff], by linarith [halign, hcost_diff, hdiff_pos]⟩
    exact ⟨hclr_zero, htan_liv, hPR_S2.1, hPR_S2.2, hSI, hcool, hfrz_tan, hcap_diff⟩
  · -- Part 2a: Angle-squeezing second derivative & linearized velocity
    intro K M hK2 hK hM r T_spec α k_star _ _ hkpos hMpos x_sq hx_sq F_sq
    have hK0 : 0 < K := by omega
    have hN0 : 0 < K * M := Nat.mul_pos hK0 hMpos
    have hstat : ∀ i, tangentProjVec (x_sq 0 i)
        (specFreeField (completeGraph (K * M)) T_spec 0 (x_sq 0) (blockK hMpos k_star 0) i) = 0 := by
      intro i
      have hfn : x_sq 0 = blockSpin hK hMpos := funext fun j => sphCurve_zero _ _
      rw [hfn]
      unfold specFreeField effField
      rw [blockSpin_siteField hK hMpos k_star 0 i, blockSpin_specRepulsion hK0 hK hMpos T_spec i]
      simp only [Pi.zero_apply]
      set off : Fin 3 → ℝ := ∑ c : Fin K, if c ≠ blockOf hMpos i then
        orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ else 0
      have hrad : (((M : ℝ) - 1) * k_star) • blockSpin hK hMpos i + ((M : ℝ) * 0) • off + 0 +
          (-(4 * T_spec / ((K * M : ℕ) : ℝ))) • blockSpin hK hMpos i =
          (((M : ℝ) - 1) * k_star - 4 * T_spec / ((K * M : ℕ) : ℝ)) • blockSpin hK hMpos i := by
        ext a; simp; ring
      rw [hrad]
      unfold tangentProjVec
      rw [dotProduct_smul, smul_eq_mul]
      have : dotProduct (blockSpin hK hMpos i) (blockSpin hK hMpos i) = 1 := blockSpin_unit hK hMpos i
      rw [this, mul_one, sub_self]
    have hL := blockSpin_squeeze_linearization hK2 hK hMpos T_spec k_star
    have h2nd := s2SpectralFreeCap_second_deriv_at_stationary hN0 (completeGraph (K * M)) r T_spec
      (blockK hMpos k_star 0) (fun e => by unfold blockK; split_ifs <;> linarith)
      x_sq (fun ε i => sphCurveDeriv (blockSpin hK hMpos i) (squeezeVec hMpos i) ε)
      (fun i => (-(8 * T_spec / ((K * M : ℕ) : ℝ))) • squeezeVec hMpos i)
      hx_sq (fun ε i a => sphCurve_hasDerivAt _ _ ε a)
      (fun i a => sphCurveDeriv_continuousAt _ _ a) hstat hL
    have hsum_sq : (∑ i : Fin (K * M), vecNormSq (squeezeVec hMpos i)) = 2 * (M : ℝ) := by
      rw [sum_fin_KM_eq_blocks]
      have hterm : ∀ c : Fin K,
          (∑ r : Fin M, vecNormSq (squeezeVec hMpos (blockEquiv K M (c, r)))) =
          if c.val = 0 ∨ c.val = 1 then (M : ℝ) else 0 := by
        intro c
        unfold squeezeVec
        simp_rw [blockOf_blockEquiv]
        by_cases h0 : c.val = 0
        · simp [h0, orthAxis3_unit]
        · by_cases h1 : c.val = 1
          · simp [h1, orthAxis3_unit]
          · simp [h0, h1, vecNormSq]
      simp_rw [hterm]
      have h0lt : (0 : ℕ) < K := hK0
      have h1lt : (1 : ℕ) < K := by omega
      have hne01 : (⟨0, h0lt⟩ : Fin K) ≠ ⟨1, h1lt⟩ := by intro h; simp [Fin.ext_iff] at h
      have hsum2 : (∑ c : Fin K, if c.val = 0 ∨ c.val = 1 then (M : ℝ) else 0) =
          (∑ _ ∈ ({⟨0, h0lt⟩, ⟨1, h1lt⟩} : Finset (Fin K)), (M : ℝ)) := by
        rw [← Finset.sum_filter]
        congr 1; ext c
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
          Finset.mem_singleton, Fin.ext_iff]
      rw [hsum2, Finset.sum_pair hne01]; ring
    have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK0.ne'
    have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hMpos.ne'
    have hderiv_val : (∑ i : Fin (K * M),
        dotProduct ((-(8 * T_spec / ((K * M : ℕ) : ℝ))) • squeezeVec hMpos i)
          (sphCurveDeriv (blockSpin hK hMpos i) (squeezeVec hMpos i) 0)) = -(16 * T_spec / (K : ℝ)) := by
      simp_rw [sphCurveDeriv_zero, smul_dotProduct, smul_eq_mul]
      rw [← Finset.mul_sum]
      change -(8 * T_spec / ((K * M : ℕ) : ℝ)) * (∑ i : Fin (K * M), vecNormSq (squeezeVec hMpos i)) = _
      rw [hsum_sq]; push_cast; field_simp [hKne, hMne]; ring
    rw [hderiv_val] at h2nd
    refine ⟨h2nd.1, h2nd.2, fun i a => ?_⟩
    refine ((hL i a).const_mul α).congr_deriv ?_
    simp only [Pi.smul_apply, smul_eq_mul]; ring
  · -- Part 2b: Intra-organ split second derivative & linearized velocity (K = 2 unused vs K = 3 saturated)
    intro K M hK2 hK hM axis hax r T_spec α k_star w _ _ hkpos hw_zero hMpos x_in hx_in F_in lam
    have hK0 : 0 < K := by omega
    have hN0 : 0 < K * M := Nat.mul_pos hK0 hMpos
    have hstat : ∀ i, tangentProjVec (x_in 0 i)
        (specFreeField (completeGraph (K * M)) T_spec 0 (x_in 0) (blockK hMpos k_star 0) i) = 0 := by
      intro i
      have hfn : x_in 0 = blockSpin hK hMpos := funext fun j => sphCurve_zero _ _
      rw [hfn]
      unfold specFreeField effField
      rw [blockSpin_siteField hK hMpos k_star 0 i, blockSpin_specRepulsion hK0 hK hMpos T_spec i]
      simp only [Pi.zero_apply]
      set off : Fin 3 → ℝ := ∑ c : Fin K, if c ≠ blockOf hMpos i then
        orthAxis3 ⟨c.val, lt_of_lt_of_le c.isLt hK⟩ else 0
      have hrad : (((M : ℝ) - 1) * k_star) • blockSpin hK hMpos i + ((M : ℝ) * 0) • off + 0 +
          (-(4 * T_spec / ((K * M : ℕ) : ℝ))) • blockSpin hK hMpos i =
          (((M : ℝ) - 1) * k_star - 4 * T_spec / ((K * M : ℕ) : ℝ)) • blockSpin hK hMpos i := by
        ext a; simp; ring
      rw [hrad]
      unfold tangentProjVec
      rw [dotProduct_smul, smul_eq_mul]
      have : dotProduct (blockSpin hK hMpos i) (blockSpin hK hMpos i) = 1 := blockSpin_unit hK hMpos i
      rw [this, mul_one, sub_self]
    have hL := blockSpin_intra_linearization hK0 hK hMpos axis hax T_spec k_star w hw_zero
    have h2nd := s2SpectralFreeCap_second_deriv_at_stationary hN0 (completeGraph (K * M)) r T_spec
      (blockK hMpos k_star 0) (fun e => by unfold blockK; split_ifs <;> linarith)
      x_in (fun ε i => sphCurveDeriv (blockSpin hK hMpos i) (block0SplitVec hMpos axis w i) ε)
      (fun i => lam • block0SplitVec hMpos axis w i)
      hx_in (fun ε i a => sphCurve_hasDerivAt _ _ ε a)
      (fun i a => sphCurveDeriv_continuousAt _ _ a) hstat hL
    have hsum_w : (∑ i : Fin (K * M), vecNormSq (block0SplitVec hMpos axis w i)) =
        ∑ q : Fin M, (w q) ^ 2 := by
      rw [sum_fin_KM_eq_blocks]
      rw [Finset.sum_eq_single ⟨0, hK0⟩]
      · refine Finset.sum_congr rfl fun q _ => ?_
        unfold block0SplitVec
        simp only [blockOf_blockEquiv, ↓reduceIte]
        have hmod : (blockEquiv K M (⟨0, hK0⟩, q)).val % M = q.val :=
          mod_blockEquiv ⟨0, hK0⟩ q
        have hidx : (⟨(blockEquiv K M (⟨0, hK0⟩, q)).val % M, Nat.mod_lt _ hMpos⟩ : Fin M) = q :=
          Fin.ext hmod
        rw [hidx]
        unfold vecNormSq
        rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
        change w q * (w q * vecNormSq (orthAxis3 axis)) = _
        rw [orthAxis3_unit]; ring
      · intro c _ hne
        have hc0 : c.val ≠ 0 := fun hv => hne (Fin.ext hv)
        exact Finset.sum_eq_zero fun _ _ => by simp [block0SplitVec, blockOf_blockEquiv, hc0, vecNormSq]
      · intro hc; exact absurd (Finset.mem_univ _) hc
    have hderiv_val : (∑ i : Fin (K * M),
        dotProduct (lam • block0SplitVec hMpos axis w i)
          (sphCurveDeriv (blockSpin hK hMpos i) (block0SplitVec hMpos axis w i) 0)) =
        lam * ∑ q : Fin M, (w q) ^ 2 := by
      simp_rw [sphCurveDeriv_zero, smul_dotProduct, smul_eq_mul]
      rw [← Finset.mul_sum]
      change lam * (∑ i : Fin (K * M), vecNormSq (block0SplitVec hMpos axis w i)) = _
      rw [hsum_w]
    rw [hderiv_val] at h2nd
    refine ⟨h2nd.1, h2nd.2, fun i a => ?_⟩
    refine ((hL i a).const_mul α).congr_deriv ?_
    simp only [Pi.smul_apply, smul_eq_mul]; ring
  · -- Part 3: Shock quarantine (180° Organ-0 flip) AND Member-Swap Expression Separation (Persistent vs Memoryless)
    intro K M hK2 hK hM r T_spec k_star k_wall _ hT hkpos _ hMpos x hx x_sh hx_sh x_swap hx_swap i₀
    have hK0 : 0 < K := by omega
    have hk_liv_nn : ∀ e : Fin (strictPairs (K * M)).card, 0 ≤ blockK (K := K) hMpos k_star 0 e := fun e => by
      unfold blockK; split_ifs; exact hkpos.le; exact le_rfl
    have hgram : gramMatrix x_sh = gramMatrix x := by
      ext i l
      unfold gramMatrix x_sh flipBlock0Spin
      simp only [Matrix.of_apply, dot_eq_dotProduct]
      split_ifs with h1 h2 h3
      · rw [neg_dotProduct, dotProduct_neg, neg_neg]
      · rw [neg_dotProduct, blockSpin_dot, if_neg (fun h => h2 (by rw [← h, h1])), neg_zero]
      · rw [dotProduct_neg, blockSpin_dot, if_neg (fun h => h1 (by rw [h, h3])), neg_zero]
      · rfl
    have hnem : nematicCov x_sh = nematicCov x := by
      ext a b
      unfold nematicCov x_sh flipBlock0Spin
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      split_ifs
      · dsimp only [x]; simp
      · rfl
    have hcap_sh : s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x_sh hx_sh
        (blockK hMpos k_star 0) =
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x hx
        (blockK hMpos k_star 0) := by
      unfold s2SpectralFreeCap
      rw [hgram,
        s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile _ r 0 x_sh hx_sh _ hk_liv_nn,
        s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile _ r 0 x hx _ hk_liv_nn]
      unfold sdNetworkFreeCap
      simp only [Pi.zero_apply, zero_dotProduct, Finset.sum_const_zero, add_zero]
      congr 1; congr 1
      refine Finset.sum_congr rfl fun e _ => ?_
      have hdot : dotProduct (x_sh ((completeGraph (K * M)).src e)) (x_sh ((completeGraph (K * M)).dst e)) =
          dotProduct (x ((completeGraph (K * M)).src e)) (x ((completeGraph (K * M)).dst e)) := by
        simpa [gramMatrix, dot_eq_dotProduct] using congrFun (congrFun hgram ((completeGraph (K * M)).src e))
          ((completeGraph (K * M)).dst e)
      rw [hdot]
    have hshock : ∀ j : Fin (K * M), (blockOf hMpos j).val ≠ 0 →
        specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star 0) j =
          specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star 0) j ∧
        vecNormSq (tangentProjVec (x_sh j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star k_wall) j) -
          tangentProjVec (x j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star k_wall) j)) =
            4 * (M : ℝ) ^ 2 * k_wall ^ 2 ∧
        vecNormSq (tangentProjVec (x_sh j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star k_star) j) -
          tangentProjVec (x j)
          (specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star k_star) j)) =
            4 * (M : ℝ) ^ 2 * k_star ^ 2 ∧
        0 < 4 * (M : ℝ) ^ 2 * k_star ^ 2 := by
      intro j hj0
      have hxj : x_sh j = x j := by dsimp only [x]; unfold x_sh flipBlock0Spin; simp [hj0]
      have hspec_eq : spectralRepulsionField T_spec x_sh j = spectralRepulsionField T_spec x j := by
        unfold spectralRepulsionField
        rw [hgram, hnem, hxj]
      have hbond_diff : ∀ kw : ℝ,
          siteField (completeGraph (K * M)) (blockK hMpos k_star kw) x_sh j -
            siteField (completeGraph (K * M)) (blockK hMpos k_star kw) x j =
          (-(2 * (M : ℝ) * kw)) • orthAxis3 0 := by
        intro kw
        rw [siteField_completeGraph, siteField_completeGraph]
        ext a
        simp only [Pi.sub_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
        rw [← Finset.sum_sub_distrib]
        have hterm : ∀ i : Fin (K * M),
            (if h : j ≠ i then
              blockK hMpos k_star kw ((strictPairsEquiv (K * M)).symm (mkStrictPair j i h)) • x_sh i else 0) a -
            (if h : j ≠ i then
              blockK hMpos k_star kw ((strictPairsEquiv (K * M)).symm (mkStrictPair j i h)) • x i else 0) a =
            if (blockOf hMpos i).val = 0 then -(2 * kw * orthAxis3 0 a) else 0 := by
          intro i
          by_cases hne : j ≠ i
          · rw [dif_pos hne, dif_pos hne]
            simp only [Pi.smul_apply, smul_eq_mul]
            have hiff : (blockOf hMpos ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm (mkStrictPair j i hne))) =
                blockOf hMpos ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm (mkStrictPair j i hne)))) ↔
                blockOf hMpos j = blockOf hMpos i := by
              unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]; split_ifs <;> simp [eq_comm]
            unfold blockK x_sh flipBlock0Spin
            by_cases hi0 : (blockOf hMpos i).val = 0
            · have hbj : blockOf hMpos j ≠ blockOf hMpos i := fun heq => hj0 (by rw [heq, hi0])
              rw [if_neg (mt hiff.mp hbj), if_pos hi0, if_pos hi0]
              have hxi : blockSpin hK hMpos i a = orthAxis3 0 a := by
                unfold blockSpin; simp [hi0]
              change kw * (-blockSpin hK hMpos i a) - kw * blockSpin hK hMpos i a = _
              rw [hxi]; ring
            · rw [if_neg hi0, if_neg hi0]; dsimp only [x]; ring
          · push Not at hne; subst hne; simp [hj0]
        simp_rw [hterm]
        rw [← Finset.sum_filter, Finset.sum_const]
        have hcard0 : (Finset.univ.filter fun i : Fin (K * M) => (blockOf hMpos i).val = 0).card = M := by
          have heq : (Finset.univ.filter fun i : Fin (K * M) => (blockOf hMpos i).val = 0) =
              Finset.univ.filter fun i : Fin (K * M) => blockOf hMpos i = ⟨0, hK0⟩ := by
            ext i; simp [Fin.ext_iff]
          rw [heq]; exact card_block_eq hMpos ⟨0, hK0⟩
        rw [hcard0, nsmul_eq_mul]; ring
      have htan_jump : ∀ kw : ℝ,
          vecNormSq (tangentProjVec (x_sh j)
            (specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star kw) j) -
            tangentProjVec (x j)
            (specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star kw) j)) =
          4 * (M : ℝ) ^ 2 * kw ^ 2 := by
        intro kw
        rw [hxj]
        have hdiff_H : specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star kw) j -
            specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star kw) j =
            (-(2 * (M : ℝ) * kw)) • orthAxis3 0 := by
          unfold specFreeField effField
          rw [hspec_eq]
          simp only [Pi.zero_apply, add_zero]
          have h1 : siteField (completeGraph (K * M)) (blockK hMpos k_star kw) x_sh j +
              spectralRepulsionField T_spec x j -
              (siteField (completeGraph (K * M)) (blockK hMpos k_star kw) x j +
              spectralRepulsionField T_spec x j) =
              siteField (completeGraph (K * M)) (blockK hMpos k_star kw) x_sh j -
              siteField (completeGraph (K * M)) (blockK hMpos k_star kw) x j := by abel
          rw [h1, hbond_diff kw]
        have hlin : tangentProjVec (x j) (specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star kw) j) -
            tangentProjVec (x j) (specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star kw) j) =
            tangentProjVec (x j) ((-(2 * (M : ℝ) * kw)) • orthAxis3 0) := by
          rw [← hdiff_H]
          unfold tangentProjVec
          rw [dotProduct_sub]
          ext a; simp; ring
        rw [hlin]
        have horth0 : dotProduct (x j) (orthAxis3 0) = 0 := by
          unfold x blockSpin
          rw [orthAxis3_dot]
          have hne : (⟨(blockOf hMpos j).val, lt_of_lt_of_le (blockOf hMpos j).isLt hK⟩ : Fin 3) ≠ 0 := by
            intro h; exact hj0 (congrArg Fin.val h)
          simp [hne]
        have htp : tangentProjVec (x j) ((-(2 * (M : ℝ) * kw)) • orthAxis3 0) =
            (-(2 * (M : ℝ) * kw)) • orthAxis3 0 := by
          unfold tangentProjVec; rw [dotProduct_smul, horth0, smul_zero, zero_smul, sub_zero]
        rw [htp]
        unfold vecNormSq
        rw [smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
        change -(2 * (M : ℝ) * kw) * (-(2 * (M : ℝ) * kw) * vecNormSq (orthAxis3 0)) = _
        rw [orthAxis3_unit]; ring
      have hideal : specFreeField (completeGraph (K * M)) T_spec 0 x_sh (blockK hMpos k_star 0) j =
          specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hMpos k_star 0) j := by
        have h0 := hbond_diff 0
        simp only [mul_zero, neg_zero, zero_smul, sub_eq_zero] at h0
        unfold specFreeField effField
        rw [h0, hspec_eq]
      exact ⟨hideal, htan_jump k_wall, htan_jump k_star, by
        have : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hMpos; positivity⟩
    -- Member-Swap Expression Separation: persistent wiring vs memoryless instantaneous wiring!
    have hswap_spec_rad : ∀ i : Fin (K * M),
        tangentProjVec (x_swap i) (spectralRepulsionField T_spec x_swap i) = 0 := by
      intro i
      have hnem_rad : nematicCov x_swap *ᵥ x_swap i =
          ((1 / ((K * M : ℕ) : ℝ)) *
            ∑ j : Fin (K * M), if swapClass hK2 hMpos j = swapClass hK2 hMpos i then (1 : ℝ) else 0) •
            x_swap i := by
        ext a
        rw [nematicCov_mulVec_eq]
        simp only [Pi.smul_apply, smul_eq_mul, mul_assoc]
        congr 1
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [swapMember0To1_dot]
        by_cases hsc : swapClass hK2 hMpos j = swapClass hK2 hMpos i
        · have hxjeq : x_swap j = x_swap i := by unfold x_swap swapMember0To1; simp [hsc]
          rw [if_pos hsc.symm, if_pos hsc, hxjeq]
        · rw [if_neg (Ne.symm hsc), if_neg hsc]; ring
      unfold spectralRepulsionField
      rw [hnem_rad, smul_smul]
      unfold tangentProjVec
      rw [dotProduct_smul, smul_eq_mul]
      have hu1 : dotProduct (x_swap i) (x_swap i) = 1 := hx_swap i
      rw [hu1, mul_one, sub_self]
    have hi0_block : blockOf hMpos i₀ = ⟨0, hK0⟩ := by
      ext; simp [i₀, blockOf]
    have hi0_spin : x_swap i₀ = orthAxis3 1 := by
      unfold x_swap swapMember0To1 swapClass; simp [i₀]
    have hswap_liv_tan : tangentProjVec (x_swap i₀)
        (specFreeField (completeGraph (K * M)) T_spec 0 x_swap (blockK hMpos k_star 0) i₀) =
        (((M : ℝ) - 1) * k_star) • orthAxis3 0 := by
      have hsite : siteField (completeGraph (K * M)) (blockK hMpos k_star 0) x_swap i₀ =
          (((M : ℝ) - 1) * k_star) • orthAxis3 0 := by
        rw [siteField_completeGraph]
        ext a
        simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
        have hterm : ∀ j : Fin (K * M),
            (if h : i₀ ≠ j then
              blockK hMpos k_star 0 ((strictPairsEquiv (K * M)).symm (mkStrictPair i₀ j h)) • x_swap j else 0) a =
            if (blockOf hMpos j = ⟨0, hK0⟩ ∧ j ≠ i₀) then k_star * orthAxis3 0 a else 0 := by
          intro j
          by_cases hne : i₀ ≠ j
          · rw [dif_pos hne]
            simp only [Pi.smul_apply, smul_eq_mul]
            have hiff : (blockOf hMpos ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm (mkStrictPair i₀ j hne))) =
                blockOf hMpos ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm (mkStrictPair i₀ j hne)))) ↔
                blockOf hMpos i₀ = blockOf hMpos j := by
              unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]; split_ifs <;> simp [eq_comm]
            unfold blockK
            by_cases hb : blockOf hMpos j = ⟨0, hK0⟩
            · have heq : blockOf hMpos i₀ = blockOf hMpos j := by rw [hi0_block, hb]
              rw [if_pos (hiff.mpr heq), if_pos ⟨hb, hne.symm⟩]
              have hxj0 : x_swap j = orthAxis3 0 := by
                have hjval : j.val ≠ 0 := fun hz => hne (Fin.ext (by simp [i₀, hz]))
                have hsc : swapClass hK2 hMpos j = ⟨0, hK0⟩ := by
                  unfold swapClass; rw [if_neg hjval]; exact hb
                unfold x_swap swapMember0To1
                congr 1; exact Fin.ext (by simp [hsc])
              rw [hxj0]
            · have hneq : blockOf hMpos i₀ ≠ blockOf hMpos j := by rw [hi0_block]; exact Ne.symm hb
              rw [if_neg (mt hiff.mp hneq), if_neg (by tauto), zero_mul]
          · have heq : j = i₀ := (not_not.mp hne).symm
            rw [dif_neg hne, heq]; simp
        simp_rw [hterm]
        have h1 : (∑ j : Fin (K * M), if (blockOf hMpos j = ⟨0, hK0⟩ ∧ j ≠ i₀) then k_star * orthAxis3 0 a else 0) +
            k_star * orthAxis3 0 a =
            ∑ j : Fin (K * M), if blockOf hMpos j = ⟨0, hK0⟩ then k_star * orthAxis3 0 a else 0 := by
          have hite : ∀ j : Fin (K * M),
              (if blockOf hMpos j = ⟨0, hK0⟩ then k_star * orthAxis3 0 a else 0) =
              (if (blockOf hMpos j = ⟨0, hK0⟩ ∧ j ≠ i₀) then k_star * orthAxis3 0 a else 0) +
              (if j = i₀ then k_star * orthAxis3 0 a else 0) := by
            intro j
            by_cases hj : j = i₀
            · subst hj; simp [hi0_block]
            · by_cases hb : blockOf hMpos j = ⟨0, hK0⟩ <;> simp [hj, hb]
          conv_rhs => rw [Finset.sum_congr rfl fun j _ => hite j, Finset.sum_add_distrib]
          simp [Finset.sum_ite_eq']
        have hsum0 : (∑ j : Fin (K * M), if blockOf hMpos j = ⟨0, hK0⟩ then k_star * orthAxis3 0 a else 0) =
            (M : ℝ) * (k_star * orthAxis3 0 a) := by
          rw [← Finset.sum_filter, Finset.sum_const, card_block_eq hMpos ⟨0, hK0⟩, nsmul_eq_mul]
        linarith
      unfold specFreeField effField
      simp only [Pi.zero_apply, add_zero]
      have hlin : tangentProjVec (x_swap i₀)
          (siteField (completeGraph (K * M)) (blockK hMpos k_star 0) x_swap i₀ +
            spectralRepulsionField T_spec x_swap i₀) =
          tangentProjVec (x_swap i₀) (siteField (completeGraph (K * M)) (blockK hMpos k_star 0) x_swap i₀) +
          tangentProjVec (x_swap i₀) (spectralRepulsionField T_spec x_swap i₀) := by
        unfold tangentProjVec; rw [dotProduct_add]; ext a; simp; ring
      rw [hlin, hswap_spec_rad i₀, add_zero, hsite, hi0_spin]
      unfold tangentProjVec
      rw [dotProduct_smul, orthAxis3_dot]; simp
    have hswap_liv_dot : 0 < dotProduct (orthAxis3 0) (tangentProjVec (x_swap i₀)
        (specFreeField (completeGraph (K * M)) T_spec 0 x_swap (blockK hMpos k_star 0) i₀)) := by
      rw [hswap_liv_tan, dotProduct_smul, smul_eq_mul]
      have h1 : dotProduct (orthAxis3 0) (orthAxis3 0) = 1 := orthAxis3_unit 0
      rw [h1, mul_one]
      have hM2 : (1 : ℝ) < (M : ℝ) := by exact_mod_cast (by omega : 1 < M)
      nlinarith
    have hswap_cap_lt : s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x_swap hx_swap
        (blockK hMpos k_star 0) <
        s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec 0 x hx
        (blockK hMpos k_star 0) := by
      unfold s2SpectralFreeCap
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile _ r 0 x_swap hx_swap _ hk_liv_nn,
        s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile _ r 0 x hx _ hk_liv_nn]
      unfold sdNetworkFreeCap
      have hbond_drop : (∑ e : Fin (strictPairs (K * M)).card,
            blockK hMpos k_star 0 e * dotProduct (x_swap ((completeGraph (K * M)).src e))
              (x_swap ((completeGraph (K * M)).dst e))) <
          ∑ e : Fin (strictPairs (K * M)).card,
            blockK hMpos k_star 0 e * dotProduct (x ((completeGraph (K * M)).src e))
              (x ((completeGraph (K * M)).dst e)) := by
        have hle : ∀ e : Fin (strictPairs (K * M)).card,
            blockK hMpos k_star 0 e * dotProduct (x_swap ((completeGraph (K * M)).src e))
              (x_swap ((completeGraph (K * M)).dst e)) ≤
            blockK hMpos k_star 0 e * dotProduct (x ((completeGraph (K * M)).src e))
              (x ((completeGraph (K * M)).dst e)) := by
          intro e
          unfold blockK
          by_cases hb : blockOf hMpos ((completeGraph (K * M)).src e) =
              blockOf hMpos ((completeGraph (K * M)).dst e)
          · rw [if_pos hb, blockSpin_dot, if_pos hb, swapMember0To1_dot]
            split_ifs <;> linarith
          · rw [if_neg hb]; simp
        have h1lt : 1 < K * M := by nlinarith
        let i₁ : Fin (K * M) := ⟨1, h1lt⟩
        have h01 : i₀ ≠ i₁ := by intro h; have := congrArg Fin.val h; simp [i₀, i₁] at this
        let e₀ : Fin (strictPairs (K * M)).card := (strictPairsEquiv (K * M)).symm (mkStrictPair i₀ i₁ h01)
        have hlt_e0 : blockK hMpos k_star 0 e₀ * dotProduct (x_swap ((completeGraph (K * M)).src e₀))
              (x_swap ((completeGraph (K * M)).dst e₀)) <
            blockK hMpos k_star 0 e₀ * dotProduct (x ((completeGraph (K * M)).src e₀))
              (x ((completeGraph (K * M)).dst e₀)) := by
          have hsrc : (completeGraph (K * M)).src e₀ = i₀ := by
            unfold completeGraph e₀ mkStrictPair; simp [i₀, i₁]
          have hdst : (completeGraph (K * M)).dst e₀ = i₁ := by
            unfold completeGraph e₀ mkStrictPair; simp [i₀, i₁]
          have hb1 : blockOf hMpos i₁ = ⟨0, hK0⟩ := by
            ext; simp [i₁, blockOf, Nat.div_eq_of_lt (by omega : 1 < M)]
          rw [hsrc, hdst]
          have hbe : blockK hMpos k_star 0 e₀ = k_star := by
            unfold blockK; rw [hsrc, hdst, hi0_block, hb1]; simp
          rw [hbe, blockSpin_dot, if_pos (by rw [hi0_block, hb1]), swapMember0To1_dot]
          have hsc_ne : swapClass hK2 hMpos i₀ ≠ swapClass hK2 hMpos i₁ := by
            unfold swapClass; simp [i₀, i₁, hb1, Fin.ext_iff]
          rw [if_neg hsc_ne]; linarith
        exact Finset.sum_lt_sum (fun e _ => hle e) ⟨e₀, Finset.mem_univ e₀, hlt_e0⟩
      have hPR_le : Real.log (participationRatio (gramMatrix x_swap)) ≤
          Real.log (participationRatio (gramMatrix x)) := by
        have hPRx := (blockSpin_PR_and_S2 hK0 hK hMpos).1
        have hcard_sc : ∀ c : Fin K,
            (Finset.univ.filter fun i : Fin (K * M) => swapClass hK2 hMpos i = c).card =
              if c.val = 0 then M - 1 else if c.val = 1 then M + 1 else M := by
          intro c
          have hbij : (∑ i : Fin (K * M), if swapClass hK2 hMpos i = c then (1 : ℕ) else 0) =
              if c.val = 0 then M - 1 else if c.val = 1 then M + 1 else M := by
            have hsplit : (∑ i : Fin (K * M), if swapClass hK2 hMpos i = c then (1 : ℕ) else 0) =
                (if swapClass hK2 hMpos i₀ = c then 1 else 0) +
                ∑ i ∈ Finset.univ.erase i₀, if blockOf hMpos i = c then (1 : ℕ) else 0 := by
              rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i₀)]
              congr 1
              refine Finset.sum_congr rfl fun i hi => ?_
              have hne : i.val ≠ 0 := fun hz => (Finset.ne_of_mem_erase hi) (Fin.ext (by simp [i₀, hz]))
              simp [swapClass, hne]
            have horig : (if blockOf hMpos i₀ = c then (1 : ℕ) else 0) +
                (∑ i ∈ Finset.univ.erase i₀, if blockOf hMpos i = c then (1 : ℕ) else 0) = M := by
              rw [Finset.add_sum_erase Finset.univ (fun i => if blockOf hMpos i = c then (1 : ℕ) else 0)
                (Finset.mem_univ i₀)]
              simpa [Finset.sum_boole] using card_block_eq hMpos c
            have hsc0 : swapClass hK2 hMpos i₀ = ⟨1, by omega⟩ := by unfold swapClass; simp [i₀]
            rw [hsplit, hsc0]
            by_cases hc0 : c.val = 0
            · have hce0 : blockOf hMpos i₀ = c := Fin.ext (by simp [hi0_block, hc0])
              have hne1 : (⟨1, by omega⟩ : Fin K) ≠ c := by
                intro h; have := congrArg Fin.val h; dsimp at this; omega
              rw [if_pos hc0, if_neg hne1]
              rw [if_pos hce0] at horig; omega
            · by_cases hc1 : c.val = 1
              · have hce1 : (⟨1, by omega⟩ : Fin K) = c := Fin.ext hc1.symm
                have hne0 : blockOf hMpos i₀ ≠ c := fun h => hc0 (by rw [← h, hi0_block])
                rw [if_neg hc0, if_pos hc1, if_pos hce1]
                rw [if_neg hne0] at horig; omega
              · have hne1 : (⟨1, by omega⟩ : Fin K) ≠ c := fun h => hc1 (by rw [← h])
                have hne0 : blockOf hMpos i₀ ≠ c := fun h => hc0 (by rw [← h, hi0_block])
                rw [if_neg hc0, if_neg hc1, if_neg hne1]
                rw [if_neg hne0] at horig; omega
          simpa [Finset.sum_boole] using hbij
        have hfrob_swap : frobSq (gramMatrix x_swap) = (K : ℝ) * (M : ℝ) ^ 2 + 2 := by
          dsimp only [x_swap]
          unfold frobSq gramMatrix
          simp only [Matrix.of_apply, dot_eq_dotProduct, swapMember0To1_dot]
          have hrow : ∀ i : Fin (K * M),
              (∑ j : Fin (K * M), (if swapClass hK2 hMpos i = swapClass hK2 hMpos j then (1 : ℝ) else 0) ^ 2) =
              ((Finset.univ.filter fun j : Fin (K * M) => swapClass hK2 hMpos j = swapClass hK2 hMpos i).card : ℝ) := by
            intro i
            have h1 : ∀ j : Fin (K * M),
                (if swapClass hK2 hMpos i = swapClass hK2 hMpos j then (1 : ℝ) else 0) ^ 2 =
                if swapClass hK2 hMpos j = swapClass hK2 hMpos i then 1 else 0 := by
              intro j
              by_cases h : swapClass hK2 hMpos j = swapClass hK2 hMpos i
              · simp [h]
              · simp [h, Ne.symm h]
            simp_rw [h1, Finset.sum_boole]
          simp_rw [hrow]
          have hfiber : (∑ i : Fin (K * M),
              ((Finset.univ.filter fun j : Fin (K * M) => swapClass hK2 hMpos j = swapClass hK2 hMpos i).card : ℝ)) =
              ∑ c : Fin K, ((Finset.univ.filter fun j : Fin (K * M) => swapClass hK2 hMpos j = c).card : ℝ) ^ 2 := by
            have := Finset.sum_fiberwise_of_maps_to (s := Finset.univ) (t := Finset.univ)
              (g := swapClass hK2 hMpos) (fun _ _ => Finset.mem_univ _)
              (f := fun i => ((Finset.univ.filter fun j : Fin (K * M) => swapClass hK2 hMpos j = swapClass hK2 hMpos i).card : ℝ))
            rw [← this]
            refine Finset.sum_congr rfl fun c _ => ?_
            have hconst : ∀ i ∈ Finset.univ.filter (fun i => swapClass hK2 hMpos i = c),
                ((Finset.univ.filter fun j : Fin (K * M) => swapClass hK2 hMpos j = swapClass hK2 hMpos i).card : ℝ) =
                ((Finset.univ.filter fun j : Fin (K * M) => swapClass hK2 hMpos j = c).card : ℝ) := by
              intro i hi; rw [(Finset.mem_filter.mp hi).2]
            rw [Finset.sum_congr rfl hconst, Finset.sum_const, nsmul_eq_mul, sq]
          rw [hfiber]
          simp_rw [hcard_sc]
          have hterm : ∀ c : Fin K,
              ((if c.val = 0 then M - 1 else if c.val = 1 then M + 1 else M : ℕ) : ℝ) ^ 2 =
              (M : ℝ) ^ 2 + (if c = ⟨0, hK0⟩ then -2 * (M : ℝ) + 1 else 0) +
                (if c = ⟨1, by omega⟩ then 2 * (M : ℝ) + 1 else 0) := by
            intro c
            by_cases hc0 : c.val = 0
            · have hce0 : c = ⟨0, hK0⟩ := Fin.ext hc0
              have hne1 : c ≠ ⟨1, by omega⟩ := by
                intro h; have := congrArg Fin.val h; dsimp at this; omega
              rw [if_pos hc0, if_pos hce0, if_neg hne1, Nat.cast_sub (by omega : 1 ≤ M), Nat.cast_one]; ring
            · by_cases hc1 : c.val = 1
              · have hce1 : c = ⟨1, by omega⟩ := Fin.ext hc1
                have hne0 : c ≠ ⟨0, hK0⟩ := fun h => hc0 (congrArg Fin.val h)
                rw [if_neg hc0, if_pos hc1, if_neg hne0, if_pos hce1, Nat.cast_add, Nat.cast_one]; ring
              · have hne0 : c ≠ ⟨0, hK0⟩ := fun h => hc0 (congrArg Fin.val h)
                have hne1 : c ≠ ⟨1, by omega⟩ := fun h => hc1 (congrArg Fin.val h)
                rw [if_neg hc0, if_neg hc1, if_neg hne0, if_neg hne1]; ring
          simp_rw [hterm, Finset.sum_add_distrib, Finset.sum_ite_eq']
          simp only [Finset.mem_univ, ↓reduceIte, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
            nsmul_eq_mul]
          ring
        have hPR_swap : participationRatio (gramMatrix x_swap) =
            ((K * M : ℕ) : ℝ) ^ 2 / ((K : ℝ) * (M : ℝ) ^ 2 + 2) := by
          unfold participationRatio
          have htr : Matrix.trace (gramMatrix x_swap) = ((K * M : ℕ) : ℝ) := by
            unfold Matrix.trace Matrix.diag gramMatrix
            have h1 : ∀ i : Fin (K * M), dotProduct (x_swap i) (x_swap i) = 1 := hx_swap
            simp only [Matrix.of_apply, dot_eq_dotProduct, h1, Finset.sum_const, Finset.card_univ,
              Fintype.card_fin, nsmul_eq_mul, mul_one]
          rw [htr, hfrob_swap]
        rw [hPRx, hPR_swap]
        apply Real.log_le_log
        · have : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hK0
          have : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hMpos
          positivity
        · have : (0 : ℝ) < (K : ℝ) := Nat.cast_pos.mpr hK0
          have : (0 : ℝ) < (M : ℝ) := Nat.cast_pos.mpr hMpos
          rw [div_le_iff₀ (by positivity)]
          push_cast; nlinarith
      have hspec_le : T_spec * Real.log (participationRatio (gramMatrix x_swap)) ≤
          T_spec * Real.log (participationRatio (gramMatrix x)) :=
        mul_le_mul_of_nonneg_left hPR_le hT
      simp only [Pi.zero_apply, zero_dotProduct, Finset.sum_const_zero, add_zero]
      linarith
    have hmem_stat : ∀ i : Fin (K * M),
        tangentProjVec (x_swap i)
          (specFreeField (completeGraph (K * M)) T_spec 0 x_swap (memlessK k_star x_swap) i) = 0 := by
      intro i
      have hsite_rad : siteField (completeGraph (K * M)) (memlessK k_star x_swap) x_swap i =
          (∑ j : Fin (K * M), if (i ≠ j ∧ swapClass hK2 hMpos i = swapClass hK2 hMpos j) then k_star else 0) •
            x_swap i := by
        rw [siteField_completeGraph]
        ext a
        simp only [Finset.sum_apply, Pi.smul_apply, smul_eq_mul, Finset.sum_mul]
        refine Finset.sum_congr rfl fun j _ => ?_
        by_cases hne : i ≠ j
        · rw [dif_pos hne]
          simp only [Pi.smul_apply, smul_eq_mul]
          have hdot_e : dotProduct (x_swap ((completeGraph (K * M)).src
              ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne))))
              (x_swap ((completeGraph (K * M)).dst
              ((strictPairsEquiv (K * M)).symm (mkStrictPair i j hne)))) =
              dotProduct (x_swap i) (x_swap j) := by
            unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]
            split_ifs
            · rfl
            · exact dotProduct_comm _ _
          unfold memlessK
          rw [hdot_e, swapMember0To1_dot]
          by_cases hsc : swapClass hK2 hMpos i = swapClass hK2 hMpos j
          · have hxjeq : x_swap j = x_swap i := by unfold x_swap swapMember0To1; simp [hsc]
            rw [if_pos hsc, if_pos ⟨hne, hsc⟩, max_eq_left zero_le_one, mul_one, hxjeq]
          · rw [if_neg hsc, if_neg (by tauto), max_self, mul_zero, zero_mul, zero_mul]
        · rw [dif_neg hne, if_neg (by tauto), Pi.zero_apply, zero_mul]
      unfold specFreeField effField
      simp only [Pi.zero_apply, add_zero]
      have hlin : tangentProjVec (x_swap i)
          (siteField (completeGraph (K * M)) (memlessK k_star x_swap) x_swap i +
            spectralRepulsionField T_spec x_swap i) =
          tangentProjVec (x_swap i) (siteField (completeGraph (K * M)) (memlessK k_star x_swap) x_swap i) +
          tangentProjVec (x_swap i) (spectralRepulsionField T_spec x_swap i) := by
        unfold tangentProjVec; rw [dotProduct_add]; ext a; simp; ring
      rw [hlin, hswap_spec_rad i, add_zero, hsite_rad]
      unfold tangentProjVec
      rw [dotProduct_smul, smul_eq_mul]
      have hu1 : dotProduct (x_swap i) (x_swap i) = 1 := hx_swap i
      rw [hu1, mul_one, sub_self]
    exact ⟨hcap_sh, hshock, ⟨hswap_liv_tan, hswap_liv_dot, hswap_cap_lt, hmem_stat⟩⟩

end Node2CarvedNeighborhoods

/-! ## Section 3 — Node 3: `EXP-NEXT-19/20` Operator-Commutant Affinity & Multi-Sense Subspace Quarantine -/

section Node3OperatorCommutantAndMultiSense

/-- Squared Hilbert–Schmidt Operator-Commutant + Activity-Overlap affinity (`EXP-NEXT-19/20` Family 1):
`A(R₁, R₂) = ‖[R₁, R₂]‖_F² + ‖(R₁ - I)(R₂ - I)‖_F²`. -/
def commutantAffinity {D : ℕ} (R₁ R₂ : Matrix (Fin D) (Fin D) ℝ) : ℝ :=
  frobSq (R₁ * R₂ - R₂ * R₁) + frobSq ((R₁ - 1) * (R₂ - 1))

/-- Organ activity operator `H_ops = ∑_k (R_k - I)ᵀ (R_k - I)` (`EXP-NEXT-19/20` subspace recovery). -/
def activityOp {D m : ℕ} (ops : Fin m → Matrix (Fin D) (Fin D) ℝ) : Matrix (Fin D) (Fin D) ℝ :=
  ∑ k : Fin m, (ops k - 1)ᵀ * (ops k - 1)

private lemma frobSq_eq_trace_mul_transpose {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) :
    frobSq A = Matrix.trace (Aᵀ * A) := by
  unfold frobSq Matrix.trace Matrix.diag
  simp only [Matrix.mul_apply, Matrix.transpose_apply]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring

private lemma frobSq_conj_orth {D : ℕ} (U A : Matrix (Fin D) (Fin D) ℝ)
    (hUtU : Uᵀ * U = 1) (_hUUt : U * Uᵀ = 1) :
    frobSq (U * A * Uᵀ) = frobSq A := by
  rw [frobSq_eq_trace_mul_transpose, frobSq_eq_trace_mul_transpose]
  have h1 : (U * A * Uᵀ)ᵀ * (U * A * Uᵀ) = U * (Aᵀ * A) * Uᵀ := by
    simp only [Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.mul_assoc]
    have hmid : Uᵀ * (U * (A * Uᵀ)) = A * Uᵀ := by
      rw [← Matrix.mul_assoc Uᵀ U, hUtU, Matrix.one_mul]
    rw [hmid]
  rw [h1, Matrix.trace_mul_cycle, hUtU, Matrix.one_mul]

private lemma frobSq_comm_symm {D : ℕ} (A : Matrix (Fin D) (Fin D) ℝ) :
    frobSq (-A) = frobSq A := by
  unfold frobSq; simp

private lemma frobSq_mul_transpose_eq {D : ℕ} (A B : Matrix (Fin D) (Fin D) ℝ) :
    frobSq (A * B) = frobSq (Bᵀ * Aᵀ) := by
  rw [frobSq_eq_trace_mul_transpose, frobSq_eq_trace_mul_transpose]
  simp only [Matrix.transpose_mul, Matrix.transpose_transpose]
  rw [Matrix.trace_mul_comm (A * B), Matrix.mul_assoc]

/-- **Node 3 (`operator_commutant_affinity_and_multi_sense_subspace_quarantine_math`, `.mathematics`):**
Pure arbitrary-dimension `D` geometry bridging `EXP-NEXT-19/20` multi-organ discovery, multi-sense
orthogonal subspace shock quarantine, and Maxwell `Node 9` Theorem 4.1 multi-anchor caps:
1. **`O(D)`-Invariant Operator-Commutant + Activity-Overlap Affinity (`EXP-NEXT-19/20` Family 1):**
   (a) `0 ≤ commutantAffinity R₁ R₂` and exact orthogonality invariance
       `commutantAffinity (U R₁ Uᵀ) (U R₂ Uᵀ) = commutantAffinity R₁ R₂` for EVERY `U ∈ O(D)`
       (including improper reflections `det U = -1`, witnessed explicitly by `reflect2`);
   (b) Exact symmetry on orthogonal operators (`R₁ᵀ R₁ = R₂ᵀ R₂ = 1 → commutantAffinity R₁ R₂ = commutantAffinity R₂ R₁`);
   (c) Exact cross-organ vanishing (`commutantAffinity R₁ R₂ = 0` whenever `R₁ - 1 = P₁ (R₁ - 1) P₁`,
       `R₂ - 1 = P₂ (R₂ - 1) P₂` with `P₁ P₂ = P₂ P₁ = 0`), contrasted against exact isotropic covariance
       `(1/D) • 1` (zero Rayleigh spread `vᵀ Cov v - wᵀ Cov w = 0` for all unit `v, w`, defeating static PCA);
   (d) `activityOp` is symmetric PSD, `O(D)`-covariant (`U (activityOp ops) Uᵀ`), and annihilates
       every vector in `ker(P_c)` when each `ops k - 1 = (ops k - 1) * P_c`.
2. **Arbitrary-`D` Multi-Sense Subspace Shock Quarantine (`O(V_0)` Shock):**
   On `completeGraph (K * M)` in `ℝ^D` with `K` mutually orthogonal subspaces (`block i ≠ block j → x i · x j = 0`),
   applying ANY orthogonal shock `R₀` (`R₀ᵀ R₀ = 1`) preserving orthogonality to unshocked blocks
   (`block i = 0 → block j ≠ 0 → (R₀ *ᵥ x i) · x j = 0`):
   - Preserves `gramMatrix`, `gramDensity`, `participationRatio`, and `spectralRepulsionField` on every
     unshocked site `j` (`block j ≠ 0`) IDENTICALLY;
   - Conditional on ideal carved walls (`k_inter = 0`) + preserved orthogonality: exact `0` total shock
     leakage (`specFreeField ... x' k_liv j = specFreeField ... x k_liv j`);
   - Finite-time walls (`k_inter = k_wall`): exact shock-induced bond change
     `k_wall • ∑_{i ∈ B_0} (R₀ *ᵥ x i - x i)`, with frozen-`K` (`k_wall = k_* > 0`) leaking nonzero
     orthogonal disturbance whenever `∑_{i ∈ B_0} (R₀ *ᵥ x i - x i) ≠ 0`!
3. **Multi-Anchor Orthogonal Cap Disjointness (Preserving Maxwell `Node 9` Theorem 4.1):**
   For any orthogonal unit anchors `u₁, u₂ : Fin D → ℝ` (`u₁ · u₂ = 0`) and radii `0 ≤ ρ₁, ρ₂` with
   `ρ₁ + ρ₂ < π / 2`, `u₁ · u₂ < cos(ρ₁ + ρ₂)` and no unit state `x` lies in both closed caps
   `{x | cos ρ₁ ≤ u₁ · x}` and `{x | cos ρ₂ ≤ u₂ · x}`. -/
theorem operator_commutant_affinity_and_multi_sense_subspace_quarantine_math :
    ((∀ {D : ℕ} (R₁ R₂ U : Matrix (Fin D) (Fin D) ℝ),
        0 ≤ commutantAffinity R₁ R₂ ∧
        (Uᵀ * U = 1 → U * Uᵀ = 1 →
          commutantAffinity (U * R₁ * Uᵀ) (U * R₂ * Uᵀ) = commutantAffinity R₁ R₂) ∧
        (R₁ᵀ * R₁ = 1 → R₁ * R₁ᵀ = 1 → R₂ᵀ * R₂ = 1 → R₂ * R₂ᵀ = 1 →
          commutantAffinity R₁ R₂ = commutantAffinity R₂ R₁)) ∧
     (reflect2ᵀ * reflect2 = 1 ∧ reflect2 * reflect2ᵀ = 1 ∧ reflect2.det = -1) ∧
     (∀ {D : ℕ} (R₁ R₂ P₁ P₂ : Matrix (Fin D) (Fin D) ℝ),
        R₁ - 1 = P₁ * (R₁ - 1) * P₁ → R₂ - 1 = P₂ * (R₂ - 1) * P₂ →
        P₁ * P₂ = 0 → P₂ * P₁ = 0 →
        commutantAffinity R₁ R₂ = 0) ∧
     (∀ {D : ℕ} (v w : Fin D → ℝ), vecNormSq v = 1 → vecNormSq w = 1 →
        dotProduct v (((1 / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ)) *ᵥ v) -
        dotProduct w (((1 / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ)) *ᵥ w) = 0) ∧
     (∀ {D m : ℕ} (ops : Fin m → Matrix (Fin D) (Fin D) ℝ) (U P : Matrix (Fin D) (Fin D) ℝ),
        (activityOp ops)ᵀ = activityOp ops ∧
        (∀ v, 0 ≤ dotProduct v (activityOp ops *ᵥ v)) ∧
        (Uᵀ * U = 1 → U * Uᵀ = 1 →
          activityOp (fun k => U * ops k * Uᵀ) = U * activityOp ops * Uᵀ) ∧
        ((∀ k, ops k - 1 = (ops k - 1) * P) → ∀ v, P *ᵥ v = 0 → activityOp ops *ᵥ v = 0))) ∧
    (∀ {D K M : ℕ} (hM : 0 < M) (T_spec k_intra k_wall : ℝ)
      (x : Fin (K * M) → Fin D → ℝ) (R₀ : Matrix (Fin D) (Fin D) ℝ),
      R₀ᵀ * R₀ = 1 →
      (∀ i j, blockOf hM i ≠ blockOf hM j → dotProduct (x i) (x j) = 0) →
      (∀ i j, (blockOf hM i).val = 0 → (blockOf hM j).val ≠ 0 → dotProduct (R₀ *ᵥ x i) (x j) = 0) →
      let x' : Fin (K * M) → Fin D → ℝ := fun i =>
        if (blockOf hM i).val = 0 then R₀ *ᵥ x i else x i
      gramMatrix x' = gramMatrix x ∧
      gramDensity x' = gramDensity x ∧
      participationRatio (gramMatrix x') = participationRatio (gramMatrix x) ∧
      (∀ j, (blockOf hM j).val ≠ 0 →
        spectralRepulsionField T_spec x' j = spectralRepulsionField T_spec x j ∧
        specFreeField (completeGraph (K * M)) T_spec 0 x' (blockK hM k_intra 0) j =
          specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hM k_intra 0) j ∧
        specFreeField (completeGraph (K * M)) T_spec 0 x' (blockK hM k_intra k_wall) j -
          specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hM k_intra k_wall) j =
          k_wall • ∑ i ∈ Finset.univ.filter (fun i : Fin (K * M) => (blockOf hM i).val = 0),
            (R₀ *ᵥ x i - x i))) ∧
    (∀ {D : ℕ} (u₁ u₂ x : Fin D → ℝ) (ρ₁ ρ₂ : ℝ),
      vecNormSq u₁ = 1 → vecNormSq u₂ = 1 → vecNormSq x = 1 →
      dotProduct u₁ u₂ = 0 → 0 ≤ ρ₁ → 0 ≤ ρ₂ → ρ₁ + ρ₂ < Real.pi / 2 →
      dotProduct u₁ u₂ < Real.cos (ρ₁ + ρ₂) ∧
      ¬ (Real.cos ρ₁ ≤ dotProduct u₁ x ∧ Real.cos ρ₂ ≤ dotProduct u₂ x)) := by
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ?_, ?_⟩
  · intro D R₁ R₂ U
    refine ⟨?_, ?_, ?_⟩
    · unfold commutantAffinity frobSq
      exact add_nonneg (Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _)
        (Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => sq_nonneg _)
    · intro hUtU hUUt
      unfold commutantAffinity
      have hcomm : (U * R₁ * Uᵀ) * (U * R₂ * Uᵀ) - (U * R₂ * Uᵀ) * (U * R₁ * Uᵀ) =
          U * (R₁ * R₂ - R₂ * R₁) * Uᵀ := by
        have h1 : (U * R₁ * Uᵀ) * (U * R₂ * Uᵀ) = U * (R₁ * R₂) * Uᵀ := by
          simp only [Matrix.mul_assoc]
          have hmid : Uᵀ * (U * (R₂ * Uᵀ)) = R₂ * Uᵀ := by
            rw [← Matrix.mul_assoc Uᵀ U, hUtU, Matrix.one_mul]
          rw [hmid]
        have h2 : (U * R₂ * Uᵀ) * (U * R₁ * Uᵀ) = U * (R₂ * R₁) * Uᵀ := by
          simp only [Matrix.mul_assoc]
          have hmid : Uᵀ * (U * (R₁ * Uᵀ)) = R₁ * Uᵀ := by
            rw [← Matrix.mul_assoc Uᵀ U, hUtU, Matrix.one_mul]
          rw [hmid]
        rw [h1, h2, Matrix.mul_sub, Matrix.sub_mul]
      have hovlp : ((U * R₁ * Uᵀ) - 1) * ((U * R₂ * Uᵀ) - 1) =
          U * ((R₁ - 1) * (R₂ - 1)) * Uᵀ := by
        have hs1 : U * R₁ * Uᵀ - 1 = U * (R₁ - 1) * Uᵀ := by
          rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hUUt]
        have hs2 : U * R₂ * Uᵀ - 1 = U * (R₂ - 1) * Uᵀ := by
          rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hUUt]
        rw [hs1, hs2]
        simp only [Matrix.mul_assoc]
        have hmid : Uᵀ * (U * ((R₂ - 1) * Uᵀ)) = (R₂ - 1) * Uᵀ := by
          rw [← Matrix.mul_assoc Uᵀ U, hUtU, Matrix.one_mul]
        rw [hmid]
      rw [hcomm, hovlp, frobSq_conj_orth U _ hUtU hUUt, frobSq_conj_orth U _ hUtU hUUt]
    · intro hR1t hR1 hR2t hR2
      unfold commutantAffinity
      have hcomm : frobSq (R₁ * R₂ - R₂ * R₁) = frobSq (R₂ * R₁ - R₁ * R₂) := by
        rw [← frobSq_comm_symm (R₂ * R₁ - R₁ * R₂), neg_sub]
      have hovlp : frobSq ((R₁ - 1) * (R₂ - 1)) = frobSq ((R₂ - 1) * (R₁ - 1)) := by
        -- For orthogonal R₁, R₂: (R₁ - 1)ᵀ = R₁ᵀ - 1 = -R₁ᵀ (R₁ - 1) and
        -- ((R₁ - 1)(R₂ - 1))ᵀ = (R₂ᵀ - 1)(R₁ᵀ - 1) = R₂ᵀ (R₂ - 1) ... wait:
        -- (R₂ - 1)ᵀ = R₂ᵀ - 1 = -(R₂ - 1) * R₂ᵀ!
        -- So ((R₁ - 1)(R₂ - 1))ᵀ = (R₂ᵀ - 1)(R₁ᵀ - 1) = (-R₂ᵀ(R₂ - 1)) * (-(R₁ - 1) R₁ᵀ) = R₂ᵀ ((R₂ - 1)(R₁ - 1)) R₁ᵀ!
        rw [frobSq_mul_transpose_eq]
        have h2 : (R₂ - 1)ᵀ = -(R₂ᵀ * (R₂ - 1)) := by
          rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.mul_sub, hR2t, Matrix.mul_one, neg_sub]
        have h1 : (R₁ - 1)ᵀ = -((R₁ - 1) * R₁ᵀ) := by
          rw [Matrix.transpose_sub, Matrix.transpose_one, Matrix.sub_mul, hR1, Matrix.one_mul, neg_sub]
        rw [h2, h1, neg_mul_neg]
        have hconj : R₂ᵀ * (R₂ - 1) * ((R₁ - 1) * R₁ᵀ) = R₂ᵀ * ((R₂ - 1) * (R₁ - 1)) * R₁ᵀ := by
          simp only [Matrix.mul_assoc]
        rw [hconj]
        -- frobSq (R₂ᵀ * M * R₁ᵀ) = trace ((R₂ᵀ M R₁ᵀ)ᵀ (R₂ᵀ M R₁ᵀ)) = trace (R₁ Mᵀ R₂ R₂ᵀ M R₁ᵀ) = trace (Mᵀ M) = frobSq M!
        rw [frobSq_eq_trace_mul_transpose, frobSq_eq_trace_mul_transpose]
        have hprod : (R₂ᵀ * ((R₂ - 1) * (R₁ - 1)) * R₁ᵀ)ᵀ * (R₂ᵀ * ((R₂ - 1) * (R₁ - 1)) * R₁ᵀ) =
            R₁ * (((R₂ - 1) * (R₁ - 1))ᵀ * ((R₂ - 1) * (R₁ - 1))) * R₁ᵀ := by
          simp only [Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.mul_assoc]
          have hmid : R₂ * (R₂ᵀ * ((R₂ - 1) * ((R₁ - 1) * R₁ᵀ))) = (R₂ - 1) * ((R₁ - 1) * R₁ᵀ) := by
            rw [← Matrix.mul_assoc R₂ R₂ᵀ, hR2, Matrix.one_mul]
          rw [hmid]
        rw [hprod, Matrix.trace_mul_cycle, hR1t, Matrix.one_mul]
      rw [hcomm, hovlp]
  · refine ⟨?_, ?_, ?_⟩
    · ext i j; fin_cases i <;> fin_cases j <;> simp [reflect2, Matrix.mul_apply, Fin.sum_univ_two]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [reflect2, Matrix.mul_apply, Fin.sum_univ_two]
    · rw [Matrix.det_fin_two]; simp [reflect2]
  · intro D R₁ R₂ P₁ P₂ h1 h2 h12 h21
    have hD12 : (R₁ - 1) * (R₂ - 1) = 0 := by
      rw [h1, h2]
      calc P₁ * (R₁ - 1) * P₁ * (P₂ * (R₂ - 1) * P₂)
          = P₁ * (R₁ - 1) * (P₁ * P₂) * (R₂ - 1) * P₂ := by simp only [Matrix.mul_assoc]
        _ = 0 := by rw [h12]; simp
    have hD21 : (R₂ - 1) * (R₁ - 1) = 0 := by
      rw [h1, h2]
      calc P₂ * (R₂ - 1) * P₂ * (P₁ * (R₁ - 1) * P₁)
          = P₂ * (R₂ - 1) * (P₂ * P₁) * (R₁ - 1) * P₁ := by simp only [Matrix.mul_assoc]
        _ = 0 := by rw [h21]; simp
    have hcomm : R₁ * R₂ - R₂ * R₁ = 0 := by
      have hid : R₁ * R₂ - R₂ * R₁ = (R₁ - 1) * (R₂ - 1) - (R₂ - 1) * (R₁ - 1) := by
        noncomm_ring
      rw [hid, hD12, hD21, sub_self]
    unfold commutantAffinity
    rw [hcomm, hD12]
    unfold frobSq; simp
  · intro D v w hv hw
    simp only [Matrix.smul_mulVec, Matrix.one_mulVec, dotProduct_smul, smul_eq_mul]
    have h1 : dotProduct v v = 1 := hv
    have h2 : dotProduct w w = 1 := hw
    rw [h1, h2, sub_self]
  · intro D m ops U P
    refine ⟨?_, ?_, ?_, ?_⟩
    · unfold activityOp
      rw [Matrix.transpose_sum]
      refine Finset.sum_congr rfl fun k _ => by simp [Matrix.transpose_mul]
    · intro v
      unfold activityOp
      rw [Matrix.sum_mulVec, dotProduct_sum]
      refine Finset.sum_nonneg fun k _ => ?_
      rw [← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose,
        Matrix.transpose_transpose]
      unfold dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
    · intro hUtU hUUt
      unfold activityOp
      rw [Finset.mul_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun k _ => ?_
      have hsub : U * ops k * Uᵀ - 1 = U * (ops k - 1) * Uᵀ := by
        rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_one, hUUt]
      rw [hsub]
      simp only [Matrix.transpose_mul, Matrix.transpose_transpose, Matrix.mul_assoc]
      have hmid : Uᵀ * (U * ((ops k - 1) * Uᵀ)) = (ops k - 1) * Uᵀ := by
        rw [← Matrix.mul_assoc Uᵀ U, hUtU, Matrix.one_mul]
      rw [hmid]
    · intro hP v hv
      unfold activityOp
      rw [Matrix.sum_mulVec]
      refine Finset.sum_eq_zero fun k _ => ?_
      rw [hP k, ← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hv, Matrix.mulVec_zero,
        Matrix.mulVec_zero]
  · -- Part 2: Arbitrary-D multi-sense subspace shock quarantine
    intro D K M hM T_spec k_intra k_wall x R₀ hR₀ horth hR_orth x'
    have hRdot : ∀ u w : Fin D → ℝ, dotProduct (R₀ *ᵥ u) (R₀ *ᵥ w) = dotProduct u w := by
      intro u w
      rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hR₀,
        Matrix.one_mulVec]
    have hgram : gramMatrix x' = gramMatrix x := by
      ext i l
      unfold gramMatrix x'
      simp only [Matrix.of_apply, dot_eq_dotProduct]
      split_ifs with h1 h2 h3
      · exact hRdot (x i) (x l)
      · rw [hR_orth i l h1 h2, horth i l (fun heq => h2 (by rw [← heq, h1]))]
      · rw [dotProduct_comm, hR_orth l i h3 h1, horth i l (fun heq => h1 (by rw [heq, h3]))]
      · rfl
    have hdens : gramDensity x' = gramDensity x := by unfold gramDensity; rw [hgram]
    have hPR : participationRatio (gramMatrix x') = participationRatio (gramMatrix x) := by rw [hgram]
    refine ⟨hgram, hdens, hPR, fun j hj0 => ?_⟩
    have hspec : spectralRepulsionField T_spec x' j = spectralRepulsionField T_spec x j := by
      unfold spectralRepulsionField
      rw [hPR]
      congr 1
      ext a
      rw [nematicCov_mulVec_eq, nematicCov_mulVec_eq]
      congr 1
      refine Finset.sum_congr rfl fun i _ => ?_
      have hdot_ji : dotProduct (x' j) (x' i) = dotProduct (x j) (x i) := by
        have := congr_fun (congr_fun hgram j) i; simpa [gramMatrix, dot_eq_dotProduct] using this
      rw [hdot_ji]
      by_cases hi0 : (blockOf hM i).val = 0
      · have hz : dotProduct (x j) (x i) = 0 := horth j i (fun heq => hj0 (by rw [heq, hi0]))
        simp [hz]
      · unfold x'; simp [hi0]
    have hbond_diff : ∀ kw : ℝ,
        siteField (completeGraph (K * M)) (blockK hM k_intra kw) x' j -
          siteField (completeGraph (K * M)) (blockK hM k_intra kw) x j =
        kw • ∑ i ∈ Finset.univ.filter (fun i : Fin (K * M) => (blockOf hM i).val = 0),
          (R₀ *ᵥ x i - x i) := by
      intro kw
      rw [siteField_completeGraph, siteField_completeGraph]
      ext a
      simp only [Pi.sub_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
      rw [← Finset.sum_sub_distrib, Finset.mul_sum, Finset.sum_filter]
      refine Finset.sum_congr rfl fun i _ => ?_
      by_cases hne : j ≠ i
      · rw [dif_pos hne, dif_pos hne]
        have hiff : (blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm (mkStrictPair j i hne))) =
            blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm (mkStrictPair j i hne)))) ↔
            blockOf hM j = blockOf hM i := by
          unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]; split_ifs <;> simp [eq_comm]
        unfold blockK x'
        by_cases hi0 : (blockOf hM i).val = 0
        · have hbj : blockOf hM j ≠ blockOf hM i := fun heq => hj0 (by rw [heq, hi0])
          rw [if_neg (mt hiff.mp hbj), if_pos hi0, if_pos hi0]
          simp only [Pi.smul_apply, smul_eq_mul]; ring
        · rw [if_neg hi0, if_neg hi0, sub_self]
      · push Not at hne; subst hne; simp [hj0]
    have hideal : specFreeField (completeGraph (K * M)) T_spec 0 x' (blockK hM k_intra 0) j =
        specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hM k_intra 0) j := by
      have h0 := hbond_diff 0
      simp only [zero_smul, sub_eq_zero] at h0
      unfold specFreeField effField
      rw [h0, hspec]
    have hwall : specFreeField (completeGraph (K * M)) T_spec 0 x' (blockK hM k_intra k_wall) j -
        specFreeField (completeGraph (K * M)) T_spec 0 x (blockK hM k_intra k_wall) j =
        k_wall • ∑ i ∈ Finset.univ.filter (fun i : Fin (K * M) => (blockOf hM i).val = 0),
          (R₀ *ᵥ x i - x i) := by
      unfold specFreeField effField
      rw [hspec]
      simp only [Pi.zero_apply, add_zero]
      have h1 : siteField (completeGraph (K * M)) (blockK hM k_intra k_wall) x' j +
          spectralRepulsionField T_spec x j -
          (siteField (completeGraph (K * M)) (blockK hM k_intra k_wall) x j +
          spectralRepulsionField T_spec x j) =
          siteField (completeGraph (K * M)) (blockK hM k_intra k_wall) x' j -
          siteField (completeGraph (K * M)) (blockK hM k_intra k_wall) x j := by abel
      rw [h1, hbond_diff k_wall]
    exact ⟨hspec, hideal, hwall⟩
  · -- Part 3: Multi-anchor orthogonal cap disjointness (directly consuming Node 9!)
    intro D u₁ u₂ x ρ₁ ρ₂ hu₁ hu₂ hx horth hρ₁ hρ₂ hsum
    have hcos_pos : 0 < Real.cos (ρ₁ + ρ₂) :=
      Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], hsum⟩
    have hlt : dotProduct u₁ u₂ < Real.cos (ρ₁ + ρ₂) := by linarith
    refine ⟨hlt, ?_⟩
    exact activity_fatigue_bells_and_live_context_cap_mathematics.2.2.2.2.1.2.2
      u₁ u₂ x ρ₁ ρ₂ hu₁ hu₂ hx hρ₁ hρ₂ (by linarith [Real.pi_pos]) hlt

end Node3OperatorCommutantAndMultiSense

/-! ## Section 4 — Node 4: Exact Coarse-Scale Meta-Oscillator Reduction & 4-Tier Timescale Hierarchy -/

section Node4CoarseGrainingAndTimescales

/-- Lifted `K * M`-site coupling vector from uniform intra-block `k_intra` and macro inter-block
coupling vector `k_macro : Fin (strictPairs K).card → ℝ`. -/
def liftedBlockK {K M : ℕ} (hM : 0 < M) (k_intra : ℝ)
    (k_macro : Fin (strictPairs K).card → ℝ) (e : Fin (strictPairs (K * M)).card) : ℝ :=
  if h : blockOf hM ((completeGraph (K * M)).src e) = blockOf hM ((completeGraph (K * M)).dst e) then
    k_intra
  else
    k_macro ((strictPairsEquiv K).symm
      (mkStrictPair (blockOf hM ((completeGraph (K * M)).src e))
        (blockOf hM ((completeGraph (K * M)).dst e)) h))

/-- Explicit macro-scale effective-field definition `H_macro(u)_c` for `K` locked equal-size (`M`)
meta-oscillators with extensive interface `M² k_macro`, coherent drive `M h_c`, and exact macro spectral
repulsion (used in the tangent-projected coarse-graining identity; not a separately proved gradient theorem). -/
def macroMetaGradF {K : ℕ} (M : ℕ) (T_spec : ℝ) (h : Fin K → Fin 3 → ℝ)
    (u : Fin K → Fin 3 → ℝ) (k_macro : Fin (strictPairs K).card → ℝ) (c : Fin K) : Fin 3 → ℝ :=
  siteField (completeGraph K) (fun e => ((M : ℝ) ^ 2) * k_macro e) u c +
    (M : ℝ) • h c + spectralRepulsionField T_spec u c

private lemma lift_gram_frob_PR_S2 {K M : ℕ} (hK : 0 < K) (hM : 0 < M)
    (u : Fin K → Fin 3 → ℝ) (hu : ∀ c, vecNormSq (u c) = 1) :
    let x_lift : Fin (K * M) → Fin 3 → ℝ := fun i => u (blockOf hM i)
    frobSq (gramDensity x_lift) = frobSq (gramDensity u) ∧
    participationRatio (gramMatrix x_lift) = participationRatio (gramMatrix u) ∧
    renyi2Entropy (gramDensity x_lift) = renyi2Entropy (gramDensity u) ∧
    nematicCov x_lift = nematicCov u := by
  intro x_lift
  have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK.ne'
  have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM.ne'
  have hfrobG : frobSq (gramMatrix x_lift) = (M : ℝ) ^ 2 * frobSq (gramMatrix u) := by
    unfold frobSq gramMatrix x_lift
    simp only [Matrix.of_apply]
    rw [sum_fin_KM_eq_blocks]
    simp_rw [sum_fin_KM_eq_blocks, blockOf_blockEquiv]
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun c _ => ?_
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, Finset.mul_sum]
    refine Finset.sum_congr rfl fun c' _ => by ring
  have htr_x : Matrix.trace (gramMatrix x_lift) = (M : ℝ) * Matrix.trace (gramMatrix u) := by
    unfold Matrix.trace Matrix.diag gramMatrix x_lift
    simp only [Matrix.of_apply]
    rw [sum_fin_KM_eq_blocks]
    simp_rw [blockOf_blockEquiv, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      ← Finset.mul_sum]
  have hfrob_dens : frobSq (gramDensity x_lift) = frobSq (gramDensity u) := by
    have hpull : ∀ {n : ℕ} (z : Fin n → Fin 3 → ℝ),
        frobSq (gramDensity z) = ((1 : ℝ) / (n : ℝ)) ^ 2 * frobSq (gramMatrix z) := by
      intro n z
      unfold frobSq gramDensity
      simp only [Matrix.smul_apply, smul_eq_mul]
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [hpull x_lift, hpull u, hfrobG]
    push_cast; field_simp [hKne, hMne]
  have hPR : participationRatio (gramMatrix x_lift) = participationRatio (gramMatrix u) := by
    unfold participationRatio
    rw [htr_x, hfrobG]
    have hM2 : (M : ℝ) ^ 2 ≠ 0 := pow_ne_zero 2 hMne
    have hnum : ((M : ℝ) * Matrix.trace (gramMatrix u)) ^ 2 =
        (M : ℝ) ^ 2 * (Matrix.trace (gramMatrix u)) ^ 2 := by ring
    rw [hnum, mul_div_mul_left _ _ hM2]
  have hS2 : renyi2Entropy (gramDensity x_lift) = renyi2Entropy (gramDensity u) := by
    unfold renyi2Entropy
    rw [trace_sq_eq_frobSq_p4 (gramDensity_transpose_p4 x_lift),
      trace_sq_eq_frobSq_p4 (gramDensity_transpose_p4 u), hfrob_dens]
  have hnem : nematicCov x_lift = nematicCov u := by
    ext a b
    unfold nematicCov x_lift
    rw [sum_fin_KM_eq_blocks]
    simp_rw [blockOf_blockEquiv, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      ← Finset.mul_sum]
    push_cast; field_simp [hKne, hMne]
  have _ := hu
  exact ⟨hfrob_dens, hPR, hS2, hnem⟩

/-- **Node 4 (`coarse_scale_meta_oscillator_reduction_and_timescale_hierarchy`, `.rooted`,
`spine_law_strict`):**
Extends the exact same Spectral-Free Maxwell law (`s2SpectralFreeCap` + `Spine.clr`) across coarse
scale (`N = K * M → K` meta-oscillators) AND emergent memory timescales with zero extra gates:
1. **Exact Equal-Block Coarse-Graining (`N = K * M → K`, `0 < K`, `0 < M`):**
   When each equal neighborhood `B_c` (`c : Fin K`) is internally locked (`x_lift i = u (block i)`),
   with coherent drive `h_lift i = h (block i)`, uniform intra-block coupling `k_intra ≥ 0`, and
   intensive inter-block couplings `k_macro ≥ 0`:
   - Exact Gram-purity, `PR`, and `S₂` invariance (`N = K * M → K`, zero spectral coarse-graining error);
   - Exact `s2SpectralFreeCap` macro reduction with extensive alignment `M² k_macro`, **`M²`-replicated
     intensive maintenance** `-M² profileCost0 r0Profile r k_macro` (NOT a single cost on `M² k`),
     coherent macro drive `M h_c`, and intra-block locked surplus `K * (M * (M - 1) / 2) * (k_intra - U_r(k_intra))`;
   - **Exact rescaled macro spin mobility `α / M` (and gyro rate `γ / M` on `S²`):** For every micro-site `i ∈ B_c`,
     `specFreeField` equals `(M - 1) k_intra • u c + (1 / M) • macroMetaGradF M T_spec h u k_macro c`;
     projecting with `tangentProjVec` drops the radial intra-block term `(M - 1) k_intra • u c`, giving
     `tangentProjVec (x_lift i) (specFreeField (completeGraph (K * M)) T_spec h_lift x_lift k_lift i) =
      (1 / M) • tangentProjVec (u c) (macroMetaGradF M T_spec h u k_macro c)` (where `macroMetaGradF` is
     the explicit macro effective-field definition, not a separately proved gradient identity);
   - **Exact intensive `Spine.clr` bond law on every inter-block edge** (`vecProfileClr = Spine.clr` on
     `k_macro`), with orthogonal macro interface cooling `K_macro(t) = M² k₀ exp(-2 η t / r)` obeying
     `d/dt K_macro = M² * Spine.clr η r⁻¹ (π/2) (K_macro / M²)`.
2. **Conditional 4-Tier Memory Timescale Ordering (Bessel-Derived `λ_bond < λ_wall` + Explicit Premises):**
   At any supercritical `r > 4` and `k_* > 0` with `Spine.clr 1 r⁻¹ 0 k_* = 0`:
   - Exact `HasDerivAt (fun k => Spine.clr η r⁻¹ 0 k) (-(η * (2 / r - (1 - R0 k_* ^ 2 - R0 k_* / k_*)))) k_*`;
   - Bessel-derived strict bond-vs-wall separation `0 < λ_bond < λ_wall = 2 η / r` (locked intra-organ
     memory relaxes strictly slower than fixed-`c = 0` cross-organ wall carving at the same `(η, r)`);
   - Under the explicit premises `0 < T_spec`, `12 * T_spec / (K * M) < M * k_*`, and
     `2 * η / r < 8 * α * T_spec / (K * M)`, yields the conditional 4-tier ordering:
     `0 < λ_bond < λ_wall < λ_angle < λ_intra_unused < λ_intra_sat`. -/
theorem coarse_scale_meta_oscillator_reduction_and_timescale_hierarchy :
    (∀ {K M : ℕ} (hK : 0 < K) (hM : 0 < M) (r T_spec η k_intra : ℝ)
      (h u : Fin K → Fin 3 → ℝ) (hu : ∀ c, vecNormSq (u c) = 1)
      (k_macro : Fin (strictPairs K).card → ℝ),
      0 < r → 0 ≤ k_intra → (∀ e, 0 ≤ k_macro e) →
      let x_lift : Fin (K * M) → Fin 3 → ℝ := fun i => u (blockOf hM i)
      let hx_lift : ∀ i, vecNormSq (x_lift i) = 1 := fun i => hu (blockOf hM i)
      let h_lift : Fin (K * M) → Fin 3 → ℝ := fun i => h (blockOf hM i)
      let k_lift := liftedBlockK hM k_intra k_macro
      frobSq (gramDensity x_lift) = frobSq (gramDensity u) ∧
      participationRatio (gramMatrix x_lift) = participationRatio (gramMatrix u) ∧
      renyi2Entropy (gramDensity x_lift) = renyi2Entropy (gramDensity u) ∧
      s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_lift x_lift hx_lift k_lift =
        (∑ e : Fin (strictPairs K).card,
          ((M : ℝ) ^ 2) * (k_macro e * dotProduct (u ((completeGraph K).src e)) (u ((completeGraph K).dst e)) -
            profileCost0 r0Profile r (k_macro e))) +
        (∑ c : Fin K, dotProduct ((M : ℝ) • h c) (u c)) +
        T_spec * Real.log (participationRatio (gramMatrix u)) +
        ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra) ∧
      (∀ i : Fin (K * M),
        tangentProjVec (x_lift i) (specFreeField (completeGraph (K * M)) T_spec h_lift x_lift k_lift i) =
          (1 / (M : ℝ)) • tangentProjVec (u (blockOf hM i))
            (macroMetaGradF M T_spec h u k_macro (blockOf hM i))) ∧
      (∀ e : Fin (strictPairs (K * M)).card,
        ∀ hne : blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e),
          let c₁ := blockOf hM ((completeGraph (K * M)).src e)
          let c₂ := blockOf hM ((completeGraph (K * M)).dst e)
          let eM := (strictPairsEquiv K).symm (mkStrictPair c₁ c₂ hne)
          vecProfileClr r0Profile η r (x_lift ((completeGraph (K * M)).src e))
            (x_lift ((completeGraph (K * M)).dst e)) (k_lift e) =
            Spine.clr η r⁻¹ (vecBondAngle (u c₁) (u c₂)) (k_macro eM)) ∧
      (∀ k₀ t : ℝ,
        HasDerivAt (fun s => ((M : ℝ) ^ 2) * (k₀ * Real.exp (-(2 * η * s / r))))
          (((M : ℝ) ^ 2) * Spine.clr η r⁻¹ (Real.pi / 2)
            ((((M : ℝ) ^ 2) * (k₀ * Real.exp (-(2 * η * t / r)))) / ((M : ℝ) ^ 2))) t)) ∧
    (∀ {K M : ℕ} (hK : 0 < K) (hM : 2 ≤ M) (r T_spec α η k_star : ℝ),
      4 < r → 0 < α → 0 < η → 0 < k_star → Spine.clr 1 r⁻¹ 0 k_star = 0 →
      let R0' : ℝ := 1 - R0 k_star ^ 2 - R0 k_star / k_star
      let lam_bond : ℝ := η * (2 / r - R0')
      let lam_wall : ℝ := 2 * η / r
      let lam_angle : ℝ := 8 * α * T_spec / ((K * M : ℕ) : ℝ)
      let lam_intra_unused : ℝ := α * ((M : ℝ) * k_star - 4 * T_spec / ((K * M : ℕ) : ℝ))
      let lam_intra_sat : ℝ := α * ((M : ℝ) * k_star)
      HasDerivAt (fun k => Spine.clr η r⁻¹ 0 k) (-lam_bond) k_star ∧
      0 < lam_bond ∧ lam_bond < lam_wall ∧
      (0 < T_spec →
        12 * T_spec / ((K * M : ℕ) : ℝ) < (M : ℝ) * k_star →
        2 * η / r < 8 * α * T_spec / ((K * M : ℕ) : ℝ) →
        0 < lam_bond ∧ lam_bond < lam_wall ∧ lam_wall < lam_angle ∧
          lam_angle < lam_intra_unused ∧ lam_intra_unused < lam_intra_sat)) := by
  refine ⟨?_, ?_⟩
  · -- Part 1: Coarse-graining N = K * M -> K
    intro K M hK hM r T_spec η k_intra h u hu k_macro _ hk_in hk_mac x_lift hx_lift h_lift k_lift
    have hKne : (K : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hK.ne'
    have hMne : (M : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hM.ne'
    have hgram := lift_gram_frob_PR_S2 hK hM u hu
    have hk_lift_nn : ∀ e, 0 ≤ k_lift e := fun e => by
      unfold k_lift liftedBlockK; split_ifs; exact hk_in; exact hk_mac _
    -- Exact s2SpectralFreeCap decomposition via symmetric double sum
    have hcap_eq : s2SpectralFreeCap r0Profile (completeGraph (K * M)) r T_spec h_lift x_lift hx_lift k_lift =
        (∑ e : Fin (strictPairs K).card,
          ((M : ℝ) ^ 2) * (k_macro e * dotProduct (u ((completeGraph K).src e)) (u ((completeGraph K).dst e)) -
            profileCost0 r0Profile r (k_macro e))) +
        (∑ c : Fin K, dotProduct ((M : ℝ) • h c) (u c)) +
        T_spec * Real.log (participationRatio (gramMatrix u)) +
        ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra) := by
      unfold s2SpectralFreeCap
      rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_p4 r0Profile _ r h_lift x_lift hx_lift k_lift hk_lift_nn,
        hgram.2.1]
      unfold sdNetworkFreeCap
      have hfield : (∑ i : Fin (K * M), dotProduct (h_lift i) (x_lift i)) =
          ∑ c : Fin K, dotProduct ((M : ℝ) • h c) (u c) := by
        rw [sum_fin_KM_eq_blocks]
        refine Finset.sum_congr rfl fun c _ => ?_
        simp only [h_lift, x_lift, blockOf_blockEquiv, Finset.sum_const, Finset.card_univ,
          Fintype.card_fin, nsmul_eq_mul, smul_dotProduct, smul_eq_mul]
      -- Compute 2 * ∑_e (k_lift e * dot - cost(k_lift e)) directly via two_mul_sum_completeGraph_symm!
      let g_edge : Fin (K * M) → Fin (K * M) → ℝ := fun i j =>
        if hne : i ≠ j then
          let e := (strictPairsEquiv (K * M)).symm (mkStrictPair i j hne)
          k_lift e * dotProduct (x_lift i) (x_lift j) - profileCost0 r0Profile r (k_lift e)
        else 0
      have hg_sym : ∀ i j, g_edge i j = g_edge j i := by
        intro i j
        unfold g_edge
        by_cases hne : i ≠ j
        · rw [dif_pos hne, dif_pos hne.symm, dotProduct_comm (x_lift i) (x_lift j)]
          have heq : mkStrictPair i j hne = mkStrictPair j i hne.symm := by
            apply Subtype.ext; unfold mkStrictPair
            rcases lt_or_gt_of_ne hne with hlt | hgt
            · simp [hlt, not_lt.mpr hlt.le]
            · simp [hgt, not_lt.mpr hgt.le]
          rw [heq]
        · push Not at hne; subst hne; simp
      have hsum_net : (∑ e : Fin (strictPairs (K * M)).card,
          (k_lift e * dotProduct (x_lift ((completeGraph (K * M)).src e))
            (x_lift ((completeGraph (K * M)).dst e)) - profileCost0 r0Profile r (k_lift e))) =
          ∑ e : Fin (strictPairs (K * M)).card,
            g_edge ((completeGraph (K * M)).src e) ((completeGraph (K * M)).dst e) := by
        refine Finset.sum_congr rfl fun e _ => ?_
        unfold g_edge
        have hlt := completeGraph_src_lt_dst e
        rw [dif_pos hlt.ne]
        have he_eq : (strictPairsEquiv (K * M)).symm
            (mkStrictPair ((completeGraph (K * M)).src e) ((completeGraph (K * M)).dst e) hlt.ne) = e := by
          apply (strictPairsEquiv (K * M)).injective; apply Subtype.ext
          unfold mkStrictPair
          simp only [Equiv.apply_symm_apply]
          rw [dif_pos hlt]; exact Prod.mk.eta
        rw [he_eq]
      have h2net := two_mul_sum_completeGraph_symm g_edge hg_sym
      -- Evaluate RHS of h2net by splitting into blocks (c, r) and (c', r')
      let g_mac : Fin K → Fin K → ℝ := fun c c' =>
        if hne : c ≠ c' then
          let eM := (strictPairsEquiv K).symm (mkStrictPair c c' hne)
          k_macro eM * dotProduct (u c) (u c') - profileCost0 r0Profile r (k_macro eM)
        else 0
      have hg_mac_sym : ∀ c c', g_mac c c' = g_mac c' c := by
        intro c c'; unfold g_mac
        by_cases hne : c ≠ c'
        · rw [dif_pos hne, dif_pos hne.symm, dotProduct_comm (u c) (u c')]
          have heq : mkStrictPair c c' hne = mkStrictPair c' c hne.symm := by
            apply Subtype.ext; unfold mkStrictPair
            rcases lt_or_gt_of_ne hne with hlt | hgt
            · simp [hlt, not_lt.mpr hlt.le]
            · simp [hgt, not_lt.mpr hgt.le]
          rw [heq]
        · push Not at hne; subst hne; simp
      have h2mac := two_mul_sum_completeGraph_symm g_mac hg_mac_sym
      have hmac_sum : (∑ e : Fin (strictPairs K).card,
          g_mac ((completeGraph K).src e) ((completeGraph K).dst e)) =
          ∑ e : Fin (strictPairs K).card,
            (k_macro e * dotProduct (u ((completeGraph K).src e)) (u ((completeGraph K).dst e)) -
              profileCost0 r0Profile r (k_macro e)) := by
        refine Finset.sum_congr rfl fun e _ => ?_
        unfold g_mac
        have hlt := completeGraph_src_lt_dst e
        rw [dif_pos hlt.ne]
        have he_eq : (strictPairsEquiv K).symm
            (mkStrictPair ((completeGraph K).src e) ((completeGraph K).dst e) hlt.ne) = e := by
          apply (strictPairsEquiv K).injective; apply Subtype.ext
          unfold mkStrictPair
          simp only [Equiv.apply_symm_apply]
          rw [dif_pos hlt]; exact Prod.mk.eta
        rw [he_eq]
      rw [hmac_sum] at h2mac
      have hrhs_eval : (∑ i : Fin (K * M), ∑ j : Fin (K * M), if i ≠ j then g_edge i j else 0) =
          (M : ℝ) ^ 2 * (∑ c : Fin K, ∑ c' : Fin K, if c ≠ c' then g_mac c c' else 0) +
          (K : ℝ) * ((M : ℝ) * ((M : ℝ) - 1)) * (k_intra - profileCost0 r0Profile r k_intra) := by
        rw [sum_fin_KM_eq_blocks]
        simp_rw [sum_fin_KM_eq_blocks]
        have hblock_pair : ∀ (c c' : Fin K),
            (∑ r₁ : Fin M, ∑ r₂ : Fin M,
              if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
                g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0) =
            if c ≠ c' then (M : ℝ) ^ 2 * g_mac c c'
            else (M : ℝ) * ((M : ℝ) - 1) * (k_intra - profileCost0 r0Profile r k_intra) := by
          intro c c'
          by_cases hcc : c = c'
          · subst hcc
            rw [if_neg (not_not.mpr rfl)]
            have hterm : ∀ r₁ r₂ : Fin M,
                (if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c, r₂) then
                  g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c, r₂)) else 0) =
                if r₁ ≠ r₂ then k_intra - profileCost0 r0Profile r k_intra else 0 := by
              intro r₁ r₂
              by_cases hr12 : r₁ = r₂
              · subst hr12; simp
              · have hne : blockEquiv K M (c, r₁) ≠ blockEquiv K M (c, r₂) :=
                  fun h => hr12 (congrArg Prod.snd ((blockEquiv K M).injective h))
                rw [if_pos hne, if_pos hr12]
                unfold g_edge k_lift liftedBlockK x_lift
                rw [dif_pos hne]
                dsimp only
                have hsame : blockOf hM ((completeGraph (K * M)).src
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair (blockEquiv K M (c, r₁))
                      (blockEquiv K M (c, r₂)) hne))) =
                    blockOf hM ((completeGraph (K * M)).dst
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair (blockEquiv K M (c, r₁))
                      (blockEquiv K M (c, r₂)) hne))) := by
                  unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]
                  split_ifs <;> simp [blockOf_blockEquiv]
                rw [dif_pos hsame, blockOf_blockEquiv, blockOf_blockEquiv]
                have hu1 : dotProduct (u c) (u c) = 1 := hu c
                rw [hu1, mul_one]
            simp_rw [hterm]
            have hsum_r : ∀ r₁ : Fin M, (∑ r₂ : Fin M, if r₁ ≠ r₂ then (1 : ℝ) else 0) = (M : ℝ) - 1 := by
              intro r₁
              have h1 : (∑ r₂ : Fin M, if r₁ ≠ r₂ then (1 : ℝ) else 0) + 1 = (M : ℝ) := by
                have hite : ∀ r₂ : Fin M, (1 : ℝ) = (if r₁ ≠ r₂ then 1 else 0) + (if r₁ = r₂ then 1 else 0) :=
                  fun r₂ => by by_cases h : r₁ = r₂ <;> simp [h]
                have hs := Finset.sum_congr rfl fun r₂ (_ : r₂ ∈ Finset.univ) => hite r₂
                rw [Finset.sum_add_distrib] at hs
                simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
                  mul_one, Finset.sum_ite_eq] at hs
                simp only [Finset.mem_univ, ↓reduceIte] at hs; linarith
              linarith
            have hpull : (∑ r₁ : Fin M, ∑ r₂ : Fin M,
                if r₁ ≠ r₂ then k_intra - profileCost0 r0Profile r k_intra else 0) =
                (∑ r₁ : Fin M, ∑ r₂ : Fin M, if r₁ ≠ r₂ then (1 : ℝ) else 0) *
                  (k_intra - profileCost0 r0Profile r k_intra) := by
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun r₁ _ => ?_
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun r₂ _ => by split_ifs <;> ring
            rw [hpull]
            simp_rw [hsum_r, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
          · rw [if_pos hcc]
            have hterm : ∀ r₁ r₂ : Fin M,
                (if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
                  g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0) = g_mac c c' := by
              intro r₁ r₂
              have hne : blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) :=
                fun h => hcc (congrArg Prod.fst ((blockEquiv K M).injective h))
              rw [if_pos hne]
              unfold g_edge g_mac k_lift liftedBlockK x_lift
              rw [dif_pos hne, dif_pos hcc, blockOf_blockEquiv, blockOf_blockEquiv]
              dsimp only
              have hdiff : blockOf hM ((completeGraph (K * M)).src
                  ((strictPairsEquiv (K * M)).symm (mkStrictPair (blockEquiv K M (c, r₁))
                    (blockEquiv K M (c', r₂)) hne))) ≠
                  blockOf hM ((completeGraph (K * M)).dst
                  ((strictPairsEquiv (K * M)).symm (mkStrictPair (blockEquiv K M (c, r₁))
                    (blockEquiv K M (c', r₂)) hne))) := by
                unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]
                split_ifs <;> simp [blockOf_blockEquiv, hcc, Ne.symm hcc]
              rw [dif_neg hdiff]
              have he_eq : mkStrictPair
                  (blockOf hM ((completeGraph (K * M)).src
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair (blockEquiv K M (c, r₁))
                      (blockEquiv K M (c', r₂)) hne))))
                  (blockOf hM ((completeGraph (K * M)).dst
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair (blockEquiv K M (c, r₁))
                      (blockEquiv K M (c', r₂)) hne)))) hdiff =
                  mkStrictPair c c' hcc := by
                by_cases hlt : blockEquiv K M (c, r₁) < blockEquiv K M (c', r₂)
                · have h1 : blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) hne))) = c := by
                    unfold completeGraph mkStrictPair; simp [hlt, blockOf_blockEquiv]
                  have h2 : blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) hne))) = c' := by
                    unfold completeGraph mkStrictPair; simp [hlt, blockOf_blockEquiv]
                  simp only [h1, h2]
                · have h1 : blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) hne))) = c' := by
                    unfold completeGraph mkStrictPair; simp [hlt, blockOf_blockEquiv]
                  have h2 : blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) hne))) = c := by
                    unfold completeGraph mkStrictPair; simp [hlt, blockOf_blockEquiv]
                  simp only [h1, h2]; exact mkStrictPair_comm c' c (Ne.symm hcc)
              rw [he_eq]
            simp_rw [hterm, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
            ring
        have hswap : ∀ c : Fin K,
            (∑ r₁ : Fin M, ∑ c' : Fin K, ∑ r₂ : Fin M,
              if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
                g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0) =
            ∑ c' : Fin K, ∑ r₁ : Fin M, ∑ r₂ : Fin M,
              if blockEquiv K M (c, r₁) ≠ blockEquiv K M (c', r₂) then
                g_edge (blockEquiv K M (c, r₁)) (blockEquiv K M (c', r₂)) else 0 :=
          fun _ => Finset.sum_comm
        simp_rw [hswap, hblock_pair]
        have hsplit : ∀ c c' : Fin K,
            (if c ≠ c' then (M : ℝ) ^ 2 * g_mac c c'
              else (M : ℝ) * ((M : ℝ) - 1) * (k_intra - profileCost0 r0Profile r k_intra)) =
            (M : ℝ) ^ 2 * (if c ≠ c' then g_mac c c' else 0) +
            (if c = c' then (M : ℝ) * ((M : ℝ) - 1) * (k_intra - profileCost0 r0Profile r k_intra) else 0) := by
          intro c c'; by_cases hcc : c = c' <;> simp [hcc]
        simp_rw [hsplit, Finset.sum_add_distrib, ← Finset.mul_sum]
        simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte, Finset.sum_const,
          Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        ring
      have hM_even : ((M * (M - 1) / 2 : ℕ) : ℝ) * 2 = (M : ℝ) * ((M : ℝ) - 1) := by
        have h2d : 2 ∣ M * (M - 1) := by
          rcases Nat.even_or_odd M with ⟨t, rfl⟩ | ⟨t, rfl⟩
          · exact ⟨t * (t + t - 1), by ring⟩
          · exact ⟨(2 * t + 1) * t, by rw [Nat.add_sub_cancel]; ring⟩
        have hnat : (M * (M - 1) / 2) * 2 = M * (M - 1) := Nat.div_mul_cancel h2d
        have hcast : ((M * (M - 1) : ℕ) : ℝ) = (M : ℝ) * ((M : ℝ) - 1) := by
          rw [Nat.cast_mul, Nat.cast_sub (by omega : 1 ≤ M), Nat.cast_one]
        calc ((M * (M - 1) / 2 : ℕ) : ℝ) * 2
            = (((M * (M - 1) / 2) * 2 : ℕ) : ℝ) := by push_cast; ring
          _ = ((M * (M - 1) : ℕ) : ℝ) := by rw [hnat]
          _ = (M : ℝ) * ((M : ℝ) - 1) := hcast
      have hnet_eq : (∑ e : Fin (strictPairs (K * M)).card,
          k_lift e * dotProduct (x_lift ((completeGraph (K * M)).src e))
            (x_lift ((completeGraph (K * M)).dst e))) -
          (∑ e : Fin (strictPairs (K * M)).card, profileCost0 r0Profile r (k_lift e)) =
          (∑ e : Fin (strictPairs K).card,
            ((M : ℝ) ^ 2) * (k_macro e * dotProduct (u ((completeGraph K).src e)) (u ((completeGraph K).dst e)) -
              profileCost0 r0Profile r (k_macro e))) +
          ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra) := by
        rw [← Finset.sum_sub_distrib, hsum_net, ← Finset.mul_sum]
        have h1 : 2 * (∑ e : Fin (strictPairs (K * M)).card,
            g_edge ((completeGraph (K * M)).src e) ((completeGraph (K * M)).dst e)) =
            2 * ((M : ℝ) ^ 2 * (∑ e : Fin (strictPairs K).card,
              (k_macro e * dotProduct (u ((completeGraph K).src e)) (u ((completeGraph K).dst e)) -
                profileCost0 r0Profile r (k_macro e))) +
              ((K * (M * (M - 1) / 2) : ℕ) : ℝ) * (k_intra - profileCost0 r0Profile r k_intra)) := by
          rw [h2net, hrhs_eval, ← h2mac]
          push_cast; linear_combination -(K : ℝ) * (k_intra - profileCost0 r0Profile r k_intra) * hM_even
        linarith
      linarith [hfield, hnet_eq]
    -- Exact 1/M macro spin mobility scaling!
    have hfield_scale : ∀ i : Fin (K * M),
        tangentProjVec (x_lift i) (specFreeField (completeGraph (K * M)) T_spec h_lift x_lift k_lift i) =
          (1 / (M : ℝ)) • tangentProjVec (u (blockOf hM i))
            (macroMetaGradF M T_spec h u k_macro (blockOf hM i)) := by
      intro i
      set ci := blockOf hM i
      have hspec_s : spectralRepulsionField T_spec x_lift i =
          (1 / (M : ℝ)) • spectralRepulsionField T_spec u ci := by
        unfold spectralRepulsionField
        rw [hgram.2.1, hgram.2.2.2, smul_smul]
        change _ • (nematicCov u *ᵥ u ci) = _ • (nematicCov u *ᵥ u ci)
        congr 1; push_cast; field_simp [hKne, hMne]
      have hbond_s : siteField (completeGraph (K * M)) k_lift x_lift i =
          (((M : ℝ) - 1) * k_intra) • u ci +
            (1 / (M : ℝ)) • siteField (completeGraph K) (fun e => ((M : ℝ) ^ 2) * k_macro e) u ci := by
        rw [siteField_completeGraph, siteField_completeGraph]
        ext a
        simp only [Finset.sum_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
        rw [sum_fin_KM_eq_blocks, Finset.mul_sum]
        have hblock : ∀ c : Fin K,
            (∑ r₁ : Fin M,
              if hne : i ≠ blockEquiv K M (c, r₁) then
                k_lift ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne)) *
                  x_lift (blockEquiv K M (c, r₁)) a
              else 0) =
            if hci : ci ≠ c then
              (1 / (M : ℝ)) * (((M : ℝ) ^ 2 * k_macro ((strictPairsEquiv K).symm (mkStrictPair ci c hci))) * u c a)
            else ((M : ℝ) - 1) * k_intra * u ci a := by
          intro c
          by_cases hci : ci = c
          · subst hci
            rw [dif_neg (not_not.mpr rfl)]
            have hterm : ∀ r₁ : Fin M,
                (if hne : i ≠ blockEquiv K M (ci, r₁) then
                  k_lift ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (ci, r₁)) hne)) *
                    x_lift (blockEquiv K M (ci, r₁)) a
                else 0) =
                if i ≠ blockEquiv K M (ci, r₁) then k_intra * u ci a else 0 := by
              intro r₁
              by_cases hne : i ≠ blockEquiv K M (ci, r₁)
              · rw [dif_pos hne, if_pos hne]
                unfold k_lift liftedBlockK x_lift
                have hsame : blockOf hM ((completeGraph (K * M)).src
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (ci, r₁)) hne))) =
                    blockOf hM ((completeGraph (K * M)).dst
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (ci, r₁)) hne))) := by
                  unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]
                  split_ifs <;> simp [blockOf_blockEquiv, ci]
                rw [dif_pos hsame, blockOf_blockEquiv]
              · rw [dif_neg hne, if_neg hne]
            simp_rw [hterm]
            have hri : ∃ r₀ : Fin M, blockEquiv K M (ci, r₀) = i := by
              refine ⟨((blockEquiv K M).symm i).2, ?_⟩
              have hfst : ((blockEquiv K M).symm i).1 = ci := by
                have := blockOf_blockEquiv hM ((blockEquiv K M).symm i)
                simpa [ci] using this.symm
              rw [← hfst]; exact (blockEquiv K M).apply_symm_apply i
            obtain ⟨r₀, hr₀⟩ := hri
            have h1 : (∑ r₁ : Fin M, if i ≠ blockEquiv K M (ci, r₁) then k_intra * u ci a else 0) +
                k_intra * u ci a = ∑ _ : Fin M, k_intra * u ci a := by
              have hite : ∀ r₁ : Fin M, k_intra * u ci a =
                  (if i ≠ blockEquiv K M (ci, r₁) then k_intra * u ci a else 0) +
                  (if r₁ = r₀ then k_intra * u ci a else 0) := by
                intro r₁
                by_cases hr1 : r₁ = r₀
                · subst hr1; simp [hr₀]
                · have hne : i ≠ blockEquiv K M (ci, r₁) := by
                    intro heq; rw [← hr₀] at heq
                    exact hr1 (congrArg Prod.snd ((blockEquiv K M).injective heq)).symm
                  simp [hne, hr1]
              conv_rhs => rw [Finset.sum_congr rfl fun r₁ _ => hite r₁, Finset.sum_add_distrib]
              simp [Finset.sum_ite_eq']
            simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at h1
            linarith
          · rw [dif_pos hci]
            have hterm : ∀ r₁ : Fin M,
                (if hne : i ≠ blockEquiv K M (c, r₁) then
                  k_lift ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne)) *
                    x_lift (blockEquiv K M (c, r₁)) a
                else 0) =
                k_macro ((strictPairsEquiv K).symm (mkStrictPair ci c hci)) * u c a := by
              intro r₁
              have hne : i ≠ blockEquiv K M (c, r₁) := fun heq =>
                hci (by have := congrArg (blockOf hM) heq; rwa [blockOf_blockEquiv] at this)
              rw [dif_pos hne]
              unfold k_lift liftedBlockK x_lift
              rw [blockOf_blockEquiv]
              have hdiff : blockOf hM ((completeGraph (K * M)).src
                  ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne))) ≠
                  blockOf hM ((completeGraph (K * M)).dst
                  ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne))) := by
                unfold completeGraph mkStrictPair; simp only [Equiv.apply_symm_apply]
                split_ifs <;> simp [blockOf_blockEquiv, ci, hci, Ne.symm hci]
              rw [dif_neg hdiff]
              have he_eq : mkStrictPair
                  (blockOf hM ((completeGraph (K * M)).src
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne))))
                  (blockOf hM ((completeGraph (K * M)).dst
                    ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne)))) hdiff =
                  mkStrictPair ci c hci := by
                by_cases hlt : i < blockEquiv K M (c, r₁)
                · have h1 : blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair i (blockEquiv K M (c, r₁)) hne))) = ci := by
                    unfold completeGraph mkStrictPair; simp [hlt, ci]
                  have h2 : blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair i (blockEquiv K M (c, r₁)) hne))) = c := by
                    unfold completeGraph mkStrictPair; simp [hlt, blockOf_blockEquiv]
                  simp only [h1, h2]
                · have h1 : blockOf hM ((completeGraph (K * M)).src ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair i (blockEquiv K M (c, r₁)) hne))) = c := by
                    unfold completeGraph mkStrictPair; simp [hlt, blockOf_blockEquiv]
                  have h2 : blockOf hM ((completeGraph (K * M)).dst ((strictPairsEquiv (K * M)).symm
                      (mkStrictPair i (blockEquiv K M (c, r₁)) hne))) = ci := by
                    unfold completeGraph mkStrictPair; simp [hlt, ci]
                  simp only [h1, h2]; exact mkStrictPair_comm c ci (Ne.symm hci)
              rw [he_eq]
            simp_rw [hterm, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
            field_simp [hMne]
        have hpush : ∀ c : Fin K,
            (∑ r₁ : Fin M, (if hne : i ≠ blockEquiv K M (c, r₁) then
              k_lift ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne)) •
                x_lift (blockEquiv K M (c, r₁)) else 0) a) =
            ∑ r₁ : Fin M, if hne : i ≠ blockEquiv K M (c, r₁) then
              k_lift ((strictPairsEquiv (K * M)).symm (mkStrictPair i (blockEquiv K M (c, r₁)) hne)) *
                x_lift (blockEquiv K M (c, r₁)) a else 0 :=
          fun c => Finset.sum_congr rfl fun r₁ _ => by split_ifs <;> simp
        simp_rw [hpush, hblock]
        have hsplit : ∀ c : Fin K,
            (if hci : ci ≠ c then
              (1 / (M : ℝ)) * (((M : ℝ) ^ 2 * k_macro ((strictPairsEquiv K).symm (mkStrictPair ci c hci))) * u c a)
            else ((M : ℝ) - 1) * k_intra * u ci a) =
            (if c = ci then ((M : ℝ) - 1) * k_intra * u ci a else 0) +
            (1 / (M : ℝ)) * (if hci : ci ≠ c then
              ((M : ℝ) ^ 2 * k_macro ((strictPairsEquiv K).symm (mkStrictPair ci c hci))) * u c a else 0) := by
          intro c; by_cases hci : ci = c
          · subst hci; simp
          · simp [hci, Ne.symm hci]
        simp_rw [hsplit, Finset.sum_add_distrib, Finset.sum_ite_eq']
        simp only [Finset.mem_univ, ↓reduceIte]
        congr 1
        refine Finset.sum_congr rfl fun c _ => ?_
        by_cases hci : ci ≠ c <;> simp [hci]
      have hH : specFreeField (completeGraph (K * M)) T_spec h_lift x_lift k_lift i =
          (((M : ℝ) - 1) * k_intra) • u ci +
            (1 / (M : ℝ)) • macroMetaGradF M T_spec h u k_macro ci := by
        unfold specFreeField effField macroMetaGradF
        rw [hbond_s, hspec_s]
        ext a; simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul, h_lift, ci]
        field_simp [hMne]; ring
      rw [hH]
      change tangentProjVec (u ci) _ = _
      unfold tangentProjVec
      rw [dotProduct_add, dotProduct_smul, dotProduct_smul, smul_eq_mul, smul_eq_mul]
      have hu1 : dotProduct (u ci) (u ci) = 1 := hu ci
      rw [hu1, mul_one]
      ext a; simp; ring
    have hinter_clr : ∀ e : Fin (strictPairs (K * M)).card,
        ∀ hne : blockOf hM ((completeGraph (K * M)).src e) ≠ blockOf hM ((completeGraph (K * M)).dst e),
          let c₁ := blockOf hM ((completeGraph (K * M)).src e)
          let c₂ := blockOf hM ((completeGraph (K * M)).dst e)
          let eM := (strictPairsEquiv K).symm (mkStrictPair c₁ c₂ hne)
          vecProfileClr r0Profile η r (x_lift ((completeGraph (K * M)).src e))
            (x_lift ((completeGraph (K * M)).dst e)) (k_lift e) =
            Spine.clr η r⁻¹ (vecBondAngle (u c₁) (u c₂)) (k_macro eM) := by
      intro e hne c₁ c₂ eM
      unfold k_lift liftedBlockK vecProfileClr profileClr r0Profile Spine.clr x_lift
      rw [dif_neg hne]
    have hmacro_cool : ∀ k₀ t : ℝ,
        HasDerivAt (fun s => ((M : ℝ) ^ 2) * (k₀ * Real.exp (-(2 * η * s / r))))
          (((M : ℝ) ^ 2) * Spine.clr η r⁻¹ (Real.pi / 2)
            ((((M : ℝ) ^ 2) * (k₀ * Real.exp (-(2 * η * t / r)))) / ((M : ℝ) ^ 2))) t := by
      intro k₀ t
      have h1 := ((((hasDerivAt_id t).const_mul (2 * η)).div_const r).fun_neg.exp.const_mul k₀).const_mul ((M : ℝ) ^ 2)
      refine h1.congr_deriv ?_
      have hM2 : (M : ℝ) ^ 2 ≠ 0 := pow_ne_zero 2 hMne
      rw [mul_div_cancel_left₀ _ hM2]
      unfold Spine.clr; rw [Real.cos_pi_div_two]
      simp only [mul_zero, zero_sub, id_eq]; ring
    exact ⟨hgram.1, hgram.2.1, hgram.2.2.1, hcap_eq, hfield_scale, hinter_clr, hmacro_cool⟩
  · -- Part 2: Emergent 4-tier timescale separation via Rung-0 Bessel strict concavity
    intro K M hK hM r T_spec α η k_star hr4 hα hη hkpos hk_eq R0' lam_bond lam_wall lam_angle
      lam_intra_unused lam_intra_sat
    have hr : 0 < r := by linarith
    have hR0_d : HasDerivAt R0 R0' k_star := by
      have := Bessel.hasDerivAt_R0 k_star hkpos.ne'
      exact this.congr_deriv (by unfold R0'; ring)
    have hclr_d : HasDerivAt (fun k => Spine.clr η r⁻¹ 0 k) (-lam_bond) k_star := by
      unfold Spine.clr
      simp_rw [Real.cos_zero, mul_one]
      have h1 := (hR0_d.fun_sub ((hasDerivAt_id k_star).const_mul (2 * r⁻¹))).const_mul η
      refine h1.congr_deriv ?_
      dsimp only [lam_bond]; rw [div_eq_mul_inv]; ring
    have hR0'_pos : 0 < R0' := Bessel.R0_deriv_pos k_star hkpos
    have hR0_eq : R0 k_star = 2 * k_star / r := by
      unfold Spine.clr at hk_eq; rw [Real.cos_zero, mul_one] at hk_eq
      have hbal : R0 k_star - 2 * r⁻¹ * k_star = 0 := by simpa using hk_eq
      rw [div_eq_mul_inv]; linarith [hbal]
    have hR0'_lt : R0' < 2 / r := by
      have hs := Foundation.Bessel.scha_sharp k_star hkpos
      have hdiv : 1 - R0 k_star ^ 2 < 2 * (R0 k_star / k_star) := by
        rw [← mul_div_assoc, lt_div_iff₀ hkpos]; linarith
      have hrat : R0 k_star / k_star = 2 / r := by
        rw [hR0_eq]; field_simp [hr.ne', hkpos.ne']
      unfold R0'
      linarith [hdiv, hrat]
    have hbond_pos : 0 < lam_bond := mul_pos hη (by linarith)
    have hbond_lt_wall : lam_bond < lam_wall := by
      dsimp only [lam_bond, lam_wall]
      have hmul : η * (2 / r - R0') = 2 * η / r - η * R0' := by ring
      rw [hmul]; nlinarith
    refine ⟨hclr_d, hbond_pos, hbond_lt_wall, fun hT h12 hwall_lt => ?_⟩
    have hang_lt_unused : lam_angle < lam_intra_unused := by
      dsimp only [lam_angle, lam_intra_unused]
      have hadd : 8 * T_spec / ((K * M : ℕ) : ℝ) + 4 * T_spec / ((K * M : ℕ) : ℝ) =
          12 * T_spec / ((K * M : ℕ) : ℝ) := by ring
      have hmul : 8 * α * T_spec / ((K * M : ℕ) : ℝ) = α * (8 * T_spec / ((K * M : ℕ) : ℝ)) := by ring
      rw [hmul]
      have hlt : 8 * T_spec / ((K * M : ℕ) : ℝ) < (M : ℝ) * k_star - 4 * T_spec / ((K * M : ℕ) : ℝ) := by
        linarith [hadd, h12]
      nlinarith [hlt, hα]
    have hunused_lt_sat : lam_intra_unused < lam_intra_sat := by
      dsimp only [lam_intra_unused, lam_intra_sat]
      have : (0 : ℝ) < ((K * M : ℕ) : ℝ) := Nat.cast_pos.mpr (Nat.mul_pos hK (by omega))
      have hpos : 0 < 4 * T_spec / ((K * M : ℕ) : ℝ) := by positivity
      nlinarith [hpos, hα]
    exact ⟨hbond_pos, hbond_lt_wall, hwall_lt, hang_lt_unused, hunused_lt_sat⟩

end Node4CoarseGrainingAndTimescales

/-! ## Section 5 — Node 5: Concrete `r = 8, K_6` Core-Engineer Witness & Boundary Preservation (`Nodes 12–13`; `Nodes 7 & 9` in Nodes 2–3) -/

section Node5ConcreteWitnessAndBoundaries

/-- **Node 5 (`organogenesis_boundary_preservation_and_concrete_witness_math`, `.mathematics`):**
Certifies the universal supercritical `k_*` analytic bracket, the concrete `r = 8, K_6 (D = 3)` &
`K = 2, M = 3` numerical/analytic witnesses for core engineers (including `[Hypatia]`'s exact
`12 T_spec / N < M k_*` timescale sharpness contrast), and explicit preservation of Maxwell
`Nodes 12 & 13` epistemic/provenance/reafferent boundaries (while `Node 7` Stationary Ignorance is
invoked in Node 2 and `Node 9` cap disjointness is bridged in Node 3):
1. **Universal Supercritical Analytic Bracket (`r > 4`):**
   `Spine.clr 1 r⁻¹ 0 k_* = 0` (`k_* > 0`) implies `(r / 2) * √(1 - 4 / r) < k_* < r / 2`.
2. **Concrete `r = 8` Core-Engineer Witness (`K_6, D = 3` & `K = 2, M = 3`):**
   - `14 / 5 < k_* < 4` (`2.8 < k_* < 4`);
   - `126 / 5 < T_crit(6, k_*) = 9 k_* < 36` (`25.2 < T_crit < 36`);
   - `T_spec = 25` is strictly subcritical (`4 * 25 / 6 - 6 * k_* < 0`);
   - `T_spec = 37` is strictly supercritical (`0 < 4 * 37 / 6 - 6 * k_*`);
   - At `K = 2, M = 3, N = 6`:
     (a) `T_spec = k_*` satisfies the exact 4-tier premise `12 * k_* / 6 < 3 * k_*` (`λ_angle < λ_intra_unused < λ_intra_sat`);
     (b) `T_spec = 2 * k_*` remains Regime II persistent (`4 * (2 k_*) / 6 < 3 * k_*`) YET reverses
         `λ_angle = (8/3) k_* > (5/3) k_* = λ_intra_unused` (confirming exact sharpness of `12 T_spec / N < M k_*`!);
   - Concrete `180°` shock jump lower bound on `K_6` (`M = 2`): frozen tangent jump `2 * 2 * k_* > 56 / 5 = 11.2`.
3. **Explicit Preservation of Maxwell `Nodes 12 & 13` Readout/Provenance Boundaries:**
   - Inside any carved supercritical neighborhood (`r > 4, 0 < η ≤ r/2`), unguarded self-replay at `c = 1`
     still drives EVERY positive intra-organ seed `K₀ > 0` to `k_*` (erasing provenance), whereas
     `ReafferentCut` (`η_self = 0`) preserves `K₀` identically;
   - Between decoupled block-diagonal neighborhoods (`H_XY = 0`), zero cross-sensitivity holds in BOTH
     directions (`∂_Y v_X = 0` and `∂_X v_Y = 0`), confirming external readout/provenance remains outside `(H, F_SF)`. -/
theorem organogenesis_boundary_preservation_and_concrete_witness_math :
    (∀ (r k_star : ℝ), 4 < r → 0 < k_star → Spine.clr 1 r⁻¹ 0 k_star = 0 →
      (r / 2) * Real.sqrt (1 - 4 / r) < k_star ∧ k_star < r / 2) ∧
    (∀ (k_star : ℝ), 0 < k_star → Spine.clr 1 (8 : ℝ)⁻¹ 0 k_star = 0 →
      (14 / 5 : ℝ) < k_star ∧ k_star < 4 ∧
      (126 / 5 : ℝ) < (6 : ℝ) ^ 2 * k_star / 4 ∧ (6 : ℝ) ^ 2 * k_star / 4 < 36 ∧
      4 * (25 : ℝ) / 6 - 6 * k_star < 0 ∧
      0 < 4 * (37 : ℝ) / 6 - 6 * k_star ∧
      (12 * k_star / 6 < 3 * k_star ∧
       8 * k_star / 6 < 3 * k_star - 4 * k_star / 6 ∧
       3 * k_star - 4 * k_star / 6 < 3 * k_star) ∧
      (4 * (2 * k_star) / 6 < 3 * k_star ∧
       3 * k_star - 4 * (2 * k_star) / 6 < 8 * (2 * k_star) / 6) ∧
      (56 / 5 : ℝ) < 2 * 2 * k_star) ∧
    ((∀ (η r : ℝ), 0 < η → 4 < r → η ≤ r / 2 →
        (∃! Kstar : ℝ, 0 < Kstar ∧ Spine.clr η (1 / r) 0 Kstar = 0 ∧
          ∀ K₀ : ℝ, 0 < K₀ → Tendsto (fun T : ℕ => spineSelfEchoTraj η r T K₀) atTop (nhds Kstar)) ∧
        (∀ K₀ : ℝ, ∀ T : ℕ, spineSelfEchoTraj 0 r T K₀ = K₀)) ∧
     (∀ {n m : ℕ}
        (F : (Fin n → ℝ) × (Fin m → ℝ) → ℝ)
        (F' : (Fin n → ℝ) × (Fin m → ℝ) → ((Fin n → ℝ) × (Fin m → ℝ) →L[ℝ] ℝ))
        (F2 : ((Fin n → ℝ) × (Fin m → ℝ)) →L[ℝ] (((Fin n → ℝ) × (Fin m → ℝ)) →L[ℝ] ℝ))
        (X : Fin n → ℝ) (Y : Fin m → ℝ)
        (MX : (Fin n → ℝ) → Matrix (Fin n) (Fin n) ℝ)
        (MY : (Fin m → ℝ) → Matrix (Fin m) (Fin m) ℝ),
        (∀ w, HasFDerivAt F (F' w) w) →
        HasFDerivAt F' F2 (X, Y) →
        (∀ v : Fin n → ℝ, v ≠ 0 → 0 < dotProduct v (MX X *ᵥ v)) →
        let gradX : (Fin n → ℝ) × (Fin m → ℝ) → Fin n → ℝ := fun w i => F' w (Pi.single i 1, 0)
        let gradY : (Fin n → ℝ) × (Fin m → ℝ) → Fin m → ℝ := fun w j => F' w (0, Pi.single j 1)
        let vX : (Fin n → ℝ) × (Fin m → ℝ) → Fin n → ℝ := fun w => MX w.1 *ᵥ gradX w
        let vY : (Fin n → ℝ) × (Fin m → ℝ) → Fin m → ℝ := fun w => MY w.2 *ᵥ gradY w
        (∀ i j, deriv (fun s : ℝ => vX (X, Y + s • Pi.single j 1) i) 0 = 0) →
        ∀ i j, deriv (fun s : ℝ => vY (X + s • Pi.single i 1, Y) j) 0 = 0)) := by
  have hbr : ∀ (r k_star : ℝ), 4 < r → 0 < k_star → Spine.clr 1 r⁻¹ 0 k_star = 0 →
      (r / 2) * Real.sqrt (1 - 4 / r) < k_star ∧ k_star < r / 2 := by
    intro r k_star hr4 hkpos hk_eq
    have hr : 0 < r := by linarith
    have hR_eq : R0 k_star = 2 * k_star / r := by
      unfold Spine.clr at hk_eq; rw [Real.cos_zero, mul_one] at hk_eq
      have : R0 k_star - 2 * r⁻¹ * k_star = 0 := by simpa using hk_eq
      rw [div_eq_mul_inv]; linarith
    have hlt_hi : k_star < r / 2 := by
      have h1 : R0 k_star < 1 := R0_lt_one k_star
      rw [hR_eq, div_lt_one hr] at h1; linarith
    have hgt_lo : (r / 2) * Real.sqrt (1 - 4 / r) < k_star := by
      have hs := Foundation.Bessel.scha_sharp k_star hkpos
      -- k_star * (1 - (2 k_star / r)^2) < 4 k_star / r => 1 - 4 k_star^2 / r^2 < 4 / r
      rw [hR_eq] at hs
      have h1 : 1 - (2 * k_star / r) ^ 2 < 4 / r := by
        have hmul : k_star * (1 - (2 * k_star / r) ^ 2) < k_star * (4 / r) := by
          have : 2 * (2 * k_star / r) = k_star * (4 / r) := by ring
          linarith
        exact lt_of_mul_lt_mul_left hmul hkpos.le
      have h2 : (r / 2) ^ 2 * (1 - 4 / r) < k_star ^ 2 := by
        have hsq : (2 * k_star / r) ^ 2 = k_star ^ 2 / (r / 2) ^ 2 := by field_simp [hr.ne']
        rw [hsq] at h1
        have hpos : 0 < (r / 2) ^ 2 := by positivity
        have h3 : 1 - 4 / r < k_star ^ 2 / (r / 2) ^ 2 := by linarith
        rwa [lt_div_iff₀ hpos, mul_comm] at h3
      have h1m4 : 0 ≤ 1 - 4 / r := by
        have : 4 / r < 1 := by rw [div_lt_one hr]; linarith
        linarith
      have hsq_lhs : ((r / 2) * Real.sqrt (1 - 4 / r)) ^ 2 = (r / 2) ^ 2 * (1 - 4 / r) := by
        rw [mul_pow, Real.sq_sqrt h1m4]
      nlinarith [h2, hsq_lhs, mul_nonneg (by linarith : (0 : ℝ) ≤ r / 2) (Real.sqrt_nonneg (1 - 4 / r))]
    exact ⟨hgt_lo, hlt_hi⟩
  refine ⟨hbr, ?_, ⟨?_, ?_⟩⟩
  · intro k_star hkpos hk_eq
    have ⟨hlo, hhi⟩ := hbr 8 k_star (by norm_num) hkpos hk_eq
    have h14_5 : (14 / 5 : ℝ) < k_star := by
      have hsq : (14 / 5 : ℝ) ^ 2 < (4 * Real.sqrt (1 - 4 / 8 : ℝ)) ^ 2 := by
        rw [mul_pow, Real.sq_sqrt (by norm_num)]; norm_num
      have hlt : (14 / 5 : ℝ) < 4 * Real.sqrt (1 - 4 / 8 : ℝ) := by
        nlinarith [Real.sqrt_nonneg (1 - 4 / 8 : ℝ)]
      have hlo' : 4 * Real.sqrt (1 - 4 / 8 : ℝ) < k_star := by norm_num at hlo ⊢; exact hlo
      linarith [hlt, hlo']
    have hhi' : k_star < 4 := by linarith
    refine ⟨h14_5, hhi', by linarith, by linarith, by linarith, by linarith,
      ⟨by linarith, by linarith, by linarith⟩, ⟨by linarith, by linarith⟩, by linarith⟩
  · intro η r hη hr4 hstep
    have h13 := spine_clr_self_echo_latching_and_reafferent_cut_invariance
    obtain ⟨Kstar, ⟨hKp, hKclr, _, hKconv⟩, _⟩ := h13.1 η r hη hr4 hstep
    refine ⟨⟨Kstar, ⟨hKp, hKclr, fun K₀ hK₀ => (hKconv K₀ hK₀).2.2.2⟩,
      fun K' ⟨_, _, hK'conv⟩ => tendsto_nhds_unique (hK'conv 1 one_pos) (hKconv 1 one_pos).2.2.2⟩,
      fun K₀ T => (h13.2.2 r 0 K₀ T).2⟩
  · intro n m F F' F2 X Y MX MY hF hF2 hpd gradX gradY vX _vY hzero
    exact ((epistemic_factorization_double_counting_and_no_free_sensor_math.{0, 0, 0}.2.2.2.1
      F F' F2 X Y MX MY hF hF2 hpd).2.2 hzero).2

end Node5ConcreteWitnessAndBoundaries

/-! ## Section 6 — Registered Rung-0 `NodeMeta` Entries (Phase 4: 5 Nodes) -/

def node_undifferentiated_sheet_symmetry_invariance_and_bifurcation_threshold : NodeMeta :=
  { decl := ``undifferentiated_sheet_symmetry_invariance_and_bifurcation_threshold,
    rung := 0, kind := .proven, root := .rooted,
    title := "UNDIFFERENTIATED LIVING-SHEET SYMMETRY NO-GO, PLANAR ZERO-NORMAL-VELOCITY TRAPPING & EXACT K_N BIFURCATION THRESHOLD: proves exact S_N equivariance of specFreeField/llgRHS/s2SpectralFreeCap on completeGraph N (equal α,γ), h = 0 uniform diagonal velocity collapse (PR = 1, S₂ = 0), D = 3 γ = 0 planar zero-normal-velocity trapping (x_i 2 = h_i 2 = 0), exact F''(0) = (4 T_spec/N - N k_*) ∑‖v_i‖² and full-γ linearized llgRHS derivative at uniform supercritical Spine.clr equilibrium, and sharp bifurcation sign dichotomy at T_crit = N² k_*/4",
    paper := "docs/MAXWELL_PHASE4_ORGANOGENESIS.md (§2.1–2.2); SpectralFreeCoherenceCapital.lean; MaxwellMetriplecticCore.lean" }

def node_living_sheet_carved_neighborhoods_shock_quarantine_and_revisability : NodeMeta :=
  { decl := ``living_sheet_carved_neighborhoods_shock_quarantine_and_revisability,
    rung := 0, kind := .proven, root := .rooted,
    title := "LIVING CARVED NEIGHBORHOODS, DIRECTIONAL STABILITY, SHOCK QUARANTINE, SWAP-EXPRESSION SEPARATION & FIXED-ALIGNMENT REVISABILITY: separates ideal living carved neighborhoods (k_intra = k_*, k_inter = 0; exact equilibrium for all T_spec ≥ 0, β ≥ 0 including neutral T_spec = 0 and forced β > 0; continuous fixed-c=0 cooling k₀ e^{-2ηt/r}) from frozen-K controls (non-equilibrium tangent pull (K-1) M² k_*² > 0 and wasted maintenance); proves exact second-derivative and velocity directional stability on tested angle-squeezing and within-block split modes (K ∈ {2,3}, D = 3, fixed k, h = 0); proves conditional ideal-wall (h = 0) s2SpectralFreeCap invariance and uniform finite-time 4 M² k_wall² jump under 180° Organ-0 flip vs frozen 4 M² k_*²; proves member-swap expression separation (persistent wiring pulls displaced member back by ((M-1)k_*)e₀ with strict s2SpectralFreeCap drop vs memoryless k_* max(c,0) exact stationary fixed point); and proves absorbing k = 0 vs positive drift and fixed-alignment discrete ℕ-iteration spineAlignedTraj convergence on 4/r < c ≤ 1, 0 < η ≤ r/2, 0 < k_seed < k_br",
    paper := "docs/MAXWELL_PHASE4_ORGANOGENESIS.md (§2.3–2.4); SpectralFreeCoherenceCapital.lean; MaxwellMetriplecticDissipation.lean" }

def node_operator_commutant_affinity_and_multi_sense_subspace_quarantine_math : NodeMeta :=
  { decl := ``operator_commutant_affinity_and_multi_sense_subspace_quarantine_math,
    rung := 0, kind := .proven, root := .mathematics,
    title := "O(D)-INVARIANT OPERATOR-COMMUTANT AFFINITY & ARBITRARY-D MULTI-SENSE SUBSPACE SHOCK QUARANTINE: proves EXP-NEXT-19/20 affinity ‖[R₁,R₂]‖_F² + ‖(R₁-I)(R₂-I)‖_F² is nonnegative, O(D)-invariant (with det = -1 witness), symmetric on O(D), and vanishes across orthogonal subspaces P₁P₂ = 0 even under isotropic covariance (zero PCA spread); proves activityOp PSD/covariance/kernel; proves arbitrary-D O(V₀) shock quarantine (exact zero leakage at ideal k_inter = 0, exact uniform k_wall linear change, frozen contagion); and bridges orthogonal anchors to Maxwell Node 9 cap disjointness",
    paper := "docs/MAXWELL_PHASE4_ORGANOGENESIS.md (§2.5); EXP-NEXT-19/20; MaxwellMetriplecticDissipation.lean" }

def node_coarse_scale_meta_oscillator_reduction_and_timescale_hierarchy : NodeMeta :=
  { decl := ``coarse_scale_meta_oscillator_reduction_and_timescale_hierarchy,
    rung := 0, kind := .proven, root := .rooted,
    title := "COARSE-SCALE BLOCK-LOCKED META-OSCILLATOR REDUCTION & CONDITIONAL 4-TIER TIMESCALE ORDERING: proves equal-block N = KM → K locking preserves gramDensity purity, PR, and S₂ identically, reduces s2SpectralFreeCap to M² extensive alignment with M²-replicated intensive maintenance, M-amplified drive, tangent-projected macro field scaling 1/M (rescaled spin mobility α/M, explicit macroMetaGradF), and form-invariant intensive Spine.clr; and proves via Rung-0 Bessel concavity exact Spine.clr linearization 0 < λ_bond < λ_wall = 2η/r and the conditional 4-tier ordering 0 < λ_bond < λ_wall < λ_angle < λ_intra_unused < λ_intra_sat under T_spec > 0, 12 T_spec/(KM) < M k_*, and 2η/r < 8α T_spec/(KM)",
    paper := "docs/MAXWELL_PHASE4_ORGANOGENESIS.md (§2.5); SpectralFreeCoherenceCapital.lean; BesselTuran.lean" }

def node_organogenesis_boundary_preservation_and_concrete_witness_math : NodeMeta :=
  { decl := ``organogenesis_boundary_preservation_and_concrete_witness_math,
    rung := 0, kind := .proven, root := .mathematics,
    title := "PHASE 4 CONCRETE r = 8 WITNESS, UNIVERSAL k_* BRACKET & BOUNDARY PRESERVATION (NODES 12–13; NODES 7 & 9 IN NODES 2–3): proves universal (r/2)√(1-4/r) < k_* < r/2 for r > 4, concrete r = 8 K_6/K=2,M=3 bounds (14/5 < k_* < 4, 126/5 < T_crit < 36, sub/supercritical T_spec = 25/37, sharp 12 T_spec/N < M k_* contrast at T_spec = k_* vs 2 k_*, frozen 180° jump > 56/5), and explicit preservation of Node 13 ReafferentCut self-echo latching vs invariance and Node 12 C² block-diagonal causal isolation",
    paper := "docs/MAXWELL_PHASE4_ORGANOGENESIS.md (§3–4); MaxwellMetriplecticUnification.lean" }

end
end Foundation.Rung0.MaxwellOrganogenesisAndScaleLaws

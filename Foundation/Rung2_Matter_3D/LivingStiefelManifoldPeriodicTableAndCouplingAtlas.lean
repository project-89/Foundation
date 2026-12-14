/-
  Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean
  (Module 95 — Rung 2.4: Complex Stiefel/Grassmann Coherence Ascent, Exact Living
   Dielectric Variational Sign, Elementary Ky Fan Bosonic-vs-Stiefel Pauli Separation,
   O(3) Isotropy / O(4) Hadamard sp³ Quartet, Time-Reversal Imbalance, Module 92
   Closed-Shell vs. Open-Valence Dichotomy & Nuclear-to-Atomic Variational Transfer)

  Strictly aligned with:
    - Module 92: Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean
    - Module 93: Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean
    - Module 94: Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean
    - Planned Companion Benchmark: experiments/lattice_physics/exp_lp095_periodic_table_stiefel_settling.py

  Five load-bearing theorem parts (0 sorry, strictly [propext, Classical.choice, Quot.sound],
  0 native_decide, 0 set_option, 0 custom axioms, 0 warnings):
    Part 1 (`.mathematics`): Complex Stiefel/Grassmann Horizontal Coherence Ascent & Coupled
            Living Dielectric Variational Lyapunov Law.
    Part 2 (`.mathematics`): Elementary Ky Fan Bosonic-Collapse vs. Stiefel Pauli Separation
            & Exact `SO(4)` vs. Madelung Shell-Capacity Arithmetic.
    Part 3 (`.mathematics`): Complete `p`-Multiplet `O(3)` Isotropy, `O(4)` Hadamard Tetrahedral
            `sp³` Quartet, Time-Reversal Spin-Imbalance `c_Θ(P)`, and Exact Module 92 Interval
            Closed-Shell vs. Open-Valence Living `CliffordCLR` Dichotomy.
    Part 4 (`.mathematics`): Exact Variational Nuclear-to-Atomic Error Propagation
            (`|δE_N| ≤ N δ`, `|δIE₁| ≤ (2N - 1) δ`, including separate `B = 1` Hydrogen path).
    Part 5 (`.rooted`, `eft_interface_bridged`): Strictly Irreducible `LivingAtomicStiefelPackage`
            Substrate Bridge (`5` data / `6` proof fields) with non-vacuous nonzero-error witness.
-/

import Foundation.Rung2_Matter_3D.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure

namespace Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas

open scoped BigOperators Matrix ComplexConjugate
open Real Finset Set Matrix
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_SU2 alignedCliffordCLR_U1_existsUnique_iff
   alignedCliffordCLR_SU2_existsUnique_iff)
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
  (subcriticalDecayRate closed_shell_exponential_decoupling_u1_su2)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
open Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure

noncomputable section

/-! ##########################################################################################
    PART 1 — COMPLEX STIEFEL/GRASSMANN COHERENCE ASCENT & LIVING DIELECTRIC LYAPUNOV LAW
    ########################################################################################## -/

section ComplexStiefelAndLivingDielectric

/-- Real Frobenius inner product on complex `M × N` matrices:
`⟨A, B⟩_F = Re Tr(Aᴴ B) = ∑ i, ∑ j, (star (A i j) * B i j).re`. -/
def realFrob {M N : ℕ} (A B : Matrix (Fin M) (Fin N) ℂ) : ℝ :=
  ∑ i : Fin M, ∑ j : Fin N, (star (A i j) * B i j).re

/-- Squared Frobenius norm `‖A‖_F² = ∑ i, ∑ j, normSq (A i j)`. -/
def frobNormSq {M N : ℕ} (A : Matrix (Fin M) (Fin N) ℂ) : ℝ :=
  realFrob A A

/-- Complex rank-`N` density / subspace projector `P(X) = X Xᴴ`. -/
def stiefelProj {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ) : Matrix (Fin M) (Fin M) ℂ :=
  X * Xᴴ

/-- Hermitian part of a square complex matrix `herm(A) = (1/2) (A + Aᴴ)`. -/
def hermPart {N : ℕ} (A : Matrix (Fin N) (Fin N) ℂ) : Matrix (Fin N) (Fin N) ℂ :=
  ((1 / 2 : ℝ) : ℂ) • (A + Aᴴ)

/-- Standard Euclidean Riemannian gradient on the complex Stiefel manifold `St(N, M)`:
`stiefelGrad X G = G - X herm(Xᴴ G)`. -/
def stiefelGrad {M N : ℕ} (X G : Matrix (Fin M) (Fin N) ℂ) : Matrix (Fin M) (Fin N) ℂ :=
  G - X * hermPart (Xᴴ * G)

/-- Horizontal Grassmann projection `(1 - X Xᴴ) G`. -/
def horizGrad {M N : ℕ} (X G : Matrix (Fin M) (Fin N) ℂ) : Matrix (Fin M) (Fin N) ℂ :=
  (1 - stiefelProj X) * G

/-- Horizontal kinetic-metric preconditioned direction `(1 - P) A⁻¹ (1 - P) G`. -/
def horizPrecondDir {M N : ℕ} (Ainv : Matrix (Fin M) (Fin M) ℂ)
    (X G : Matrix (Fin M) (Fin N) ℂ) : Matrix (Fin M) (Fin N) ℂ :=
  (1 - stiefelProj X) * Ainv * (1 - stiefelProj X) * G

lemma realFrob_eq_trace_re {M N : ℕ} (A B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob A B = ((Aᴴ * B).trace).re := by
  unfold realFrob
  simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Complex.re_sum]
  rw [Finset.sum_comm]

lemma realFrob_comm {M N : ℕ} (A B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob A B = realFrob B A := by
  unfold realFrob
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
  ring

lemma realFrob_add_left {M N : ℕ} (A₁ A₂ B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob (A₁ + A₂) B = realFrob A₁ B + realFrob A₂ B := by
  unfold realFrob
  simp only [Matrix.add_apply, star_add, add_mul, Complex.add_re, Finset.sum_add_distrib]

lemma realFrob_add_right {M N : ℕ} (A B₁ B₂ : Matrix (Fin M) (Fin N) ℂ) :
    realFrob A (B₁ + B₂) = realFrob A B₁ + realFrob A B₂ := by
  unfold realFrob
  simp only [Matrix.add_apply, mul_add, Complex.add_re, Finset.sum_add_distrib]

lemma realFrob_sub_left {M N : ℕ} (A₁ A₂ B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob (A₁ - A₂) B = realFrob A₁ B - realFrob A₂ B := by
  unfold realFrob
  simp only [Matrix.sub_apply, star_sub, sub_mul, Complex.sub_re, Finset.sum_sub_distrib]

lemma realFrob_sub_right {M N : ℕ} (A B₁ B₂ : Matrix (Fin M) (Fin N) ℂ) :
    realFrob A (B₁ - B₂) = realFrob A B₁ - realFrob A B₂ := by
  unfold realFrob
  simp only [Matrix.sub_apply, mul_sub, Complex.sub_re, Finset.sum_sub_distrib]

lemma realFrob_neg_right {M N : ℕ} (A B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob A (-B) = -realFrob A B := by
  unfold realFrob
  simp only [Matrix.neg_apply, mul_neg, Complex.neg_re, Finset.sum_neg_distrib]

lemma realFrob_mul_left_adj {M N K : ℕ} (C : Matrix (Fin M) (Fin K) ℂ)
    (A : Matrix (Fin K) (Fin N) ℂ) (B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob (C * A) B = realFrob A (Cᴴ * B) := by
  rw [realFrob_eq_trace_re, realFrob_eq_trace_re, Matrix.conjTranspose_mul, Matrix.mul_assoc]

lemma realFrob_mul_right_adj {M N K : ℕ} (A : Matrix (Fin M) (Fin K) ℂ)
    (B : Matrix (Fin M) (Fin N) ℂ) (C : Matrix (Fin N) (Fin K) ℂ) :
    realFrob A (B * C) = realFrob (A * Cᴴ) B := by
  rw [realFrob_eq_trace_re, realFrob_eq_trace_re, Matrix.conjTranspose_mul,
    Matrix.conjTranspose_conjTranspose]
  have hcyc : ((Aᴴ * (B * C)).trace) = ((C * Aᴴ * B).trace) := by
    rw [← Matrix.mul_assoc, Matrix.trace_mul_comm, Matrix.mul_assoc]
  rw [hcyc, Matrix.mul_assoc]

lemma frobNormSq_eq_sum_normSq {M N : ℕ} (A : Matrix (Fin M) (Fin N) ℂ) :
    frobNormSq A = ∑ i : Fin M, ∑ j : Fin N, Complex.normSq (A i j) := by
  unfold frobNormSq realFrob
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
  ring

lemma frobNormSq_nonneg {M N : ℕ} (A : Matrix (Fin M) (Fin N) ℂ) :
    0 ≤ frobNormSq A := by
  rw [frobNormSq_eq_sum_normSq]
  exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => Complex.normSq_nonneg _

lemma frobNormSq_eq_zero_iff {M N : ℕ} (A : Matrix (Fin M) (Fin N) ℂ) :
    frobNormSq A = 0 ↔ A = 0 := by
  rw [frobNormSq_eq_sum_normSq]
  constructor
  · intro h
    ext i j
    have hi : ∑ j' : Fin N, Complex.normSq (A i j') = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg (fun k _ => Finset.sum_nonneg fun l _ =>
        Complex.normSq_nonneg _)).mp h i (Finset.mem_univ i)
    have hij : Complex.normSq (A i j) = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg (fun l _ => Complex.normSq_nonneg _)).mp hi j
        (Finset.mem_univ j)
    exact Complex.normSq_eq_zero.mp hij
  · rintro rfl
    simp

/-- Exact `U(N)` gauge invariance of `P(X) = X Xᴴ`: right-multiplying `X` by any unitary `Q`
leaves the subspace projector invariant. -/
theorem stiefelProj_unitary_invariant {M N : ℕ}
    (X : Matrix (Fin M) (Fin N) ℂ) (Q : Matrix (Fin N) (Fin N) ℂ)
    (hQ : Q * Qᴴ = 1) :
    stiefelProj (X * Q) = stiefelProj X := by
  unfold stiefelProj
  rw [Matrix.conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Q, hQ, Matrix.one_mul]

lemma stiefelProj_hermitian {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ) :
    (stiefelProj X)ᴴ = stiefelProj X := by
  unfold stiefelProj
  rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]

lemma stiefelProj_idempotent {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) :
    stiefelProj X * stiefelProj X = stiefelProj X := by
  unfold stiefelProj
  rw [Matrix.mul_assoc, ← Matrix.mul_assoc Xᴴ, hX, Matrix.one_mul]

lemma hermPart_hermitian {N : ℕ} (A : Matrix (Fin N) (Fin N) ℂ) :
    (hermPart A)ᴴ = hermPart A := by
  unfold hermPart
  rw [Matrix.conjTranspose_smul, Matrix.conjTranspose_add, Matrix.conjTranspose_conjTranspose,
    Complex.star_def, Complex.conj_ofReal, add_comm]

/-- Exact Stiefel tangency: `Xᴴ (stiefelGrad X G) + (stiefelGrad X G)ᴴ X = 0` on `Xᴴ X = I`. -/
theorem stiefelGrad_tangent {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (G : Matrix (Fin M) (Fin N) ℂ) :
    Xᴴ * stiefelGrad X G + (stiefelGrad X G)ᴴ * X = 0 := by
  unfold stiefelGrad
  rw [Matrix.mul_sub, ← Matrix.mul_assoc, hX, Matrix.one_mul,
    Matrix.conjTranspose_sub, Matrix.conjTranspose_mul, hermPart_hermitian,
    Matrix.sub_mul, Matrix.mul_assoc, hX, Matrix.mul_one]
  unfold hermPart
  ext i j
  have hGX : (Gᴴ * X) i j = (Xᴴ * G)ᴴ i j := by
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  simp only [Matrix.add_apply, Matrix.sub_apply, Matrix.smul_apply, Matrix.zero_apply,
    smul_eq_mul, hGX]
  push_cast
  ring

/-- Exact Stiefel projection optimality: `⟨G, V⟩_F = ⟨stiefelGrad X G, V⟩_F` for every Stiefel
tangent vector `V` (`Xᴴ V + Vᴴ X = 0`). -/
theorem realFrob_stiefelGrad_eq_on_tangent {M N : ℕ}
    {X V : Matrix (Fin M) (Fin N) ℂ} (hV : Xᴴ * V + Vᴴ * X = 0)
    (G : Matrix (Fin M) (Fin N) ℂ) :
    realFrob (stiefelGrad X G) V = realFrob G V := by
  unfold stiefelGrad
  rw [realFrob_sub_left, realFrob_mul_left_adj]
  have hskew : realFrob (hermPart (Xᴴ * G)) (Xᴴ * V) = 0 := by
    have hVneg : (Xᴴ * V)ᴴ = -(Xᴴ * V) := by
      rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
      exact eq_neg_of_add_eq_zero_right hV
    have h1 : realFrob (hermPart (Xᴴ * G)) (Xᴴ * V) =
        realFrob (hermPart (Xᴴ * G))ᴴ (Xᴴ * V)ᴴ := by
      rw [realFrob_eq_trace_re, realFrob_eq_trace_re, Matrix.conjTranspose_conjTranspose]
      have htr : ((hermPart (Xᴴ * G) * (Xᴴ * V)ᴴ).trace) =
          star (((hermPart (Xᴴ * G))ᴴ * (Xᴴ * V)).trace) := by
        calc (hermPart (Xᴴ * G) * (Xᴴ * V)ᴴ).trace
            = ((Xᴴ * V)ᴴ * hermPart (Xᴴ * G)).trace := Matrix.trace_mul_comm _ _
          _ = (((hermPart (Xᴴ * G))ᴴ * (Xᴴ * V))ᴴ).trace := by
              congr 1
              symm
              rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
          _ = star (((hermPart (Xᴴ * G))ᴴ * (Xᴴ * V)).trace) := Matrix.trace_conjTranspose _
      rw [htr, Complex.star_def, Complex.conj_re]
    rw [hermPart_hermitian, hVneg, realFrob_neg_right] at h1
    linarith
  linarith

/-- Exact Euclidean Stiefel gradient norm identity: `⟨G, stiefelGrad X G⟩_F = ‖stiefelGrad X G‖_F²`. -/
theorem realFrob_grad_stiefelGrad {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (G : Matrix (Fin M) (Fin N) ℂ) :
    realFrob G (stiefelGrad X G) = frobNormSq (stiefelGrad X G) := by
  rw [← realFrob_stiefelGrad_eq_on_tangent (stiefelGrad_tangent hX G) G]
  rfl

/-- Exact horizontal tangency: `Xᴴ (horizPrecondDir Ainv X G) = 0`. -/
theorem horizPrecondDir_horizontal {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (Ainv : Matrix (Fin M) (Fin M) ℂ) (G : Matrix (Fin M) (Fin N) ℂ) :
    Xᴴ * horizPrecondDir Ainv X G = 0 := by
  unfold horizPrecondDir stiefelProj
  have hkill : Xᴴ * (1 - X * Xᴴ) = 0 := by
    rw [Matrix.mul_sub, Matrix.mul_one, ← Matrix.mul_assoc, hX, Matrix.one_mul, sub_self]
  calc Xᴴ * ((1 - X * Xᴴ) * Ainv * (1 - X * Xᴴ) * G)
      = (Xᴴ * (1 - X * Xᴴ)) * (Ainv * (1 - X * Xᴴ) * G) := by simp [Matrix.mul_assoc]
    _ = 0 := by rw [hkill, Matrix.zero_mul]

theorem horizPrecondDir_tangent {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (Ainv : Matrix (Fin M) (Fin M) ℂ) (G : Matrix (Fin M) (Fin N) ℂ) :
    Xᴴ * horizPrecondDir Ainv X G + (horizPrecondDir Ainv X G)ᴴ * X = 0 := by
  have h0 := horizPrecondDir_horizontal hX Ainv G
  have h0c : (horizPrecondDir Ainv X G)ᴴ * X = 0 := by
    have := congrArg Matrix.conjTranspose h0
    simpa [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose] using this
  rw [h0, h0c, add_zero]

/-- Exact positive-definite horizontal metric dissipation pairing:
`⟨G, horizPrecondDir Ainv X G⟩_F = ⟨(1 - P) G, Ainv ((1 - P) G)⟩_F`. -/
theorem realFrob_grad_horizPrecondDir {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (Ainv : Matrix (Fin M) (Fin M) ℂ) (G : Matrix (Fin M) (Fin N) ℂ) :
    realFrob G (horizPrecondDir Ainv X G) =
      realFrob (horizGrad X G) (Ainv * horizGrad X G) := by
  unfold horizPrecondDir horizGrad
  have hQ : (1 - stiefelProj X)ᴴ = 1 - stiefelProj X := by
    rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, stiefelProj_hermitian]
  calc realFrob G ((1 - stiefelProj X) * Ainv * (1 - stiefelProj X) * G)
      = realFrob G ((1 - stiefelProj X) * (Ainv * ((1 - stiefelProj X) * G))) := by
        simp [Matrix.mul_assoc]
    _ = realFrob ((1 - stiefelProj X)ᴴ * G) (Ainv * ((1 - stiefelProj X) * G)) := by
        rw [realFrob_comm, realFrob_mul_left_adj, realFrob_comm]
    _ = realFrob ((1 - stiefelProj X) * G) (Ainv * ((1 - stiefelProj X) * G)) := by
        rw [hQ]

/-- Exact equivalence between horizontal stationarity `(1 - P) F X = 0` and Brillouin projector
stationarity `(1 - P) F P = 0` on `Xᴴ X = 1`. -/
theorem horiz_stationary_iff_brillouin {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (F : Matrix (Fin M) (Fin M) ℂ) :
    (1 - stiefelProj X) * (F * X) = 0 ↔ (1 - stiefelProj X) * F * stiefelProj X = 0 := by
  unfold stiefelProj
  constructor
  · intro h
    calc (1 - X * Xᴴ) * F * (X * Xᴴ)
        = ((1 - X * Xᴴ) * (F * X)) * Xᴴ := by simp [Matrix.mul_assoc]
      _ = 0 := by rw [h, Matrix.zero_mul]
  · intro h
    calc (1 - X * Xᴴ) * (F * X)
        = (1 - X * Xᴴ) * F * (X * (Xᴴ * X)) := by rw [hX, Matrix.mul_one, Matrix.mul_assoc]
      _ = ((1 - X * Xᴴ) * F * (X * Xᴴ)) * X := by simp [Matrix.mul_assoc]
      _ = 0 := by rw [h, Matrix.zero_mul]

/-- **Strict-Positivity Brillouin Stationarity Corollary:** when `Ainv` is strictly positive
definite (`∀ V ≠ 0, 0 < realFrob V (Ainv * V)`), horizontal preconditioned dissipation
`-2 * realFrob (horizGrad X (F * X)) (Ainv * horizGrad X (F * X))` vanishes if and only if
Brillouin projector stationarity `(1 - P) F P = 0` holds.
(By contrast, the general nonincrease theorem only assumes quadratic-form nonnegativity
`0 ≤ realFrob V (Ainv * V)`, which allows degenerate `Ainv = 0` to stall away from stationarity.) -/
theorem horizPrecond_dissipation_zero_iff_brillouin {M N : ℕ}
    {X : Matrix (Fin M) (Fin N) ℂ} (hX : Xᴴ * X = 1)
    (F Ainv : Matrix (Fin M) (Fin M) ℂ)
    (hApos : ∀ V : Matrix (Fin M) (Fin N) ℂ, V ≠ 0 → 0 < realFrob V (Ainv * V)) :
    -2 * realFrob (horizGrad X (F * X)) (Ainv * horizGrad X (F * X)) = 0 ↔
      (1 - stiefelProj X) * F * stiefelProj X = 0 := by
  rw [← horiz_stationary_iff_brillouin hX F]
  change -2 * realFrob (horizGrad X (F * X)) (Ainv * horizGrad X (F * X)) = 0 ↔
    horizGrad X (F * X) = 0
  constructor
  · intro hdiss
    by_contra hne
    have hpos := hApos (horizGrad X (F * X)) hne
    linarith
  · intro hzero
    rw [hzero, Matrix.mul_zero]
    unfold realFrob
    simp

/-- Genuine nonlinear self-consistent electronic energy functional (Hartree–Fock / Kohn–Sham form):
`E(h, L, X) = Re Tr(h P) + (1/2) Re Tr(Pᴴ L(P))` where `P = X Xᴴ`. -/
def electronicEnergy {M N : ℕ}
    (h : Matrix (Fin M) (Fin M) ℂ)
    (L : Matrix (Fin M) (Fin M) ℂ → Matrix (Fin M) (Fin M) ℂ)
    (X : Matrix (Fin M) (Fin N) ℂ) : ℝ :=
  realFrob h (stiefelProj X) + (1 / 2 : ℝ) * realFrob (stiefelProj X) (L (stiefelProj X))

/-- Self-consistent Fock operator `F(h, L, P) = h + L(P)`. -/
def fockOp {M : ℕ} (h : Matrix (Fin M) (Fin M) ℂ)
    (L : Matrix (Fin M) (Fin M) ℂ → Matrix (Fin M) (Fin M) ℂ)
    (P : Matrix (Fin M) (Fin M) ℂ) : Matrix (Fin M) (Fin M) ℂ :=
  h + L P

lemma hasDerivAt_re_im_of_complex {z : ℝ → ℂ} {z' : ℂ} {t : ℝ}
    (hz : HasDerivAt z z' t) :
    HasDerivAt (fun s => (z s).re) z'.re t ∧ HasDerivAt (fun s => (z s).im) z'.im t :=
  ⟨Complex.reCLM.hasFDerivAt.comp_hasDerivAt t hz,
   Complex.imCLM.hasFDerivAt.comp_hasDerivAt t hz⟩

lemma hasDerivAt_realFrob_pair {M N : ℕ}
    {A B : ℝ → Matrix (Fin M) (Fin N) ℂ}
    {A' B' : Matrix (Fin M) (Fin N) ℂ} {t : ℝ}
    (hA : ∀ i j, HasDerivAt (fun s => (A s i j).re) (A' i j).re t ∧
                 HasDerivAt (fun s => (A s i j).im) (A' i j).im t)
    (hB : ∀ i j, HasDerivAt (fun s => (B s i j).re) (B' i j).re t ∧
                 HasDerivAt (fun s => (B s i j).im) (B' i j).im t) :
    HasDerivAt (fun s => realFrob (A s) (B s))
      (realFrob A' (B t) + realFrob (A t) B') t := by
  unfold realFrob
  have hsum : HasDerivAt
      (fun s => ∑ i : Fin M, ∑ j : Fin N,
        ((A s i j).re * (B s i j).re + (A s i j).im * (B s i j).im))
      (∑ i : Fin M, ∑ j : Fin N,
        (((A' i j).re * (B t i j).re + (A t i j).re * (B' i j).re) +
         ((A' i j).im * (B t i j).im + (A t i j).im * (B' i j).im))) t := by
    refine HasDerivAt.fun_sum fun i _ => HasDerivAt.fun_sum fun j _ => ?_
    exact ((hA i j).1.mul (hB i j).1).add ((hA i j).2.mul (hB i j).2)
  convert hsum using 1
  · ext s
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
  · rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => ?_
    simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring

lemma hasDerivAt_stiefelProj_entries {M N : ℕ}
    {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {X' : Matrix (Fin M) (Fin N) ℂ} {t : ℝ}
    (hX : ∀ i a, HasDerivAt (fun s => X s i a) (X' i a) t) :
    ∀ i j,
      HasDerivAt (fun s => (stiefelProj (X s) i j).re)
        ((X' * (X t)ᴴ + X t * X'ᴴ) i j).re t ∧
      HasDerivAt (fun s => (stiefelProj (X s) i j).im)
        ((X' * (X t)ᴴ + X t * X'ᴴ) i j).im t := by
  intro i j
  have hre : ∀ a, HasDerivAt (fun s => (X s i a).re) (X' i a).re t :=
    fun a => (hasDerivAt_re_im_of_complex (hX i a)).1
  have him : ∀ a, HasDerivAt (fun s => (X s i a).im) (X' i a).im t :=
    fun a => (hasDerivAt_re_im_of_complex (hX i a)).2
  have hjre : ∀ a, HasDerivAt (fun s => (X s j a).re) (X' j a).re t :=
    fun a => (hasDerivAt_re_im_of_complex (hX j a)).1
  have hjim : ∀ a, HasDerivAt (fun s => (X s j a).im) (X' j a).im t :=
    fun a => (hasDerivAt_re_im_of_complex (hX j a)).2
  constructor
  · have h1 : HasDerivAt
        (fun s => ∑ a : Fin N, ((X s i a).re * (X s j a).re + (X s i a).im * (X s j a).im))
        (∑ a : Fin N, (((X' i a).re * (X t j a).re + (X t i a).re * (X' j a).re) +
                        ((X' i a).im * (X t j a).im + (X t i a).im * (X' j a).im))) t :=
      HasDerivAt.fun_sum fun a _ => ((hre a).mul (hjre a)).add ((him a).mul (hjim a))
    convert h1 using 1
    · ext s
      simp only [stiefelProj, Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.re_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
    · simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
        Complex.add_re, Complex.re_sum]
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => ?_
      simp only [Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
  · have h1 : HasDerivAt
        (fun s => ∑ a : Fin N, ((X s i a).im * (X s j a).re - (X s i a).re * (X s j a).im))
        (∑ a : Fin N, (((X' i a).im * (X t j a).re + (X t i a).im * (X' j a).re) -
                        ((X' i a).re * (X t j a).im + (X t i a).re * (X' j a).im))) t :=
      HasDerivAt.fun_sum fun a _ => ((him a).mul (hjre a)).sub ((hre a).mul (hjim a))
    convert h1 using 1
    · ext s
      simp only [stiefelProj, Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.im_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      simp only [Complex.mul_im, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
    · simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
        Complex.add_im, Complex.im_sum]
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun a _ => ?_
      simp only [Complex.mul_im, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring

lemma realFrob_herm_proj_deriv {M N : ℕ}
    {F : Matrix (Fin M) (Fin M) ℂ} (hF : Fᴴ = F)
    (X X' : Matrix (Fin M) (Fin N) ℂ) :
    realFrob F (X' * Xᴴ + X * X'ᴴ) = 2 * realFrob (F * X) X' := by
  rw [realFrob_add_right]
  have h1 : realFrob F (X' * Xᴴ) = realFrob (F * X) X' := by
    rw [realFrob_mul_right_adj, Matrix.conjTranspose_conjTranspose]
  have h2 : realFrob F (X * X'ᴴ) = realFrob (F * X) X' := by
    rw [realFrob_eq_trace_re, realFrob_eq_trace_re]
    have htr : (Fᴴ * (X * X'ᴴ)).trace = star (((F * X)ᴴ * X').trace) := by
      calc (Fᴴ * (X * X'ᴴ)).trace
          = (X'ᴴ * (Fᴴ * X)).trace := by rw [← Matrix.mul_assoc, Matrix.trace_mul_comm]
        _ = (X'ᴴ * (F * X)).trace := by rw [hF]
        _ = (((F * X)ᴴ * X')ᴴ).trace := by
            rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
        _ = star (((F * X)ᴴ * X').trace) := Matrix.trace_conjTranspose _
    rw [htr, Complex.star_def, Complex.conj_re]
  linarith

/-- **Constructive `HasDerivAt` Chain Rule for Nonlinear Self-Consistent Density-Matrix Energy:**
derives `d/dt E(h, L, X(t)) = 2 Re Tr((F(P(t)) X(t))ᴴ X'(t))` directly by differentiating
`P(t) = X(t) X(t)ᴴ` entrywise (never assumes the energy derivative as a hypothesis). -/
theorem electronicEnergy_hasDerivAt {M N : ℕ}
    (h : Matrix (Fin M) (Fin M) ℂ) (hh : hᴴ = h)
    (L : Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ)
    (hLherm : ∀ P, Pᴴ = P → (L P)ᴴ = L P)
    (hLsa : ∀ A B, realFrob A (L B) = realFrob (L A) B)
    {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {X' : Matrix (Fin M) (Fin N) ℂ} {t : ℝ}
    (hX : ∀ i a, HasDerivAt (fun s => X s i a) (X' i a) t) :
    HasDerivAt (fun s => electronicEnergy h L (X s))
      (2 * realFrob (fockOp h L (stiefelProj (X t)) * X t) X') t := by
  let P : ℝ → Matrix (Fin M) (Fin M) ℂ := fun s => stiefelProj (X s)
  let P' : Matrix (Fin M) (Fin M) ℂ := X' * (X t)ᴴ + X t * X'ᴴ
  have hP := hasDerivAt_stiefelProj_entries hX
  have hlin : HasDerivAt (fun s => realFrob h (P s)) (realFrob h P') t := by
    have hconst : ∀ i j,
        HasDerivAt (fun _ : ℝ => (h i j).re) (((0 : Matrix (Fin M) (Fin M) ℂ) i j).re) t ∧
        HasDerivAt (fun _ : ℝ => (h i j).im) (((0 : Matrix (Fin M) (Fin M) ℂ) i j).im) t :=
      fun i j => ⟨hasDerivAt_const t _, hasDerivAt_const t _⟩
    have h0 := hasDerivAt_realFrob_pair hconst hP
    have hz : realFrob (0 : Matrix (Fin M) (Fin M) ℂ) (P t) = 0 := by
      unfold realFrob; simp
    simpa [P, P', hz] using h0
  let E_re : Fin M → Fin M → Matrix (Fin M) (Fin M) ℂ :=
    fun p q => Matrix.single p q (1 : ℂ)
  let E_im : Fin M → Fin M → Matrix (Fin M) (Fin M) ℂ :=
    fun p q => Matrix.single p q Complex.I
  have hdecomp : ∀ A : Matrix (Fin M) (Fin M) ℂ,
      A = ∑ p : Fin M, ∑ q : Fin M,
            ((A p q).re • E_re p q + (A p q).im • E_im p q) := by
    intro A
    ext i j
    simp only [Matrix.sum_apply, Matrix.add_apply, Matrix.smul_apply, E_re, E_im,
      Complex.real_smul]
    rw [Finset.sum_eq_single i]
    · rw [Finset.sum_eq_single j]
      · simp only [Matrix.single_apply_same, mul_one, Complex.re_add_im]
      · intro q _ hqj
        have h1 : Matrix.single i q (1 : ℂ) i j = 0 := by
          rw [Matrix.single_apply]; simp [hqj]
        have h2 : Matrix.single i q Complex.I i j = 0 := by
          rw [Matrix.single_apply]; simp [hqj]
        simp [h1, h2]
      · intro hj; exact absurd (Finset.mem_univ j) hj
    · intro p _ hpi
      refine Finset.sum_eq_zero fun q _ => ?_
      have h1 : Matrix.single p q (1 : ℂ) i j = 0 := by
        rw [Matrix.single_apply]; simp [hpi]
      have h2 : Matrix.single p q Complex.I i j = 0 := by
        rw [Matrix.single_apply]; simp [hpi]
      simp [h1, h2]
    · intro hi; exact absurd (Finset.mem_univ i) hi
  have hLdecomp : ∀ A : Matrix (Fin M) (Fin M) ℂ,
      L A = ∑ p : Fin M, ∑ q : Fin M,
              ((A p q).re • L (E_re p q) + (A p q).im • L (E_im p q)) := by
    intro A
    conv_lhs => rw [hdecomp A]
    simp only [map_sum, map_add, map_smul]
  have hLP : ∀ i j,
      HasDerivAt (fun s => (L (P s) i j).re) (L P' i j).re t ∧
      HasDerivAt (fun s => (L (P s) i j).im) (L P' i j).im t := by
    intro i j
    constructor
    · have hd : HasDerivAt
          (fun s => ∑ p : Fin M, ∑ q : Fin M,
            ((P s p q).re * (L (E_re p q) i j).re + (P s p q).im * (L (E_im p q) i j).re))
          (∑ p : Fin M, ∑ q : Fin M,
            ((P' p q).re * (L (E_re p q) i j).re + (P' p q).im * (L (E_im p q) i j).re)) t :=
        HasDerivAt.fun_sum fun p _ => HasDerivAt.fun_sum fun q _ =>
          ((hP p q).1.mul_const _).add ((hP p q).2.mul_const _)
      convert hd using 1
      · ext s
        rw [hLdecomp (P s)]
        simp only [Matrix.sum_apply, Matrix.add_apply, Matrix.smul_apply, Complex.re_sum,
          Complex.add_re, Complex.real_smul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
          zero_mul, sub_zero]
      · rw [hLdecomp P']
        simp only [Matrix.sum_apply, Matrix.add_apply, Matrix.smul_apply, Complex.re_sum,
          Complex.add_re, Complex.real_smul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
          zero_mul, sub_zero]
    · have hd : HasDerivAt
          (fun s => ∑ p : Fin M, ∑ q : Fin M,
            ((P s p q).re * (L (E_re p q) i j).im + (P s p q).im * (L (E_im p q) i j).im))
          (∑ p : Fin M, ∑ q : Fin M,
            ((P' p q).re * (L (E_re p q) i j).im + (P' p q).im * (L (E_im p q) i j).im)) t :=
        HasDerivAt.fun_sum fun p _ => HasDerivAt.fun_sum fun q _ =>
          ((hP p q).1.mul_const _).add ((hP p q).2.mul_const _)
      convert hd using 1
      · ext s
        rw [hLdecomp (P s)]
        simp only [Matrix.sum_apply, Matrix.add_apply, Matrix.smul_apply, Complex.im_sum,
          Complex.add_im, Complex.real_smul, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
          zero_mul, add_zero]
      · rw [hLdecomp P']
        simp only [Matrix.sum_apply, Matrix.add_apply, Matrix.smul_apply, Complex.im_sum,
          Complex.add_im, Complex.real_smul, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
          zero_mul, add_zero]
  have hquad : HasDerivAt (fun s => (1 / 2 : ℝ) * realFrob (P s) (L (P s)))
      ((1 / 2 : ℝ) * (realFrob P' (L (P t)) + realFrob (P t) (L P'))) t :=
    (hasDerivAt_realFrob_pair hP hLP).const_mul (1 / 2 : ℝ)
  have htot := hlin.add hquad
  have hF_herm : (fockOp h L (P t))ᴴ = fockOp h L (P t) := by
    unfold fockOp
    rw [Matrix.conjTranspose_add, hh, hLherm (P t) (stiefelProj_hermitian (X t))]
  have hval : realFrob h P' + (1 / 2 : ℝ) * (realFrob P' (L (P t)) + realFrob (P t) (L P')) =
      2 * realFrob (fockOp h L (P t) * X t) X' := by
    have hsym : realFrob (P t) (L P') = realFrob (L (P t)) P' := hLsa (P t) P'
    have hcomm : realFrob P' (L (P t)) = realFrob (L (P t)) P' := realFrob_comm _ _
    have hcombine : realFrob h P' + (1 / 2 : ℝ) * (realFrob P' (L (P t)) + realFrob (P t) (L P')) =
        realFrob (fockOp h L (P t)) P' := by
      calc realFrob h P' + (1 / 2 : ℝ) * (realFrob P' (L (P t)) + realFrob (P t) (L P'))
          = realFrob h P' + realFrob (L (P t)) P' := by rw [hsym, hcomm]; ring
        _ = realFrob (fockOp h L (P t)) P' := by unfold fockOp; rw [realFrob_add_left]
    rw [hcombine]
    exact realFrob_herm_proj_deriv hF_herm (X t) X'
  rw [hval] at htot
  exact htot

/-- **Exact Variational Living Dielectric Free Energy (Astra `P0-A` Unified Sign):**
identifying `K / K_vac` with inverse permittivity `ε⁻¹` on any finite spatial grid `ι` with
weights `w_i ≥ 0`, energy-density scale `u_* > 0`, lattice coordination `r > 4`, and electric
displacement strain `s_i = |D_i|² / (8 π u_* K_vac)`:
`U_living(r, u_*, w, s, K) = ∑ i, w_i u_* (bondFreeEnergy r (1 - s_i) (K_i) - e_vac r)`. -/
def livingDielectricEnergy {ι : Type*} [Fintype ι]
    (r uStar : ℝ) (w s K : ι → ℝ) : ℝ :=
  ∑ i : ι, w i * uStar * (bondFreeEnergy r (1 - s i) (K i) - e_vac r)

/-- Frozen vacuum electrostatic energy `U_frozen = ∑ i, w_i u_* K_vac(r) s_i = ∑ w_i |D_i|²/(8π)`. -/
def frozenDielectricEnergy {ι : Type*} [Fintype ι]
    (r uStar : ℝ) (w s : ι → ℝ) : ℝ :=
  ∑ i : ι, w i * uStar * (K_vac r * s i)

/-- Equilibrated living dielectric envelope energy `∑ i, w_i u_* E_clr(r, s_i)`. -/
def livingEquilDielectricEnergy {ι : Type*} [Fintype ι]
    (r uStar : ℝ) (w s : ι → ℝ) : ℝ :=
  ∑ i : ι, w i * uStar * E_clr r (s i)

theorem livingDielectricEnergy_at_frozen {ι : Type*} [Fintype ι]
    (r uStar : ℝ) (w s : ι → ℝ) :
    livingDielectricEnergy r uStar w s (fun _ => K_vac r) =
      frozenDielectricEnergy r uStar w s := by
  unfold livingDielectricEnergy frozenDielectricEnergy e_vac bondFreeEnergy
  refine Finset.sum_congr rfl fun i _ => ?_
  ring

theorem livingDielectricEnergy_softening_excess {ι : Type*} [Fintype ι]
    {r uStar : ℝ} (hr : 4 < r) (hu : 0 < uStar)
    (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ s i) :
    frozenDielectricEnergy r uStar w s - livingEquilDielectricEnergy r uStar w s =
      ∑ i : ι, w i * uStar * softeningExcess r (s i) ∧
    0 ≤ frozenDielectricEnergy r uStar w s - livingEquilDielectricEnergy r uStar w s := by
  have heq : frozenDielectricEnergy r uStar w s - livingEquilDielectricEnergy r uStar w s =
      ∑ i : ι, w i * uStar * softeningExcess r (s i) := by
    unfold frozenDielectricEnergy livingEquilDielectricEnergy softeningExcess
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_; ring
  refine ⟨heq, ?_⟩
  rw [heq]
  refine Finset.sum_nonneg fun i _ => ?_
  have hse : 0 ≤ softeningExcess r (s i) := by
    rcases (hs i).eq_or_lt with h0 | hpos
    · rw [← h0, softeningExcess_zero]
    · exact (softeningExcess_pos hr hpos).le
  exact mul_nonneg (mul_nonneg (hw i) hu.le) hse

theorem livingDielectricEnergy_clr_lyapunov {ι : Type*} [Fintype ι]
    {r uStar η t : ℝ} (hr : 0 < r) (hu : 0 < uStar) (hη : 0 < η)
    (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (K : ι → ℝ → ℝ) (hKpos : ∀ i, 0 < K i t)
    (hKode : ∀ i, HasDerivAt (K i) (clrDriftPlus η r (1 - s i) (K i t)) t) :
    HasDerivAt (fun τ => livingDielectricEnergy r uStar w s (fun i => K i τ))
      (-∑ i : ι, w i * uStar * η * R_plus (K i t) *
          (phiPlusSlope r (K i t) - (1 - s i)) ^ 2) t ∧
    -∑ i : ι, w i * uStar * η * R_plus (K i t) *
        (phiPlusSlope r (K i t) - (1 - s i)) ^ 2 ≤ 0 := by
  have hterm : ∀ i : ι,
      HasDerivAt (fun τ => w i * uStar * (bondFreeEnergy r (1 - s i) (K i τ) - e_vac r))
        (-(w i * uStar * η * R_plus (K i t) * (phiPlusSlope r (K i t) - (1 - s i)) ^ 2)) t := by
    intro i
    have hphi : HasDerivAt (phiPlus r) (phiPlusSlope r (K i t)) (K i t) :=
      phiPlus_hasDerivAt hr (hKpos i)
    have hbf : HasDerivAt (fun k => bondFreeEnergy r (1 - s i) k - e_vac r)
        (phiPlusSlope r (K i t) - (1 - s i)) (K i t) := by
      unfold bondFreeEnergy
      have hlin : HasDerivAt (fun k : ℝ => (1 - s i) * k) ((1 - s i) * 1) (K i t) :=
        (hasDerivAt_id (K i t)).const_mul (1 - s i)
      have h1 : HasDerivAt (fun k : ℝ => phiPlus r k - (1 - s i) * k - e_vac r)
          (phiPlusSlope r (K i t) - (1 - s i) * 1 - 0) (K i t) :=
        (hphi.sub hlin).sub (hasDerivAt_const (K i t) (e_vac r))
      convert h1 using 1; ring
    have hcomp := (hbf.comp t (hKode i)).const_mul (w i * uStar)
    convert hcomp using 1
    rw [clrDriftPlus_eq_mobility_form η r (1 - s i) (hKpos i) hr.ne']
    ring
  have hsum := HasDerivAt.fun_sum fun i (_ : i ∈ Finset.univ) => hterm i
  have hneg : (∑ i : ι, -(w i * uStar * η * R_plus (K i t) *
      (phiPlusSlope r (K i t) - (1 - s i)) ^ 2)) =
      -∑ i : ι, w i * uStar * η * R_plus (K i t) *
        (phiPlusSlope r (K i t) - (1 - s i)) ^ 2 := by
    rw [Finset.sum_neg_distrib]
  refine ⟨?_, ?_⟩
  · simpa [livingDielectricEnergy, hneg] using hsum
  · rw [neg_nonpos]
    refine Finset.sum_nonneg fun i _ => ?_
    have hRp : 0 < R_plus (K i t) := (R_plus_bounds (hKpos i)).1
    exact mul_nonneg (mul_nonneg (mul_nonneg (mul_nonneg (hw i) hu.le) hη.le) hRp.le) (sq_nonneg _)

/-- **HEADLINE PART 1 (`.mathematics`) — COMPLEX STIEFEL/GRASSMANN HORIZONTAL COHERENCE ASCENT &
VARIATIONAL LIVING DIELECTRIC LYAPUNOV LAW:** -/
theorem complex_stiefel_ascent_and_living_dielectric_lyapunov_law :
    (∀ {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ) (Q : Matrix (Fin N) (Fin N) ℂ),
      Q * Qᴴ = 1 → stiefelProj (X * Q) = stiefelProj X) ∧
    (∀ {M N : ℕ} (h : Matrix (Fin M) (Fin M) ℂ), hᴴ = h →
      ∀ (L : Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ),
      (∀ P, Pᴴ = P → (L P)ᴴ = L P) →
      (∀ A B, realFrob A (L B) = realFrob (L A) B) →
      ∀ {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {t : ℝ},
      (X t)ᴴ * X t = 1 →
      let G := fockOp h L (stiefelProj (X t)) * X t
      ((∀ i a, HasDerivAt (fun s => X s i a) (-(stiefelGrad (X t) G) i a) t) →
        HasDerivAt (fun s => electronicEnergy h L (X s))
          (-2 * frobNormSq (stiefelGrad (X t) G)) t ∧
        -2 * frobNormSq (stiefelGrad (X t) G) ≤ 0) ∧
      (∀ (Ainv : Matrix (Fin M) (Fin M) ℂ),
        (∀ V : Matrix (Fin M) (Fin N) ℂ, 0 ≤ realFrob V (Ainv * V)) →
        (∀ i a, HasDerivAt (fun s => X s i a) (-(horizPrecondDir Ainv (X t) G) i a) t) →
        HasDerivAt (fun s => electronicEnergy h L (X s))
          (-2 * realFrob (horizGrad (X t) G) (Ainv * horizGrad (X t) G)) t ∧
        -2 * realFrob (horizGrad (X t) G) (Ainv * horizGrad (X t) G) ≤ 0)) ∧
    (∀ {ι : Type*} [Fintype ι] {r uStar η t : ℝ}, 4 < r → 0 < uStar → 0 < η →
      ∀ (w s : ι → ℝ), (∀ i, 0 ≤ w i) → (∀ i, 0 ≤ s i) →
      (livingDielectricEnergy r uStar w s (fun _ => K_vac r) =
        frozenDielectricEnergy r uStar w s) ∧
      (frozenDielectricEnergy r uStar w s - livingEquilDielectricEnergy r uStar w s =
        ∑ i : ι, w i * uStar * softeningExcess r (s i)) ∧
      (∀ (K : ι → ℝ → ℝ), (∀ i, 0 < K i t) →
        (∀ i, HasDerivAt (K i) (clrDriftPlus η r (1 - s i) (K i t)) t) →
        HasDerivAt (fun τ => livingDielectricEnergy r uStar w s (fun i => K i τ))
          (-∑ i : ι, w i * uStar * η * R_plus (K i t) *
              (phiPlusSlope r (K i t) - (1 - s i)) ^ 2) t ∧
        -∑ i : ι, w i * uStar * η * R_plus (K i t) *
            (phiPlusSlope r (K i t) - (1 - s i)) ^ 2 ≤ 0)) := by
  refine ⟨fun X Q hQ => stiefelProj_unitary_invariant X Q hQ, ?_, ?_⟩
  · intro M N h hh L hLh hLsa X t hXt G
    constructor
    · intro hode
      have hd := electronicEnergy_hasDerivAt h hh L hLh hLsa hode
      change HasDerivAt (fun s => electronicEnergy h L (X s))
        (2 * realFrob G (-stiefelGrad (X t) G)) t at hd
      have hval : 2 * realFrob G (-stiefelGrad (X t) G) = -2 * frobNormSq (stiefelGrad (X t) G) := by
        rw [realFrob_neg_right, realFrob_grad_stiefelGrad hXt G]; ring
      rw [hval] at hd
      exact ⟨hd, by linarith [frobNormSq_nonneg (stiefelGrad (X t) G)]⟩
    · intro Ainv hApd hode
      have hd := electronicEnergy_hasDerivAt h hh L hLh hLsa hode
      change HasDerivAt (fun s => electronicEnergy h L (X s))
        (2 * realFrob G (-horizPrecondDir Ainv (X t) G)) t at hd
      have hval : 2 * realFrob G (-horizPrecondDir Ainv (X t) G) =
          -2 * realFrob (horizGrad (X t) G) (Ainv * horizGrad (X t) G) := by
        rw [realFrob_neg_right, realFrob_grad_horizPrecondDir Ainv G]; ring
      rw [hval] at hd
      exact ⟨hd, by linarith [hApd (horizGrad (X t) G)]⟩
  · intro ι _ r uStar η t hr hu hη w s hw hs
    have hr0 : 0 < r := by linarith
    refine ⟨livingDielectricEnergy_at_frozen r uStar w s,
      (livingDielectricEnergy_softening_excess hr hu w s hw hs).1,
      fun K hKp hKode => livingDielectricEnergy_clr_lyapunov hr0 hu hη w s hw K hKp hKode⟩

end ComplexStiefelAndLivingDielectric

/-! ##########################################################################################
    PART 2 — ELEMENTARY KY FAN BOSONIC VS. STIEFEL PAULI SEPARATION & SHELL COUNTING
    ########################################################################################## -/

section BosonicVsStiefelPauliAndShellCounting

/-- Diagonal-eigenbasis single-particle energy `E(lam, X) = ∑_i lam_i ∑_a |X_{i,a}|²`. -/
def eigEnergy {M N : ℕ} (lam : Fin M → ℝ) (X : Matrix (Fin M) (Fin N) ℂ) : ℝ :=
  ∑ i : Fin M, lam i * (∑ a : Fin N, Complex.normSq (X i a))

/-- Occupation weight on eigenstate `i`: `w_i(X) = ∑_a |X_{i,a}|²`. -/
def eigWeight {M N : ℕ} (X : Matrix (Fin M) (Fin N) ℂ) (i : Fin M) : ℝ :=
  ∑ a : Fin N, Complex.normSq (X i a)

/-- First-`N` ordered eigenstate energy sum `E_Stiefel^*(lam, N) = ∑_{k < N} lam_k`. -/
def stiefelMinEnergy {M : ℕ} (lam : Fin M → ℝ) (N : ℕ) (hNM : N ≤ M) : ℝ :=
  ∑ k : Fin N, lam ⟨k.1, lt_of_lt_of_le k.2 hNM⟩

/-- Bosonic ground matrix placing all `N` states into eigenmode `0`. -/
def bosonGroundMat (M N : ℕ) (_hM : 0 < M) : Matrix (Fin M) (Fin N) ℂ :=
  fun i _ => if i.1 = 0 then (1 : ℂ) else 0

/-- First-`N` standard Stiefel basis matrix `X_{i,a} = δ_{i,a}`. -/
def stiefelGroundMat (M N : ℕ) (_hNM : N ≤ M) : Matrix (Fin M) (Fin N) ℂ :=
  fun i a => if i.1 = a.1 then (1 : ℂ) else 0

/-- **Bosonic Collapse Lower Bound & Exact Attainability:**
when only column unit-norms (`∑_i |X_{i,a}|² = 1`) are enforced, every `N`-particle state has
`E(lam, X) ≥ N * lam 0`, attained by `bosonGroundMat` with zero marginal jump for all `N`. -/
theorem bosonic_collapse_lower_bound {M N : ℕ} (hM : 0 < M)
    (lam : Fin M → ℝ) (hmono : Monotone lam) :
    (∀ X : Matrix (Fin M) (Fin N) ℂ,
      (∀ a : Fin N, ∑ i : Fin M, Complex.normSq (X i a) = 1) →
      (N : ℝ) * lam ⟨0, hM⟩ ≤ eigEnergy lam X) ∧
    (∀ a : Fin N, ∑ i : Fin M, Complex.normSq (bosonGroundMat M N hM i a) = 1) ∧
    eigEnergy lam (bosonGroundMat M N hM) = (N : ℝ) * lam ⟨0, hM⟩ := by
  refine ⟨?_, ?_, ?_⟩
  · intro X hcol
    unfold eigEnergy
    have hsw : ∑ i : Fin M, lam i * (∑ a : Fin N, Complex.normSq (X i a)) =
        ∑ a : Fin N, ∑ i : Fin M, lam i * Complex.normSq (X i a) := by
      simp_rw [Finset.mul_sum]; rw [Finset.sum_comm]
    rw [hsw]
    have hle : ∀ a : Fin N, lam ⟨0, hM⟩ ≤ ∑ i : Fin M, lam i * Complex.normSq (X i a) := by
      intro a
      calc lam ⟨0, hM⟩ = lam ⟨0, hM⟩ * ∑ i : Fin M, Complex.normSq (X i a) := by
            rw [hcol a, mul_one]
        _ = ∑ i : Fin M, lam ⟨0, hM⟩ * Complex.normSq (X i a) := Finset.mul_sum _ _ _
        _ ≤ ∑ i : Fin M, lam i * Complex.normSq (X i a) := by
            refine Finset.sum_le_sum fun i _ =>
              mul_le_mul_of_nonneg_right (hmono (Nat.zero_le i.1)) (Complex.normSq_nonneg _)
    calc (N : ℝ) * lam ⟨0, hM⟩ = ∑ _a : Fin N, lam ⟨0, hM⟩ := by simp
      _ ≤ ∑ a : Fin N, ∑ i : Fin M, lam i * Complex.normSq (X i a) := Finset.sum_le_sum fun a _ => hle a
  · intro a
    rw [Finset.sum_eq_single ⟨0, hM⟩]
    · simp [bosonGroundMat]
    · intro i _ hi
      have hne : i.1 ≠ 0 := fun h => hi (Fin.ext h)
      simp [bosonGroundMat, hne]
    · intro h; exact absurd (Finset.mem_univ _) h
  · unfold eigEnergy
    rw [Finset.sum_eq_single ⟨0, hM⟩]
    · simp [bosonGroundMat]; ring
    · intro i _ hi
      have hne : i.1 ≠ 0 := fun h => hi (Fin.ext h)
      simp [bosonGroundMat, hne]
    · intro h; exact absurd (Finset.mem_univ _) h

/-- Every Stiefel matrix `Xᴴ X = 1` obeys exact Fermi–Dirac occupation bounds
`0 ≤ w_i(X) ≤ 1` and total particle number `∑_i w_i(X) = N`. -/
lemma stiefel_weight_bounds {M N : ℕ} {X : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) :
    (∀ i : Fin M, 0 ≤ eigWeight X i ∧ eigWeight X i ≤ 1) ∧
    ∑ i : Fin M, eigWeight X i = (N : ℝ) := by
  constructor
  · intro i
    refine ⟨Finset.sum_nonneg fun a _ => Complex.normSq_nonneg _, ?_⟩
    let Q : Matrix (Fin M) (Fin M) ℂ := 1 - stiefelProj X
    have hQh : Qᴴ = Q := by
      dsimp [Q]; rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, stiefelProj_hermitian]
    have hQidem : Qᴴ * Q = Q := by
      rw [hQh]
      dsimp [Q]
      rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.one_mul,
        Matrix.mul_one, stiefelProj_idempotent hX]
      abel
    have hdiag_nonneg : 0 ≤ (Q i i).re := by
      have h1 : (Q i i).re = ((Qᴴ * Q) i i).re := by rw [hQidem]
      rw [h1]
      simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.re_sum]
      refine Finset.sum_nonneg fun j _ => ?_
      have hns : (star (Q j i) * Q j i).re = Complex.normSq (Q j i) := by
        simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
      rw [hns]
      exact Complex.normSq_nonneg _
    have hQii : (Q i i).re = 1 - eigWeight X i := by
      dsimp [Q, stiefelProj, eigWeight]
      simp only [Matrix.one_apply_eq, Matrix.mul_apply, Matrix.conjTranspose_apply,
        Complex.one_re, Complex.re_sum]
      congr 1
      refine Finset.sum_congr rfl fun a _ => ?_
      simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
    linarith
  · unfold eigWeight
    rw [Finset.sum_comm]
    have hcol : ∀ a : Fin N, ∑ i : Fin M, Complex.normSq (X i a) = 1 := by
      intro a
      have haa := congrArg (fun A => (A a a).re) hX
      simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq,
        Complex.one_re, Complex.re_sum] at haa
      rw [← haa]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
    simp [hcol]

lemma sum_fin_lt_eq_stiefelMin {M N : ℕ} (hNM : N ≤ M) (f : Fin M → ℝ) :
    ∑ i : Fin M, (if i.1 < N then f i else 0) =
      ∑ k : Fin N, f ⟨k.1, lt_of_lt_of_le k.2 hNM⟩ := by
  rw [← Finset.sum_filter]
  symm
  refine Finset.sum_bij (fun (k : Fin N) _ => (⟨k.1, lt_of_lt_of_le k.2 hNM⟩ : Fin M))
    (fun k _ => Finset.mem_filter.mpr ⟨Finset.mem_univ _, k.2⟩)
    (fun k₁ _ k₂ _ h => Fin.ext (by simpa using congrArg Fin.val h))
    (fun i hi => ⟨⟨i.1, (Finset.mem_filter.mp hi).2⟩, Finset.mem_univ _, Fin.ext rfl⟩)
    (fun _ _ => rfl)

/-- **Elementary Ky Fan / Stiefel Pauli Lower Bound & Exact Attainability:**
for any `1 ≤ N ≤ M`, sorted `lam : Fin M → ℝ`, and ANY `X ∈ St(N, M)` (`Xᴴ X = 1`):
`∑_{k < N} lam k ≤ eigEnergy lam X`, attained by `stiefelGroundMat M N hNM`. -/
theorem stiefel_ky_fan_lower_bound {M N : ℕ} (hN : 0 < N) (hNM : N ≤ M)
    (lam : Fin M → ℝ) (hmono : Monotone lam) :
    (∀ X : Matrix (Fin M) (Fin N) ℂ, Xᴴ * X = 1 →
      stiefelMinEnergy lam N hNM ≤ eigEnergy lam X) ∧
    (stiefelGroundMat M N hNM)ᴴ * stiefelGroundMat M N hNM = 1 ∧
    eigEnergy lam (stiefelGroundMat M N hNM) = stiefelMinEnergy lam N hNM := by
  refine ⟨?_, ?_, ?_⟩
  · intro X hX
    obtain ⟨hw, hsumw⟩ := stiefel_weight_bounds hX
    let idxF : Fin M := ⟨N - 1, lt_of_lt_of_le (Nat.sub_lt hN zero_lt_one) hNM⟩
    let μ : ℝ := lam idxF
    have hshift : eigEnergy lam X - (N : ℝ) * μ =
        ∑ i : Fin M, (lam i - μ) * eigWeight X i := by
      unfold eigEnergy eigWeight
      have h1 : (N : ℝ) * μ = ∑ i : Fin M, μ * eigWeight X i := by
        rw [← Finset.mul_sum, hsumw]; ring
      rw [h1, ← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_; unfold eigWeight; ring
    have hlow : ∑ i : Fin M, (if i.1 < N then lam i - μ else 0) ≤
        ∑ i : Fin M, (lam i - μ) * eigWeight X i := by
      refine Finset.sum_le_sum fun i _ => ?_
      by_cases hi : i.1 < N
      · rw [if_pos hi]
        have hle : i ≤ idxF := Nat.le_sub_one_of_lt hi
        have hdiff : lam i - μ ≤ 0 := sub_nonpos.mpr (hmono hle)
        nlinarith [(hw i).2]
      · rw [if_neg hi]
        have hge : idxF ≤ i := by
          change N - 1 ≤ i.1
          omega
        have hdiff : 0 ≤ lam i - μ := sub_nonneg.mpr (hmono hge)
        exact mul_nonneg hdiff (hw i).1
    have hmin_eq : ∑ i : Fin M, (if i.1 < N then lam i - μ else 0) =
        stiefelMinEnergy lam N hNM - (N : ℝ) * μ := by
      rw [sum_fin_lt_eq_stiefelMin hNM (fun i => lam i - μ)]
      unfold stiefelMinEnergy
      rw [Finset.sum_sub_distrib]; simp
    linarith
  · ext a b
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, stiefelGroundMat, Matrix.one_apply]
    by_cases hab : a = b
    · subst hab
      rw [Finset.sum_eq_single ⟨a.1, lt_of_lt_of_le a.2 hNM⟩]
      · simp
      · intro i _ hi
        have hne : i.1 ≠ a.1 := fun h => hi (Fin.ext h)
        simp [hne]
      · intro h; exact absurd (Finset.mem_univ _) h
    · simp only [if_neg hab]
      refine Finset.sum_eq_zero fun i _ => ?_
      by_cases hia : i.1 = a.1
      · have hib : i.1 ≠ b.1 := fun h => hab (Fin.ext (hia.symm.trans h))
        rw [if_pos hia, if_neg hib, mul_zero]
      · rw [if_neg hia, star_zero, zero_mul]
  · unfold eigEnergy stiefelMinEnergy
    have hterm : ∀ i : Fin M,
        lam i * (∑ a : Fin N, Complex.normSq (stiefelGroundMat M N hNM i a)) =
          if i.1 < N then lam i else 0 := by
      intro i
      by_cases hi : i.1 < N
      · rw [if_pos hi]
        have h1 : ∑ a : Fin N, Complex.normSq (stiefelGroundMat M N hNM i a) = 1 := by
          rw [Finset.sum_eq_single ⟨i.1, hi⟩]
          · simp [stiefelGroundMat]
          · intro a _ ha
            have hne : i.1 ≠ a.1 := fun h => ha (Fin.ext h.symm)
            simp [stiefelGroundMat, hne]
          · intro h; exact absurd (Finset.mem_univ _) h
        rw [h1, mul_one]
      · rw [if_neg hi]
        have h0 : ∑ a : Fin N, Complex.normSq (stiefelGroundMat M N hNM i a) = 0 := by
          refine Finset.sum_eq_zero fun a _ => ?_
          have hne : i.1 ≠ a.1 := by omega
          simp [stiefelGroundMat, hne]
        rw [h0, mul_zero]
    simp_rw [hterm]
    exact sum_fin_lt_eq_stiefelMin hNM lam

/-- **Strict Bosonic–Stiefel Separation & Fixed-Hamiltonian Chemical-Potential Shell Cliff:**
if the ground shell has degeneracy `d₀` (`lam 0 = ... = lam (d₀ - 1) < lam d₀`), then:
1. For EVERY `N > d₀`, `N * lam 0 < stiefelMinEnergy lam N hNM`;
2. The fixed-Hamiltonian chemical-potential step jumps strictly by `lam d₀ - lam 0 > 0`
   at `N = d₀ + 1`, whereas the bosonic marginal energy has ZERO jump (`lam 0 - lam 0 = 0`). -/
theorem stiefel_strict_separation_and_fixed_H_cliff {M d₀ : ℕ}
    (hd₀ : 0 < d₀) (hdM : d₀ < M)
    (lam : Fin M → ℝ) (hmono : Monotone lam)
    (hdeg : ∀ k : Fin M, k.1 < d₀ → lam k = lam ⟨0, lt_trans hd₀ hdM⟩)
    (hgap : lam ⟨0, lt_trans hd₀ hdM⟩ < lam ⟨d₀, hdM⟩) :
    (∀ N : ℕ, d₀ < N → ∀ hNM : N ≤ M,
      (N : ℝ) * lam ⟨0, lt_trans hd₀ hdM⟩ < stiefelMinEnergy lam N hNM) ∧
    ((stiefelMinEnergy lam (d₀ + 1) hdM - stiefelMinEnergy lam d₀ (le_of_lt hdM)) -
      (stiefelMinEnergy lam d₀ (le_of_lt hdM) -
        stiefelMinEnergy lam (d₀ - 1) (Nat.le_trans (Nat.sub_le d₀ 1) (le_of_lt hdM))) =
        lam ⟨d₀, hdM⟩ - lam ⟨0, lt_trans hd₀ hdM⟩) := by
  have hM0 : 0 < M := lt_trans hd₀ hdM
  constructor
  · intro N hN hNM
    unfold stiefelMinEnergy
    have hbase : (N : ℝ) * lam ⟨0, hM0⟩ = ∑ _k : Fin N, lam ⟨0, hM0⟩ := by simp
    rw [hbase]
    refine Finset.sum_lt_sum (fun k _ => hmono (Nat.zero_le k.1)) ?_
    exact ⟨⟨d₀, hN⟩, Finset.mem_univ _, hgap⟩
  · have hsucc : ∀ K : ℕ, ∀ hK : K + 1 ≤ M,
        stiefelMinEnergy lam (K + 1) hK - stiefelMinEnergy lam K (Nat.le_of_succ_le hK) =
          lam ⟨K, hK⟩ := by
      intro K hK
      unfold stiefelMinEnergy
      rw [Fin.sum_univ_castSucc]
      simp only [Fin.val_castSucc, Fin.val_last, add_sub_cancel_left]
    have h1 := hsucc d₀ hdM
    have h2 : stiefelMinEnergy lam d₀ (le_of_lt hdM) -
        stiefelMinEnergy lam (d₀ - 1) (Nat.le_trans (Nat.sub_le d₀ 1) (le_of_lt hdM)) =
          lam ⟨d₀ - 1, lt_of_le_of_lt (Nat.sub_le d₀ 1) hdM⟩ := by
      cases d₀ with
      | zero => exact absurd hd₀ (lt_irrefl 0)
      | succ k =>
        simpa using hsucc k (le_of_lt hdM)
    rw [h1, h2, hdeg ⟨d₀ - 1, lt_of_le_of_lt (Nat.sub_le d₀ 1) hdM⟩ (Nat.sub_lt hd₀ zero_lt_one)]

/-- Exact `SO(4)` spin-orbital representation-counting shell capacity `2 ∑_{l < n} (2l + 1) = 2n²`. -/
def so4ShellCap (n : ℕ) : ℕ :=
  2 * ∑ l ∈ Finset.range n, (2 * l + 1)

/-- Cumulative unscreened `SO(4)` shell closures `∑_{k < n} 2(k + 1)²`. -/
def so4CumulativeClosure (n : ℕ) : ℕ :=
  ∑ k ∈ Finset.range n, so4ShellCap (k + 1)

/-- Exact representation-counting identity `so4ShellCap n = 2 * n²`. -/
theorem so4ShellCap_eq (n : ℕ) : so4ShellCap n = 2 * n ^ 2 := by
  unfold so4ShellCap
  suffices h : ∑ l ∈ Finset.range n, (2 * l + 1) = n ^ 2 by rw [h]
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring

/-- Exact closed-form cumulative `SO(4)` shell closures `3 * ∑_{k=1}^n 2k² = n(n+1)(2n+1)`. -/
theorem so4CumulativeClosure_mul_three (n : ℕ) :
    3 * so4CumulativeClosure n = n * (n + 1) * (2 * n + 1) := by
  unfold so4CumulativeClosure
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, mul_add, ih, so4ShellCap_eq]
    ring

/-- Explicit arithmetic witnesses: unscreened `SO(4)` closures are `(2, 10, 28, 60, 110)` —
explicitly missing Argon `18` (`28 ≠ 18`) — whereas screened Madelung period lengths
`(2, 8, 8, 18, 18, 32, 32)` produce cumulative noble-gas closures `(2, 10, 18, 36, 54, 86, 118)`. -/
theorem so4_vs_madelung_closure_arithmetic :
    (so4ShellCap 1 = 2 ∧ so4ShellCap 2 = 8 ∧ so4ShellCap 3 = 18 ∧ so4ShellCap 4 = 32) ∧
    (so4CumulativeClosure 1 = 2 ∧ so4CumulativeClosure 2 = 10 ∧
     so4CumulativeClosure 3 = 28 ∧ so4CumulativeClosure 4 = 60 ∧
     so4CumulativeClosure 5 = 110 ∧ so4CumulativeClosure 3 ≠ 18) ∧
    ([2, 8, 8, 18, 18, 32, 32].scanl (· + ·) 0 = [0, 2, 10, 18, 36, 54, 86, 118]) := by
  refine ⟨?_, ?_, ?_⟩
  · simp [so4ShellCap_eq]
  · refine ⟨by decide, by decide, by decide, by decide, by decide, by decide⟩
  · decide

/-- **HEADLINE PART 2 (`.mathematics`) — ELEMENTARY KY FAN BOSONIC-VS-STIEFEL PAULI SEPARATION &
`SO(4)` VS. MADELUNG REPRESENTATION-COUNTING LAW:** -/
theorem bosonic_collapse_vs_stiefel_pauli_and_shell_counting_law :
    (∀ {M N : ℕ} (hM : 0 < M) (lam : Fin M → ℝ), Monotone lam →
      (∀ X : Matrix (Fin M) (Fin N) ℂ,
        (∀ a : Fin N, ∑ i : Fin M, Complex.normSq (X i a) = 1) →
        (N : ℝ) * lam ⟨0, hM⟩ ≤ eigEnergy lam X) ∧
      eigEnergy lam (bosonGroundMat M N hM) = (N : ℝ) * lam ⟨0, hM⟩) ∧
    (∀ {M N : ℕ}, 0 < N → ∀ (hNM : N ≤ M) (lam : Fin M → ℝ), Monotone lam →
      (∀ X : Matrix (Fin M) (Fin N) ℂ, Xᴴ * X = 1 →
        stiefelMinEnergy lam N hNM ≤ eigEnergy lam X) ∧
      (stiefelGroundMat M N hNM)ᴴ * stiefelGroundMat M N hNM = 1 ∧
      eigEnergy lam (stiefelGroundMat M N hNM) = stiefelMinEnergy lam N hNM) ∧
    (∀ {M d₀ : ℕ} (hd₀ : 0 < d₀) (hdM : d₀ < M) (lam : Fin M → ℝ), Monotone lam →
      (∀ k : Fin M, k.1 < d₀ → lam k = lam ⟨0, lt_trans hd₀ hdM⟩) →
      lam ⟨0, lt_trans hd₀ hdM⟩ < lam ⟨d₀, hdM⟩ →
      (∀ N : ℕ, d₀ < N → ∀ hNM : N ≤ M,
        (N : ℝ) * lam ⟨0, lt_trans hd₀ hdM⟩ < stiefelMinEnergy lam N hNM) ∧
      ((stiefelMinEnergy lam (d₀ + 1) hdM - stiefelMinEnergy lam d₀ (le_of_lt hdM)) -
        (stiefelMinEnergy lam d₀ (le_of_lt hdM) -
          stiefelMinEnergy lam (d₀ - 1) (Nat.le_trans (Nat.sub_le d₀ 1) (le_of_lt hdM))) =
          lam ⟨d₀, hdM⟩ - lam ⟨0, lt_trans hd₀ hdM⟩)) ∧
    (∀ n : ℕ, so4ShellCap n = 2 * n ^ 2 ∧
      3 * so4CumulativeClosure n = n * (n + 1) * (2 * n + 1)) ∧
    (so4CumulativeClosure 3 = 28 ∧ so4CumulativeClosure 3 ≠ 18 ∧
      [2, 8, 8, 18, 18, 32, 32].scanl (· + ·) 0 = [0, 2, 10, 18, 36, 54, 86, 118]) := by
  refine ⟨fun hM lam hm => ⟨(bosonic_collapse_lower_bound hM lam hm).1,
      (bosonic_collapse_lower_bound hM lam hm).2.2⟩,
    fun hN hNM lam hm => stiefel_ky_fan_lower_bound hN hNM lam hm,
    fun hd₀ hdM lam hm hdeg hgap => stiefel_strict_separation_and_fixed_H_cliff hd₀ hdM lam hm hdeg hgap,
    fun n => ⟨so4ShellCap_eq n, so4CumulativeClosure_mul_three n⟩,
    so4_vs_madelung_closure_arithmetic.2.1.2.2.1,
    so4_vs_madelung_closure_arithmetic.2.1.2.2.2.2.2,
    so4_vs_madelung_closure_arithmetic.2.2⟩

end BosonicVsStiefelPauliAndShellCounting

/-! ##########################################################################################
    PART 3 — COMPLETE-MULTIPLET ISOTROPY, O(4) HADAMARD sp³ QUARTET, TIME-REVERSAL IMBALANCE
             & EXACT MODULE 92 INTERVAL CLOSED-SHELL VS. OPEN-VALENCE DICHOTOMY
    ########################################################################################## -/

section IsotropyTetrahedralQuartetAndCLRDichotomy

/-- Complete `p`-multiplet `O(3)` density isotropy: for EVERY orthogonal rotation `R ∈ O(3)`
(`Rᵀ * R = 1`) and EVERY vector `v : Fin 3 → ℝ`, the total `p`-shell density `∑_m (R v)_m²` is
strictly invariant (`= ∑_m v_m²`, zero assumed addition theorem). -/
theorem p_multiplet_O3_density_isotropy (R : Matrix (Fin 3) (Fin 3) ℝ)
    (hR : Rᵀ * R = 1) (v : Fin 3 → ℝ) :
    ∑ m : Fin 3, (R.mulVec v m) ^ 2 = ∑ m : Fin 3, (v m) ^ 2 := by
  have h1 : ∑ m : Fin 3, (R.mulVec v m) ^ 2 = dotProduct (R.mulVec v) (R.mulVec v) := by
    simp [dotProduct, sq]
  have h2 : ∑ m : Fin 3, (v m) ^ 2 = dotProduct v v := by
    simp [dotProduct, sq]
  rw [h1, h2]
  calc dotProduct (R.mulVec v) (R.mulVec v)
      = dotProduct ((R.mulVec v) ᵥ* R) v := Matrix.dotProduct_mulVec _ _ _
    _ = dotProduct (Rᵀ.mulVec (R.mulVec v)) v := by rw [Matrix.mulVec_transpose]
    _ = dotProduct ((Rᵀ * R).mulVec v) v := by rw [Matrix.mulVec_mulVec]
    _ = dotProduct v v := by rw [hR, Matrix.one_mulVec]

/-- Normalized `4 × 4` real Hadamard matrix transforming `{s, p_x, p_y, p_z}` into the four
tetrahedral `sp³` valence hybrids. -/
def hadamardSp3Real : Matrix (Fin 4) (Fin 4) ℝ :=
  ![![ 1 / 2,  1 / 2,  1 / 2,  1 / 2],
    ![ 1 / 2,  1 / 2, -1 / 2, -1 / 2],
    ![ 1 / 2, -1 / 2,  1 / 2, -1 / 2],
    ![ 1 / 2, -1 / 2, -1 / 2,  1 / 2]]

/-- Complex embedding of `hadamardSp3Real` in `U(4)`. -/
def hadamardSp3Complex : Matrix (Fin 4) (Fin 4) ℂ :=
  hadamardSp3Real.map Complex.ofReal

/-- The four normalized tetrahedral unit axes `u_a ∈ S²` carried by the `p`-components of
`hadamardSp3Real`: `(±1, ±1, ±1) / √3` with even number of minus signs. -/
def sp3Axis (a : Fin 4) : Fin 3 → ℝ :=
  match a with
  | ⟨0, _⟩ => ![ 1 / Real.sqrt 3,  1 / Real.sqrt 3,  1 / Real.sqrt 3]
  | ⟨1, _⟩ => ![ 1 / Real.sqrt 3, -1 / Real.sqrt 3, -1 / Real.sqrt 3]
  | ⟨2, _⟩ => ![-1 / Real.sqrt 3,  1 / Real.sqrt 3, -1 / Real.sqrt 3]
  | ⟨3, _⟩ => ![-1 / Real.sqrt 3, -1 / Real.sqrt 3,  1 / Real.sqrt 3]

/-- Exact `O(4)` / `U(4)` orthogonality of `hadamardSp3`, invariance of ANY 4-state valence-quartet
projector `P_val = X_val X_valᴴ`, unit norms `‖u_a‖² = 1`, exact tetrahedral cosine
`u_a · u_b = -1/3` (`a ≠ b`, `109.4712°`), and zero dipole sum `∑ u_a = 0`.
(Explicit scope: preserves the 4-state `{s, p_x, p_y, p_z}` valence-quartet projector; isolated
neutral Carbon's ground state `1s² 2s² 2p²` has only 2 occupied `2p` electrons.) -/
theorem sp3_hadamard_quartet_invariance_and_tetrahedral_geometry :
    hadamardSp3Realᵀ * hadamardSp3Real = 1 ∧
    hadamardSp3Real * hadamardSp3Realᵀ = 1 ∧
    hadamardSp3Complex * hadamardSp3Complexᴴ = 1 ∧
    (∀ {M : ℕ} (X_val : Matrix (Fin M) (Fin 4) ℂ),
      stiefelProj (X_val * hadamardSp3Complex) = stiefelProj X_val) ∧
    (∀ a : Fin 4, dotProduct (sp3Axis a) (sp3Axis a) = 1) ∧
    (∀ a b : Fin 4, a ≠ b → dotProduct (sp3Axis a) (sp3Axis b) = -(1 / 3 : ℝ)) ∧
    (∀ k : Fin 3, ∑ a : Fin 4, sp3Axis a k = 0) := by
  have hRT : hadamardSp3Realᵀ * hadamardSp3Real = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      (simp [hadamardSp3Real, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_four]; norm_num)
  have hTR : hadamardSp3Real * hadamardSp3Realᵀ = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      (simp [hadamardSp3Real, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_four]; norm_num)
  have hUC : hadamardSp3Complex * hadamardSp3Complexᴴ = 1 := by
    ext i j
    have hreal := congrArg (fun A => (A i j : ℂ)) hTR
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply, Complex.ofReal_sum,
      Complex.ofReal_mul] at hreal
    simp only [hadamardSp3Complex, Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.map_apply,
      Complex.star_def, Complex.conj_ofReal, Matrix.one_apply]
    convert hreal using 1
    split_ifs <;> simp
  have hsq3 : Real.sqrt 3 * Real.sqrt 3 = 3 := Real.mul_self_sqrt (by norm_num)
  refine ⟨hRT, hTR, hUC, fun X => stiefelProj_unitary_invariant X hadamardSp3Complex hUC, ?_, ?_, ?_⟩
  · intro a
    fin_cases a <;>
      (simp [sp3Axis, dotProduct, Fin.sum_univ_three]; field_simp [Real.sqrt_ne_zero'.mpr (by norm_num : (0 : ℝ) < 3)]; nlinarith [hsq3])
  · intro a b hab
    fin_cases a <;> fin_cases b <;>
      first
      | exact absurd rfl hab
      | (simp [sp3Axis, dotProduct, Fin.sum_univ_three];
         field_simp [Real.sqrt_ne_zero'.mpr (by norm_num : (0 : ℝ) < 3)];
         nlinarith [hsq3])
  · intro k
    fin_cases k <;> (simp [sp3Axis, Fin.sum_univ_four]; ring)

/-- Gauge-invariant time-reversal spin-imbalance observable (Astra `P0-E` spin-channel metric):
`c_Θ(N, P, P_TR) = ‖P - P_TR‖_F² / (2 N)`. -/
def timeReversalImbalance {M : ℕ} (N : ℕ) (P P_TR : Matrix (Fin M) (Fin M) ℂ) : ℝ :=
  frobNormSq (P - P_TR) / (2 * (N : ℝ))

/-- Exact bounds and identity for `timeReversalImbalance` on any pair of rank-`N` Hermitian
projectors `P, P_TR` (`Pᴴ = P, P² = P, Re Tr(P) = N`, `P_TRᴴ = P_TR, P_TR² = P_TR, Re Tr(P_TR) = N`):
1. `c_Θ = 1 - Re Tr(Pᴴ P_TR) / N`;
2. `0 ≤ c_Θ ≤ 1`;
3. `c_Θ = 0 ↔ P = P_TR` (vanishes iff the occupied subspace is time-reversal invariant). -/
theorem timeReversalImbalance_bounds {M N : ℕ} (hN : 0 < N)
    {P P_TR : Matrix (Fin M) (Fin M) ℂ}
    (hPh : Pᴴ = P) (hP2 : P * P = P) (hPtr : (P.trace).re = (N : ℝ))
    (hTh : P_TRᴴ = P_TR) (hT2 : P_TR * P_TR = P_TR) (hTtr : (P_TR.trace).re = (N : ℝ)) :
    timeReversalImbalance N P P_TR = 1 - realFrob P P_TR / (N : ℝ) ∧
    0 ≤ timeReversalImbalance N P P_TR ∧
    timeReversalImbalance N P P_TR ≤ 1 ∧
    (timeReversalImbalance N P P_TR = 0 ↔ P = P_TR) := by
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hPnorm : frobNormSq P = (N : ℝ) := by
    unfold frobNormSq
    rw [realFrob_eq_trace_re, hPh, hP2, hPtr]
  have hTnorm : frobNormSq P_TR = (N : ℝ) := by
    unfold frobNormSq
    rw [realFrob_eq_trace_re, hTh, hT2, hTtr]
  have hexp : frobNormSq (P - P_TR) = 2 * (N : ℝ) - 2 * realFrob P P_TR := by
    unfold frobNormSq
    rw [realFrob_sub_left, realFrob_sub_right, realFrob_sub_right, realFrob_comm P_TR P]
    change frobNormSq P - realFrob P P_TR - (realFrob P P_TR - frobNormSq P_TR) = _
    linarith [hPnorm, hTnorm]
  have hid : timeReversalImbalance N P P_TR = 1 - realFrob P P_TR / (N : ℝ) := by
    unfold timeReversalImbalance
    rw [hexp]
    field_simp [hNpos.ne']
  have hge0 : 0 ≤ timeReversalImbalance N P P_TR := by
    unfold timeReversalImbalance
    exact div_nonneg (frobNormSq_nonneg _) (by positivity)
  have hcross_nn : 0 ≤ realFrob P P_TR := by
    have h1 : realFrob P P_TR = frobNormSq (P * P_TR) := by
      unfold frobNormSq
      rw [realFrob_eq_trace_re, realFrob_eq_trace_re, Matrix.conjTranspose_mul, hPh, hTh]
      have hcyc : ((P_TR * P * (P * P_TR)).trace) = ((P * P_TR).trace) := by
        calc (P_TR * P * (P * P_TR)).trace
            = (P_TR * (P * P) * P_TR).trace := by simp [Matrix.mul_assoc]
          _ = (P_TR * P * P_TR).trace := by rw [hP2]
          _ = (P_TR * (P_TR * P)).trace := by rw [Matrix.trace_mul_comm]
          _ = ((P_TR * P_TR) * P).trace := by simp [Matrix.mul_assoc]
          _ = (P_TR * P).trace := by rw [hT2]
          _ = (P * P_TR).trace := by rw [Matrix.trace_mul_comm]
      rw [hcyc]
    rw [h1]
    exact frobNormSq_nonneg _
  have hle1 : timeReversalImbalance N P P_TR ≤ 1 := by
    rw [hid]
    have : 0 ≤ realFrob P P_TR / (N : ℝ) := div_nonneg hcross_nn hNpos.le
    linarith
  have hiff : timeReversalImbalance N P P_TR = 0 ↔ P = P_TR := by
    unfold timeReversalImbalance
    rw [div_eq_zero_iff]
    constructor
    · intro h
      have hfn : frobNormSq (P - P_TR) = 0 := h.resolve_right (by positivity)
      exact sub_eq_zero.mp ((frobNormSq_eq_zero_iff _).mp hfn)
    · rintro rfl
      left; simp [frobNormSq_eq_zero_iff]
  exact ⟨hid, hge0, hle1, hiff⟩

/-- **Exact Module 92 Interval Closed-Shell vs. Open-Valence Living `CliffordCLR` Dichotomy:**
composes Module 92's `closed_shell_exponential_decoupling_u1_su2` AND
`alignedCliffordCLR_{U1,SU2}_existsUnique_iff` directly over alignment intervals strictly
separated from the critical line `c * rEff = 4`:
1. If `[c_lo, c_hi] ⊂ [0, 4/rEff)` (`0 ≤ c_lo ≤ c_hi`, `c_hi * rEff < 4`), then EVERY
   `c ∈ [c_lo, c_hi]` obeys exponential self-severing `K(T) ≤ K(0) * exp(-γ_hi * T)` (and
   forward-Euler geometric decay) with uniform positive worst-case rate
   `γ_hi = subcriticalDecayRate η rEff c_hi > 0`, strictly below the Frozen baseline `K(0)`.
2. If `[c_lo, c_hi] ⊂ (4/rEff, ∞)` (`4 < c_lo * rEff`, `c_lo ≤ c_hi`), then EVERY
   `c ∈ [c_lo, c_hi]` admits a **unique strictly positive supercritical living equilibrium**
   `K_* > 0` for BOTH `U(1)` and `SU(2)` (leaving `c * rEff = 4` explicitly separated). -/
theorem module92_interval_closed_vs_open_clr_dichotomy
    {η rEff : ℝ} (hη : 0 < η) (hr : 0 < rEff) :
    (∀ {c_lo c_hi : ℝ}, 0 ≤ c_lo → c_lo ≤ c_hi → c_hi * rEff < 4 →
      let γ_hi := subcriticalDecayRate η rEff c_hi
      0 < γ_hi ∧
      ∀ c ∈ Set.Icc c_lo c_hi,
        (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
          (∀ t ∈ Set.Icc 0 T, 0 < K t) →
          (∀ t ∈ Set.Icc 0 T,
            HasDerivAt K (alignedCliffordCLR_U1 η rEff c (K t)) t ∨
            HasDerivAt K (alignedCliffordCLR_SU2 η rEff c (K t)) t) →
          K T ≤ K 0 * Real.exp (-γ_hi * T) ∧ (0 < T → K T < K 0)) ∧
        (∀ (dt : ℝ) (Kseq : ℕ → ℝ), 0 < dt → dt * (2 * η / rEff) < 1 →
          0 < Kseq 0 →
          (∀ n, Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_U1 η rEff c (Kseq n) ∨
                Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_SU2 η rEff c (Kseq n)) →
          ∀ n : ℕ, 0 < Kseq n ∧ Kseq n ≤ (1 - dt * γ_hi) ^ n * Kseq 0 ∧
            (0 < 1 - dt * γ_hi ∧ 1 - dt * γ_hi < 1))) ∧
    (∀ {c_lo c_hi : ℝ}, 4 < c_lo * rEff → c_lo ≤ c_hi →
      ∀ c ∈ Set.Icc c_lo c_hi,
        (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 η rEff c K_U1 = 0) ∧
        (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 η rEff c K_SU2 = 0)) := by
  constructor
  · intro c_lo c_hi hc_lo hle hsub γ_hi
    have hc_hi0 : 0 ≤ c_hi := le_trans hc_lo hle
    have hγ_hi : 0 < γ_hi :=
      (closed_shell_exponential_decoupling_u1_su2 hη hr hc_hi0 hsub).1
    refine ⟨hγ_hi, fun c hc => ?_⟩
    have hc0 : 0 ≤ c := le_trans hc_lo hc.1
    have hcsub : c * rEff < 4 := lt_of_le_of_lt (mul_le_mul_of_nonneg_right hc.2 hr.le) hsub
    have hγ_mono : γ_hi ≤ subcriticalDecayRate η rEff c := by
      dsimp [γ_hi, subcriticalDecayRate]
      have : 2 / rEff - c_hi / 2 ≤ 2 / rEff - c / 2 := by linarith [hc.2]
      exact mul_le_mul_of_nonneg_left this hη.le
    obtain ⟨_, hcont, hdisc⟩ := closed_shell_exponential_decoupling_u1_su2 hη hr hc0 hcsub
    constructor
    · intro K T hT hKpos hKode
      obtain ⟨hKT, hKlt⟩ := hcont K T hT hKpos hKode
      have hK0 : 0 < K 0 := hKpos 0 ⟨le_rfl, hT⟩
      have hexp : Real.exp (-(subcriticalDecayRate η rEff c) * T) ≤ Real.exp (-γ_hi * T) :=
        Real.exp_le_exp.mpr (by nlinarith)
      exact ⟨le_trans hKT (mul_le_mul_of_nonneg_left hexp hK0.le), hKlt⟩
    · intro dt Kseq hdt hdt_stab hK0 hrec n
      obtain ⟨hKn, hKpow, hfac0, hfac1⟩ := hdisc dt Kseq hdt hdt_stab hK0 hrec n
      have h1 : 1 - dt * subcriticalDecayRate η rEff c ≤ 1 - dt * γ_hi := by nlinarith
      have hfac_hi_lt : 1 - dt * γ_hi < 1 := by nlinarith
      have hfac_hi_pos : 0 < 1 - dt * γ_hi := lt_of_lt_of_le hfac0 h1
      have hpow_le : (1 - dt * subcriticalDecayRate η rEff c) ^ n ≤ (1 - dt * γ_hi) ^ n :=
        pow_le_pow_left₀ hfac0.le h1 n
      exact ⟨hKn, le_trans hKpow (mul_le_mul_of_nonneg_right hpow_le hK0.le),
        hfac_hi_pos, hfac_hi_lt⟩
  · intro c_lo c_hi hsuper hle c hc
    have hc_super : 4 < c * rEff :=
      lt_of_lt_of_le hsuper (mul_le_mul_of_nonneg_right hc.1 hr.le)
    have hc_pos : 0 < c := by
      by_contra hle0
      push Not at hle0
      have : c * rEff ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hle0 hr.le
      linarith
    exact ⟨(alignedCliffordCLR_U1_existsUnique_iff hη hr hc_pos).mpr hc_super,
           (alignedCliffordCLR_SU2_existsUnique_iff hη hr hc_pos).mpr hc_super⟩

/-- **HEADLINE PART 3 (`.mathematics`) — `O(3)` MULTIPLET ISOTROPY, `O(4)` HADAMARD `sp³`
QUARTET, TIME-REVERSAL IMBALANCE & MODULE 92 INTERVAL CLOSED-SHELL VS. OPEN-VALENCE DICHOTOMY:** -/
theorem isotropy_sp3_quartet_time_reversal_and_clr_dichotomy_law :
    (∀ (R : Matrix (Fin 3) (Fin 3) ℝ), Rᵀ * R = 1 → ∀ v : Fin 3 → ℝ,
      ∑ m : Fin 3, (R.mulVec v m) ^ 2 = ∑ m : Fin 3, (v m) ^ 2) ∧
    (hadamardSp3Complex * hadamardSp3Complexᴴ = 1 ∧
      (∀ {M : ℕ} (X_val : Matrix (Fin M) (Fin 4) ℂ),
        stiefelProj (X_val * hadamardSp3Complex) = stiefelProj X_val) ∧
      (∀ a : Fin 4, dotProduct (sp3Axis a) (sp3Axis a) = 1) ∧
      (∀ a b : Fin 4, a ≠ b → dotProduct (sp3Axis a) (sp3Axis b) = -(1 / 3 : ℝ)) ∧
      (∀ k : Fin 3, ∑ a : Fin 4, sp3Axis a k = 0)) ∧
    (∀ {M N : ℕ}, 0 < N → ∀ {P P_TR : Matrix (Fin M) (Fin M) ℂ},
      Pᴴ = P → P * P = P → (P.trace).re = (N : ℝ) →
      P_TRᴴ = P_TR → P_TR * P_TR = P_TR → (P_TR.trace).re = (N : ℝ) →
      timeReversalImbalance N P P_TR = 1 - realFrob P P_TR / (N : ℝ) ∧
      0 ≤ timeReversalImbalance N P P_TR ∧
      timeReversalImbalance N P P_TR ≤ 1 ∧
      (timeReversalImbalance N P P_TR = 0 ↔ P = P_TR)) ∧
    (∀ {η rEff : ℝ}, 0 < η → 0 < rEff →
      (∀ {c_lo c_hi : ℝ}, 0 ≤ c_lo → c_lo ≤ c_hi → c_hi * rEff < 4 →
        let γ_hi := subcriticalDecayRate η rEff c_hi
        0 < γ_hi ∧
        ∀ c ∈ Set.Icc c_lo c_hi,
          (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
            (∀ t ∈ Set.Icc 0 T, 0 < K t) →
            (∀ t ∈ Set.Icc 0 T,
              HasDerivAt K (alignedCliffordCLR_U1 η rEff c (K t)) t ∨
              HasDerivAt K (alignedCliffordCLR_SU2 η rEff c (K t)) t) →
            K T ≤ K 0 * Real.exp (-γ_hi * T) ∧ (0 < T → K T < K 0)) ∧
          (∀ (dt : ℝ) (Kseq : ℕ → ℝ), 0 < dt → dt * (2 * η / rEff) < 1 →
            0 < Kseq 0 →
            (∀ n, Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_U1 η rEff c (Kseq n) ∨
                  Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_SU2 η rEff c (Kseq n)) →
            ∀ n : ℕ, 0 < Kseq n ∧ Kseq n ≤ (1 - dt * γ_hi) ^ n * Kseq 0 ∧
              (0 < 1 - dt * γ_hi ∧ 1 - dt * γ_hi < 1))) ∧
      (∀ {c_lo c_hi : ℝ}, 4 < c_lo * rEff → c_lo ≤ c_hi →
        ∀ c ∈ Set.Icc c_lo c_hi,
          (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 η rEff c K_U1 = 0) ∧
          (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 η rEff c K_SU2 = 0))) := by
  obtain ⟨_, _, hUC, hproj, hunit, hcos, hdip⟩ := sp3_hadamard_quartet_invariance_and_tetrahedral_geometry
  exact ⟨p_multiplet_O3_density_isotropy, ⟨hUC, hproj, hunit, hcos, hdip⟩,
    fun {_ _} hN {_ _} hPh hP2 hPtr hTh hT2 hTtr =>
      timeReversalImbalance_bounds hN hPh hP2 hPtr hTh hT2 hTtr,
    fun {_ _} hη hr => module92_interval_closed_vs_open_clr_dichotomy hη hr⟩

end IsotropyTetrahedralQuartetAndCLRDichotomy

/-! ##########################################################################################
    PART 4 — VARIATIONAL NUCLEAR-TO-ATOMIC ERROR PROPAGATION (`|δE_N| ≤ N δ`, `|δIE₁| ≤ (2N-1) δ`)
    ########################################################################################## -/

section VariationalErrorPropagation

/-- Quadratic expectation value `⟨v, A v⟩ = Re (∑_i ∑_j star(v_i) A_{ij} v_j)`. -/
def quadFormRe {M : ℕ} (A : Matrix (Fin M) (Fin M) ℂ) (v : Fin M → ℂ) : ℝ :=
  (∑ i : Fin M, ∑ j : Fin M, star (v i) * A i j * v j).re

/-- General interacting `N`-electron energy functional with arbitrary shared many-body
interaction `W : Matrix (Fin M) (Fin M) ℂ → ℝ` (HF, KS, living dielectric, or exact):
`E_tot(h, W, X) = Re Tr(h P(X)) + W(P(X))`. -/
def generalAtomicEnergy {M N : ℕ}
    (h : Matrix (Fin M) (Fin M) ℂ)
    (W : Matrix (Fin M) (Fin M) ℂ → ℝ)
    (X : Matrix (Fin M) (Fin N) ℂ) : ℝ :=
  realFrob h (stiefelProj X) + W (stiefelProj X)

/-- Column-sum decomposition of `realFrob A (X Xᴴ)`: equals `∑_a ⟨X_{·,a}, A X_{·,a}⟩` for
any Hermitian `A`. -/
lemma realFrob_herm_proj_eq_sum_quadForm {M N : ℕ}
    {A : Matrix (Fin M) (Fin M) ℂ} (hA : Aᴴ = A) (X : Matrix (Fin M) (Fin N) ℂ) :
    realFrob A (stiefelProj X) = ∑ a : Fin N, quadFormRe A (fun i => X i a) := by
  unfold realFrob stiefelProj quadFormRe
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.re_sum]
  have h1 : ∀ i j : Fin M,
      (star (A i j) * ∑ a : Fin N, X i a * star (X j a)).re =
      ∑ a : Fin N, (star (X i a) * A i j * X j a).re := by
    intro i j
    rw [Finset.mul_sum, Complex.re_sum]
    refine Finset.sum_congr rfl fun a _ => ?_
    have hAij : star (A i j) = A j i := by
      have := congrArg (fun M => M j i) hA
      simpa [Matrix.conjTranspose_apply] using this
    have hconj : ((star (A i j) * (X i a * star (X j a))).re) =
        (star (star (A i j) * (X i a * star (X j a)))).re := by
      rw [Complex.star_def, Complex.conj_re]
    rw [hconj, star_mul, star_mul, star_star, star_star]
    congr 1; ring
  simp_rw [h1]
  have hswap : ∀ i : Fin M,
      ∑ j : Fin M, ∑ a : Fin N, (star (X i a) * A i j * X j a).re =
      ∑ a : Fin N, ∑ j : Fin M, (star (X i a) * A i j * X j a).re :=
    fun _ => Finset.sum_comm
  simp_rw [hswap]
  exact Finset.sum_comm

/-- Pointwise Stiefel bound: if `|⟨v, (h₂ - h₁) v⟩| ≤ δ ‖v‖²` for all `v`, then for EVERY
`X ∈ St(N, M)` (`Xᴴ X = 1`) and EVERY shared interaction `W(P)`:
`|E_tot(h₂, W, X) - E_tot(h₁, W, X)| ≤ N * δ`. -/
theorem stiefel_one_body_perturbation_bound {M N : ℕ}
    {h₁ h₂ : Matrix (Fin M) (Fin M) ℂ} (hh₁ : h₁ᴴ = h₁) (hh₂ : h₂ᴴ = h₂)
    {δ : ℝ} (hop : ∀ v : Fin M → ℂ, |quadFormRe (h₂ - h₁) v| ≤ δ * ∑ i : Fin M, Complex.normSq (v i))
    (W : Matrix (Fin M) (Fin M) ℂ → ℝ)
    {X : Matrix (Fin M) (Fin N) ℂ} (hX : Xᴴ * X = 1) :
    |generalAtomicEnergy h₂ W X - generalAtomicEnergy h₁ W X| ≤ (N : ℝ) * δ := by
  have hdiff : generalAtomicEnergy h₂ W X - generalAtomicEnergy h₁ W X =
      realFrob (h₂ - h₁) (stiefelProj X) := by
    unfold generalAtomicEnergy
    rw [realFrob_sub_left]; ring
  rw [hdiff]
  have hdh : (h₂ - h₁)ᴴ = h₂ - h₁ := by
    rw [Matrix.conjTranspose_sub, hh₂, hh₁]
  rw [realFrob_herm_proj_eq_sum_quadForm hdh X]
  have hcol : ∀ a : Fin N, ∑ i : Fin M, Complex.normSq (X i a) = 1 := by
    intro a
    have haa := congrArg (fun A => (A a a).re) hX
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq,
      Complex.one_re, Complex.re_sum] at haa
    rw [← haa]
    refine Finset.sum_congr rfl fun i _ => ?_
    simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]; ring
  calc |∑ a : Fin N, quadFormRe (h₂ - h₁) (fun i => X i a)|
      ≤ ∑ a : Fin N, |quadFormRe (h₂ - h₁) (fun i => X i a)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ a : Fin N, δ * (∑ i : Fin M, Complex.normSq (X i a)) :=
        Finset.sum_le_sum fun a _ => hop (fun i => X i a)
    _ = ∑ _a : Fin N, δ := by simp [hcol]
    _ = (N : ℝ) * δ := by simp

/-- **Variational Minimum Perturbation Transfer (`|δE_N| ≤ N δ`):**
if `X₁, X₂ ∈ St(N, M)` minimize `generalAtomicEnergy h₁ W` and `generalAtomicEnergy h₂ W`
respectively over `St(N, M)`, then `|E_N(h₂) - E_N(h₁)| ≤ N * δ`. -/
theorem variational_min_perturbation_bound {M N : ℕ}
    {h₁ h₂ : Matrix (Fin M) (Fin M) ℂ} (hh₁ : h₁ᴴ = h₁) (hh₂ : h₂ᴴ = h₂)
    {δ : ℝ} (hop : ∀ v : Fin M → ℂ, |quadFormRe (h₂ - h₁) v| ≤ δ * ∑ i : Fin M, Complex.normSq (v i))
    (W : Matrix (Fin M) (Fin M) ℂ → ℝ)
    {X₁ X₂ : Matrix (Fin M) (Fin N) ℂ}
    (hX₁ : X₁ᴴ * X₁ = 1) (hX₂ : X₂ᴴ * X₂ = 1)
    (hmin₁ : ∀ X : Matrix (Fin M) (Fin N) ℂ, Xᴴ * X = 1 →
      generalAtomicEnergy h₁ W X₁ ≤ generalAtomicEnergy h₁ W X)
    (hmin₂ : ∀ X : Matrix (Fin M) (Fin N) ℂ, Xᴴ * X = 1 →
      generalAtomicEnergy h₂ W X₂ ≤ generalAtomicEnergy h₂ W X) :
    |generalAtomicEnergy h₂ W X₂ - generalAtomicEnergy h₁ W X₁| ≤ (N : ℝ) * δ := by
  have hb₁ := abs_le.mp (stiefel_one_body_perturbation_bound hh₁ hh₂ hop W hX₁)
  have hb₂ := abs_le.mp (stiefel_one_body_perturbation_bound hh₁ hh₂ hop W hX₂)
  have h12 := hmin₁ X₂ hX₂
  have h21 := hmin₂ X₁ hX₁
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- **First Ionization Energy Perturbation Transfer (`|δIE₁| ≤ (2N - 1) δ`):**
for `1 ≤ N` with neutral minima `E_N(h_k)` and cation minima `E_{N-1}(h_k)`, the ionization
energy `IE₁ = E_{N-1} - E_N` shifts by at most `(2N - 1) δ` (reducing at `N = 1` Hydrogen to
`|δIE₁(H)| ≤ δ`). -/
theorem ionization_energy_perturbation_bound {N : ℕ} (hN : 1 ≤ N)
    {E_N₁ E_N₂ E_cat₁ E_cat₂ δ : ℝ}
    (hEN : |E_N₂ - E_N₁| ≤ (N : ℝ) * δ)
    (hEcat : |E_cat₂ - E_cat₁| ≤ ((N - 1 : ℕ) : ℝ) * δ) :
    |(E_cat₂ - E_N₂) - (E_cat₁ - E_N₁)| ≤ (2 * (N : ℝ) - 1) * δ := by
  have hcast : ((N - 1 : ℕ) : ℝ) = (N : ℝ) - 1 := by
    rw [Nat.cast_sub hN, Nat.cast_one]
  rw [hcast] at hEcat
  have h1 := abs_le.mp hEN
  have h2 := abs_le.mp hEcat
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- **HEADLINE PART 4 (`.mathematics`) — VARIATIONAL NUCLEAR-TO-ATOMIC ERROR PROPAGATION LAW:** -/
theorem variational_nuclear_to_atomic_error_propagation_law :
    (∀ {M N : ℕ} {h₁ h₂ : Matrix (Fin M) (Fin M) ℂ}, h₁ᴴ = h₁ → h₂ᴴ = h₂ →
      ∀ {δ : ℝ},
      (∀ v : Fin M → ℂ, |quadFormRe (h₂ - h₁) v| ≤ δ * ∑ i : Fin M, Complex.normSq (v i)) →
      ∀ (W : Matrix (Fin M) (Fin M) ℂ → ℝ) {X₁ X₂ : Matrix (Fin M) (Fin N) ℂ},
      X₁ᴴ * X₁ = 1 → X₂ᴴ * X₂ = 1 →
      (∀ X : Matrix (Fin M) (Fin N) ℂ, Xᴴ * X = 1 →
        generalAtomicEnergy h₁ W X₁ ≤ generalAtomicEnergy h₁ W X) →
      (∀ X : Matrix (Fin M) (Fin N) ℂ, Xᴴ * X = 1 →
        generalAtomicEnergy h₂ W X₂ ≤ generalAtomicEnergy h₂ W X) →
      |generalAtomicEnergy h₂ W X₂ - generalAtomicEnergy h₁ W X₁| ≤ (N : ℝ) * δ) ∧
    (∀ {N : ℕ}, 1 ≤ N → ∀ {E_N₁ E_N₂ E_cat₁ E_cat₂ δ : ℝ},
      |E_N₂ - E_N₁| ≤ (N : ℝ) * δ →
      |E_cat₂ - E_cat₁| ≤ ((N - 1 : ℕ) : ℝ) * δ →
      |(E_cat₂ - E_N₂) - (E_cat₁ - E_N₁)| ≤ (2 * (N : ℝ) - 1) * δ) :=
  ⟨fun {_ _ _ _} hh₁ hh₂ {_} hop W {_ _} hX₁ hX₂ hm₁ hm₂ =>
      variational_min_perturbation_bound hh₁ hh₂ hop W hX₁ hX₂ hm₁ hm₂,
   fun {_} hN {_ _ _ _ _} hEN hEcat => ionization_energy_perturbation_bound hN hEN hEcat⟩

end VariationalErrorPropagation

/-! ##########################################################################################
    PART 5 — STRICTLY IRREDUCIBLE `LivingAtomicStiefelPackage` SUBSTRATE BRIDGE (`.rooted`)
             + CANONICAL NONZERO-ERROR WITNESS (`^4He`, `B = 4, Z = 2`) & SEPARATE `B = 1` PATH
    ########################################################################################## -/

section AtomicSubstrateBridge

/-- Strictly irreducible Rung-2.4 atomic bridge package (`5` data / `6` proof fields — every single
field load-bearing and non-subsumed) chaining Rung-0 `SubstrateSpec S` → Rung-2.2
`LivingSolitonEmergencePackage S` → Rung-2.3 `LivingMultiNucleonPackage S P` → Rung-2.4 atomic
error propagation and interval-certified Module 92 closed-shell vs. open-valence CLR severing. -/
structure LivingAtomicStiefelPackage
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S)
    (N_nuc : LivingMultiNucleonPackage S P) where
  Z_atom : ℕ
  r_ext : ℝ
  c_closed_hi : ℝ
  c_open_lo : ℝ
  L_transfer : ℝ
  h_Z_pos : 1 ≤ Z_atom
  h_r_ext_pos : 0 < r_ext
  h_closed_nonneg : 0 ≤ c_closed_hi
  h_closed_subcrit : c_closed_hi * r_ext < 4
  h_open_supercrit : 4 < c_open_lo * r_ext
  h_L_transfer_pos : 0 < L_transfer

/-- Derived one-body nuclear-to-atomic operator perturbation ceiling propagated from Module 94's
certified Richardson remainder bound via the visible EFT transfer Lipschitz constant `L_transfer`:
`δ_h = L_transfer * richardsonErrBound(p_fss, eps_L, eps_2L)`. -/
def derivedNuclearDeltaH {S : SubstrateSpec} {P : LivingSolitonEmergencePackage S}
    {N_nuc : LivingMultiNucleonPackage S P}
    (A : LivingAtomicStiefelPackage S P N_nuc) : ℝ :=
  A.L_transfer * richardsonErrBound N_nuc.p_fss N_nuc.eps_L N_nuc.eps_2L

/-- Derived total atomic energy uncertainty ceiling `Z_atom * δ_h`. -/
def derivedAtomicEnergyErrBound {S : SubstrateSpec} {P : LivingSolitonEmergencePackage S}
    {N_nuc : LivingMultiNucleonPackage S P}
    (A : LivingAtomicStiefelPackage S P N_nuc) : ℝ :=
  (A.Z_atom : ℝ) * derivedNuclearDeltaH A

/-- Derived first ionization energy uncertainty ceiling `(2 Z_atom - 1) * δ_h`. -/
def derivedIonizationErrBound {S : SubstrateSpec} {P : LivingSolitonEmergencePackage S}
    {N_nuc : LivingMultiNucleonPackage S P}
    (A : LivingAtomicStiefelPackage S P N_nuc) : ℝ :=
  (2 * (A.Z_atom : ℝ) - 1) * derivedNuclearDeltaH A

/-- **HEADLINE PART 5 (`.rooted`, `eft_interface_bridged`) — STRICTLY ZERO-PIGGYBACKING
`LivingAtomicStiefelPackage` SUBSTRATE BRIDGE:**
every conjunct depends genuinely on `(S, P, N_nuc, A)` and exports:
1. Inherited Rung-0/2.2/2.3 living vacuum & convex softening foundation (`0 < S.η`, `0 < K_vac`,
   `0 < B_bag`, strict sub-melting convexity of `softeningExcess`);
2. Certified variational transfer from Module 94's Richardson nuclear remainder through the visible
   EFT transfer hypothesis `L_transfer` into `|δE_Z| ≤ Z_atom * δ_h` and
   `|δIE₁| ≤ (2 Z_atom - 1) * δ_h` (with explicit positivity `0 ≤ δ_h`, `0 < Z_atom`);
3. Interval-certified Module 92 closed-shell exponential severing (`∀ c ∈ [0, c_closed_hi]`,
   uniform positive rate `γ_hi = subcriticalDecayRate S.η A.r_ext A.c_closed_hi > 0`,
   continuous + forward-Euler, strictly below Frozen);
4. Interval-certified Module 92 open-valence supercritical equilibrium existence & uniqueness
   (`∀ c ≥ c_open_lo`, unique `K_* > 0` for both `U(1)` and `SU(2)`). -/
theorem canonical_living_atomic_stiefel_substrate_bridge
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S)
    (N_nuc : LivingMultiNucleonPackage S P)
    (A : LivingAtomicStiefelPackage S P N_nuc) :
    (0 < S.η ∧ 0 < K_vac P.r_lat ∧ 0 < B_bag P.r_lat ∧
      StrictConvexOn ℝ (Icc 0 (s_melt P.r_lat)) (softeningExcess P.r_lat)) ∧
    ((0 ≤ derivedNuclearDeltaH A ∧
      (0 < richardsonErrBound N_nuc.p_fss N_nuc.eps_L N_nuc.eps_2L →
        0 < derivedNuclearDeltaH A)) ∧
      ∀ {L E_L E_2L E_inf c_fv r_L r_2L : ℝ},
        0 < L →
        E_L = E_inf + c_fv * L ^ (-N_nuc.p_fss) + r_L →
        E_2L = E_inf + c_fv * (2 * L) ^ (-N_nuc.p_fss) + r_2L →
        |r_L| ≤ N_nuc.eps_L → |r_2L| ≤ N_nuc.eps_2L →
        ∀ {M : ℕ} {h₁ h₂ : Matrix (Fin M) (Fin M) ℂ}, h₁ᴴ = h₁ → h₂ᴴ = h₂ →
        (∀ v : Fin M → ℂ,
          |quadFormRe (h₂ - h₁) v| ≤
            (A.L_transfer * |richardsonEst N_nuc.p_fss E_L E_2L - E_inf|) *
              ∑ i : Fin M, Complex.normSq (v i)) →
        ∀ (W : Matrix (Fin M) (Fin M) ℂ → ℝ)
          {X₁ X₂ : Matrix (Fin M) (Fin A.Z_atom) ℂ}
          {Y₁ Y₂ : Matrix (Fin M) (Fin (A.Z_atom - 1)) ℂ},
        X₁ᴴ * X₁ = 1 → X₂ᴴ * X₂ = 1 → Y₁ᴴ * Y₁ = 1 → Y₂ᴴ * Y₂ = 1 →
        (∀ X : Matrix (Fin M) (Fin A.Z_atom) ℂ, Xᴴ * X = 1 →
          generalAtomicEnergy h₁ W X₁ ≤ generalAtomicEnergy h₁ W X) →
        (∀ X : Matrix (Fin M) (Fin A.Z_atom) ℂ, Xᴴ * X = 1 →
          generalAtomicEnergy h₂ W X₂ ≤ generalAtomicEnergy h₂ W X) →
        (∀ Y : Matrix (Fin M) (Fin (A.Z_atom - 1)) ℂ, Yᴴ * Y = 1 →
          generalAtomicEnergy h₁ W Y₁ ≤ generalAtomicEnergy h₁ W Y) →
        (∀ Y : Matrix (Fin M) (Fin (A.Z_atom - 1)) ℂ, Yᴴ * Y = 1 →
          generalAtomicEnergy h₂ W Y₂ ≤ generalAtomicEnergy h₂ W Y) →
        |generalAtomicEnergy h₂ W X₂ - generalAtomicEnergy h₁ W X₁| ≤
          derivedAtomicEnergyErrBound A ∧
        |(generalAtomicEnergy h₂ W Y₂ - generalAtomicEnergy h₂ W X₂) -
         (generalAtomicEnergy h₁ W Y₁ - generalAtomicEnergy h₁ W X₁)| ≤
          derivedIonizationErrBound A) ∧
    (let γ_hi := subcriticalDecayRate S.η A.r_ext A.c_closed_hi;
      0 ≤ A.c_closed_hi ∧ 0 < γ_hi ∧
      ∀ c ∈ Set.Icc (0 : ℝ) A.c_closed_hi,
        (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
          (∀ t ∈ Set.Icc 0 T, 0 < K t) →
          (∀ t ∈ Set.Icc 0 T,
            HasDerivAt K (alignedCliffordCLR_U1 S.η A.r_ext c (K t)) t ∨
            HasDerivAt K (alignedCliffordCLR_SU2 S.η A.r_ext c (K t)) t) →
          K T ≤ K 0 * Real.exp (-γ_hi * T) ∧ (0 < T → K T < K 0)) ∧
        (∀ (dt : ℝ) (Kseq : ℕ → ℝ), 0 < dt → dt * (2 * S.η / A.r_ext) < 1 →
          0 < Kseq 0 →
          (∀ n, Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_U1 S.η A.r_ext c (Kseq n) ∨
                Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_SU2 S.η A.r_ext c (Kseq n)) →
          ∀ n : ℕ, 0 < Kseq n ∧ Kseq n ≤ (1 - dt * γ_hi) ^ n * Kseq 0 ∧
            (0 < 1 - dt * γ_hi ∧ 1 - dt * γ_hi < 1))) ∧
    (∀ c : ℝ, A.c_open_lo ≤ c →
      (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 S.η A.r_ext c K_U1 = 0) ∧
      (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 S.η A.r_ext c K_SU2 = 0)) := by
  have h94 := canonical_living_multi_nucleon_substrate_bridge S P N_nuc
  have hrich_nn : 0 ≤ richardsonErrBound N_nuc.p_fss N_nuc.eps_L N_nuc.eps_2L := h94.2.2.2.2.2.1
  have hδ_nn : 0 ≤ derivedNuclearDeltaH A :=
    mul_nonneg A.h_L_transfer_pos.le hrich_nn
  have hδ_pos : 0 < richardsonErrBound N_nuc.p_fss N_nuc.eps_L N_nuc.eps_2L →
      0 < derivedNuclearDeltaH A := fun hpos =>
    mul_pos A.h_L_transfer_pos hpos
  obtain ⟨hclosed_dict, hopen_dict⟩ :=
    module92_interval_closed_vs_open_clr_dichotomy S.h_η_pos A.h_r_ext_pos
  have hcl := hclosed_dict le_rfl A.h_closed_nonneg A.h_closed_subcrit
  refine ⟨⟨S.h_η_pos, h94.1.1, h94.1.2.1, h94.2.2.1.1⟩, ⟨⟨hδ_nn, hδ_pos⟩, ?_⟩,
    ⟨A.h_closed_nonneg, hcl⟩, ?_⟩
  · intro L E_L E_2L E_inf c_fv r_L r_2L hL hEL hE2L hrL hr2L
      M h₁ h₂ hh₁ hh₂ hop W X₁ X₂ Y₁ Y₂ hX₁ hX₂ hY₁ hY₂ hmX₁ hmX₂ hmY₁ hmY₂
    have hrich : |richardsonEst N_nuc.p_fss E_L E_2L - E_inf| ≤
        richardsonErrBound N_nuc.p_fss N_nuc.eps_L N_nuc.eps_2L :=
      h94.2.2.2.2.2.2 hL hEL hE2L hrL hr2L
    have hop_ub : ∀ v : Fin M → ℂ,
        |quadFormRe (h₂ - h₁) v| ≤ derivedNuclearDeltaH A * ∑ i : Fin M, Complex.normSq (v i) := by
      intro v
      have h1 := hop v
      have hδ_le : A.L_transfer * |richardsonEst N_nuc.p_fss E_L E_2L - E_inf| ≤
          derivedNuclearDeltaH A := by
        unfold derivedNuclearDeltaH
        exact mul_le_mul_of_nonneg_left hrich A.h_L_transfer_pos.le
      exact le_trans h1
        (mul_le_mul_of_nonneg_right hδ_le (Finset.sum_nonneg fun i _ => Complex.normSq_nonneg _))
    have hEZ := variational_min_perturbation_bound hh₁ hh₂ hop_ub W hX₁ hX₂ hmX₁ hmX₂
    have hEcat := variational_min_perturbation_bound hh₁ hh₂ hop_ub W hY₁ hY₂ hmY₁ hmY₂
    have hIE := ionization_energy_perturbation_bound A.h_Z_pos hEZ hEcat
    exact ⟨hEZ, hIE⟩
  · intro c hc
    exact hopen_dict A.h_open_supercrit hc c ⟨hc, le_rfl⟩

/-- **Separate `B = 1` Hydrogen Path (`Z = 1`, no `B ≥ 2` requirement):**
directly from any Rung-0 `SubstrateSpec S`, any `r_ext > 0`, open-valence `H` alignment
`c_open_lo * r_ext > 4`, and any 1-body nuclear perturbation `‖h₂ - h₁‖_op ≤ δ`, proves
`|δE₁(H)| ≤ δ`, `|δIE₁(H)| ≤ δ`, AND unique strictly positive open-valence `K_* > 0`. -/
theorem hydrogen_B1_living_atomic_transfer
    (S : SubstrateSpec) {r_ext c_open_lo δ : ℝ}
    (hr : 0 < r_ext) (hopen : 4 < c_open_lo * r_ext) :
    (∀ {M : ℕ} {h₁ h₂ : Matrix (Fin M) (Fin M) ℂ}, h₁ᴴ = h₁ → h₂ᴴ = h₂ →
      (∀ v : Fin M → ℂ, |quadFormRe (h₂ - h₁) v| ≤ δ * ∑ i : Fin M, Complex.normSq (v i)) →
      ∀ (W : Matrix (Fin M) (Fin M) ℂ → ℝ) {X₁ X₂ : Matrix (Fin M) (Fin 1) ℂ},
      X₁ᴴ * X₁ = 1 → X₂ᴴ * X₂ = 1 →
      (∀ X : Matrix (Fin M) (Fin 1) ℂ, Xᴴ * X = 1 →
        generalAtomicEnergy h₁ W X₁ ≤ generalAtomicEnergy h₁ W X) →
      (∀ X : Matrix (Fin M) (Fin 1) ℂ, Xᴴ * X = 1 →
        generalAtomicEnergy h₂ W X₂ ≤ generalAtomicEnergy h₂ W X) →
      |generalAtomicEnergy h₂ W X₂ - generalAtomicEnergy h₁ W X₁| ≤ δ ∧
      |(-generalAtomicEnergy h₂ W X₂) - (-generalAtomicEnergy h₁ W X₁)| ≤ δ) ∧
    (∀ c : ℝ, c_open_lo ≤ c →
      (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 S.η r_ext c K_U1 = 0) ∧
      (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 S.η r_ext c K_SU2 = 0)) := by
  constructor
  · intro M h₁ h₂ hh₁ hh₂ hop W X₁ X₂ hX₁ hX₂ hm₁ hm₂
    have hE1 := variational_min_perturbation_bound hh₁ hh₂ hop W hX₁ hX₂ hm₁ hm₂
    simp only [Nat.cast_one, one_mul] at hE1
    refine ⟨hE1, ?_⟩
    have hneg : (-generalAtomicEnergy h₂ W X₂) - (-generalAtomicEnergy h₁ W X₁) =
        -(generalAtomicEnergy h₂ W X₂ - generalAtomicEnergy h₁ W X₁) := by ring
    rw [hneg, abs_neg]
    exact hE1
  · intro c hc
    exact (module92_interval_closed_vs_open_clr_dichotomy S.h_η_pos hr).2 hopen hc c ⟨hc, le_rfl⟩

/-- **Non-Vacuous Synthetic Nonzero-Error Canonical Rung-2.4 Witness (`B = 4, Z = 2, r_ext = 6`,
`c_closed_hi = 1/3`, `c_open_lo = 5/6`, `L_transfer = 1/100`):**
proves strictly positive certified uncertainty ceilings (`δ_h = 9/350000`, `B_E = 9/175000 < 1/10000`,
`B_IE = 27/350000 < 1/10000`) AND exhibits a concrete synthetic `M = 2` non-vacuity realization
(`W = 0`, `h₁ = 0`, `h₂ = δ_h • 1`, Richardson residuals `r_L = -1/100, r_2L = 1/1000`) passing
through `canonical_living_atomic_stiefel_substrate_bridge` with strictly nonzero realized shifts
`ΔE₂ = 9/175000` (saturating `B_E`) and `ΔIE₁ = -9/350000` (strictly within `B_IE`).
(Scope note: this is a synthetic mathematical non-vacuity witness; physical helium accuracy
remains an empirical measurement for the planned companion benchmark `EXP-LP-095`.) -/
theorem canonical_living_atomic_stiefel_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (N_nuc : LivingMultiNucleonPackage S P)
      (A : LivingAtomicStiefelPackage S P N_nuc),
      N_nuc.B_target = 4 ∧ A.Z_atom = 2 ∧ A.r_ext = 6 ∧
      derivedNuclearDeltaH A = 9 / 350000 ∧
      0 < derivedNuclearDeltaH A ∧
      derivedAtomicEnergyErrBound A = 9 / 175000 ∧
      derivedAtomicEnergyErrBound A < 1 / 10000 ∧
      derivedIonizationErrBound A = 27 / 350000 ∧
      derivedIonizationErrBound A < 1 / 10000 ∧
      (∃ (h₁ h₂ : Matrix (Fin 2) (Fin 2) ℂ)
         (X₁ X₂ : Matrix (Fin 2) (Fin 2) ℂ)
         (Y₁ Y₂ : Matrix (Fin 2) (Fin 1) ℂ),
        h₁ᴴ = h₁ ∧ h₂ᴴ = h₂ ∧
        X₁ᴴ * X₁ = 1 ∧ X₂ᴴ * X₂ = 1 ∧ Y₁ᴴ * Y₁ = 1 ∧ Y₂ᴴ * Y₂ = 1 ∧
        (∀ v : Fin 2 → ℂ,
          |quadFormRe (h₂ - h₁) v| ≤
            (A.L_transfer * |richardsonEst N_nuc.p_fss (-1 / 100) (1 / 1000) - 0|) *
              ∑ i : Fin 2, Complex.normSq (v i)) ∧
        (∀ X : Matrix (Fin 2) (Fin 2) ℂ, Xᴴ * X = 1 →
          generalAtomicEnergy h₁ (fun _ => 0) X₁ ≤ generalAtomicEnergy h₁ (fun _ => 0) X) ∧
        (∀ X : Matrix (Fin 2) (Fin 2) ℂ, Xᴴ * X = 1 →
          generalAtomicEnergy h₂ (fun _ => 0) X₂ ≤ generalAtomicEnergy h₂ (fun _ => 0) X) ∧
        (∀ Y : Matrix (Fin 2) (Fin 1) ℂ, Yᴴ * Y = 1 →
          generalAtomicEnergy h₁ (fun _ => 0) Y₁ ≤ generalAtomicEnergy h₁ (fun _ => 0) Y) ∧
        (∀ Y : Matrix (Fin 2) (Fin 1) ℂ, Yᴴ * Y = 1 →
          generalAtomicEnergy h₂ (fun _ => 0) Y₂ ≤ generalAtomicEnergy h₂ (fun _ => 0) Y) ∧
        generalAtomicEnergy h₂ (fun _ => 0) X₂ - generalAtomicEnergy h₁ (fun _ => 0) X₁ = 9 / 175000 ∧
        (generalAtomicEnergy h₂ (fun _ => 0) Y₂ - generalAtomicEnergy h₂ (fun _ => 0) X₂) -
          (generalAtomicEnergy h₁ (fun _ => 0) Y₁ - generalAtomicEnergy h₁ (fun _ => 0) X₁) =
            -(9 / 350000)) := by
  obtain ⟨S, P, N_nuc, hB4, hp3, hepsL, heps2L, hrich, _⟩ := canonical_living_multi_nucleon_instantiation
  let A : LivingAtomicStiefelPackage S P N_nuc :=
    { Z_atom := 2
      r_ext := 6
      c_closed_hi := 1 / 3
      c_open_lo := 5 / 6
      L_transfer := 1 / 100
      h_Z_pos := by decide
      h_r_ext_pos := by norm_num
      h_closed_nonneg := by norm_num
      h_closed_subcrit := by norm_num
      h_open_supercrit := by norm_num
      h_L_transfer_pos := by norm_num }
  have hδ : derivedNuclearDeltaH A = 9 / 350000 := by
    unfold derivedNuclearDeltaH
    dsimp [A]
    rw [hrich]
    norm_num
  have hE : derivedAtomicEnergyErrBound A = 9 / 175000 := by
    unfold derivedAtomicEnergyErrBound
    rw [hδ]; dsimp [A]; norm_num
  have hIE : derivedIonizationErrBound A = 27 / 350000 := by
    unfold derivedIonizationErrBound
    rw [hδ]; dsimp [A]; norm_num
  -- Concrete synthetic M = 2 realization with nonzero realized ΔE₂ and ΔIE₁
  let δ : ℝ := 9 / 350000
  let h₁ : Matrix (Fin 2) (Fin 2) ℂ := 0
  let h₂ : Matrix (Fin 2) (Fin 2) ℂ := (δ : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)
  let X₀ : Matrix (Fin 2) (Fin 2) ℂ := 1
  let Y₀ : Matrix (Fin 2) (Fin 1) ℂ := Matrix.of fun i _ => if i.val = 0 then (1 : ℂ) else 0
  have hh₁ : h₁ᴴ = h₁ := by simp [h₁]
  have hh₂ : h₂ᴴ = h₂ := by
    ext i j
    by_cases hij : i = j
    · subst hij; simp [h₂, Matrix.conjTranspose_apply]
    · have hji : j ≠ i := Ne.symm hij
      simp [h₂, Matrix.conjTranspose_apply, hij, hji]
  have hX₀ : X₀ᴴ * X₀ = 1 := by simp [X₀]
  have hY₀ : Y₀ᴴ * Y₀ = 1 := by
    ext i j
    fin_cases i; fin_cases j
    simp [Y₀, Matrix.mul_apply, Matrix.conjTranspose_apply]
  have hrich_val : A.L_transfer * |richardsonEst N_nuc.p_fss (-1 / 100) (1 / 1000) - 0| = δ := by
    dsimp [A, δ]
    rw [hp3]
    unfold richardsonEst
    norm_num
  have hop : ∀ v : Fin 2 → ℂ,
      |quadFormRe (h₂ - h₁) v| ≤
        (A.L_transfer * |richardsonEst N_nuc.p_fss (-1 / 100) (1 / 1000) - 0|) *
          ∑ i : Fin 2, Complex.normSq (v i) := by
    intro v
    rw [hrich_val]
    have hq : quadFormRe (h₂ - h₁) v = δ * ∑ i : Fin 2, Complex.normSq (v i) := by
      unfold quadFormRe
      simp [h₁, h₂, Fin.sum_univ_two, Complex.normSq_apply, Complex.mul_re,
        Complex.conj_re, Complex.conj_im]
      ring
    rw [hq, abs_of_nonneg (mul_nonneg (by norm_num [δ])
      (Finset.sum_nonneg fun i _ => Complex.normSq_nonneg _))]
  have hgen0 : ∀ {K : ℕ} (Zmat : Matrix (Fin 2) (Fin K) ℂ),
      generalAtomicEnergy h₁ (fun _ => 0) Zmat = 0 := by
    intro K Zmat
    unfold generalAtomicEnergy realFrob
    simp [h₁]
  have hgen2 : ∀ {K : ℕ} (Zmat : Matrix (Fin 2) (Fin K) ℂ),
      Zmatᴴ * Zmat = 1 → generalAtomicEnergy h₂ (fun _ => 0) Zmat = (K : ℝ) * δ := by
    intro K Zmat hZ
    unfold generalAtomicEnergy stiefelProj
    rw [add_zero]
    have hrf : realFrob h₂ (Zmat * Zmatᴴ) = δ * frobNormSq Zmat := by
      rw [realFrob_eq_trace_re, frobNormSq_eq_sum_normSq]
      have hmul : h₂ᴴ * (Zmat * Zmatᴴ) = (δ : ℂ) • (Zmat * Zmatᴴ) := by
        rw [hh₂, Matrix.smul_mul, Matrix.one_mul]
      rw [hmul, Matrix.trace_smul, smul_eq_mul, Complex.mul_re, Complex.ofReal_re,
        Complex.ofReal_im, zero_mul, sub_zero]
      have htr : ((Zmat * Zmatᴴ).trace).re =
          ∑ i : Fin 2, ∑ j : Fin K, Complex.normSq (Zmat i j) := by
        simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.conjTranspose_apply,
          Complex.re_sum, Complex.normSq_apply, Complex.mul_re, Complex.star_def,
          Complex.conj_re, Complex.conj_im]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      rw [htr]
    have hfn : frobNormSq Zmat = (K : ℝ) := by
      unfold frobNormSq
      rw [realFrob_eq_trace_re, hZ]
      simp [Matrix.trace, Matrix.diag]
    rw [hrf, hfn]
    ring
  have hminX₁ : ∀ X : Matrix (Fin 2) (Fin 2) ℂ, Xᴴ * X = 1 →
      generalAtomicEnergy h₁ (fun _ => 0) X₀ ≤ generalAtomicEnergy h₁ (fun _ => 0) X := by
    intro X _; rw [hgen0, hgen0]
  have hminX₂ : ∀ X : Matrix (Fin 2) (Fin 2) ℂ, Xᴴ * X = 1 →
      generalAtomicEnergy h₂ (fun _ => 0) X₀ ≤ generalAtomicEnergy h₂ (fun _ => 0) X := by
    intro X hX; rw [hgen2 X₀ hX₀, hgen2 X hX]
  have hminY₁ : ∀ Y : Matrix (Fin 2) (Fin 1) ℂ, Yᴴ * Y = 1 →
      generalAtomicEnergy h₁ (fun _ => 0) Y₀ ≤ generalAtomicEnergy h₁ (fun _ => 0) Y := by
    intro Y _; rw [hgen0, hgen0]
  have hminY₂ : ∀ Y : Matrix (Fin 2) (Fin 1) ℂ, Yᴴ * Y = 1 →
      generalAtomicEnergy h₂ (fun _ => 0) Y₀ ≤ generalAtomicEnergy h₂ (fun _ => 0) Y := by
    intro Y hY; rw [hgen2 Y₀ hY₀, hgen2 Y hY]
  have hdE2 : generalAtomicEnergy h₂ (fun _ => 0) X₀ - generalAtomicEnergy h₁ (fun _ => 0) X₀ =
      9 / 175000 := by
    rw [hgen2 X₀ hX₀, hgen0]; norm_num [δ]
  have hdIE1 : (generalAtomicEnergy h₂ (fun _ => 0) Y₀ - generalAtomicEnergy h₂ (fun _ => 0) X₀) -
      (generalAtomicEnergy h₁ (fun _ => 0) Y₀ - generalAtomicEnergy h₁ (fun _ => 0) X₀) =
      -(9 / 350000) := by
    rw [hgen2 Y₀ hY₀, hgen2 X₀ hX₀, hgen0, hgen0]; norm_num [δ]
  exact ⟨S, P, N_nuc, A, hB4, rfl, rfl, hδ, by linarith, hE, by linarith, hIE, by linarith,
    ⟨h₁, h₂, X₀, X₀, Y₀, Y₀, hh₁, hh₂, hX₀, hX₀, hY₀, hY₀, hop,
     hminX₁, hminX₂, hminY₁, hminY₂, hdE2, hdIE1⟩⟩

end AtomicSubstrateBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 95)
    ########################################################################################## -/

section RegisteredNodes

def node_complex_stiefel_ascent_and_living_dielectric_lyapunov_law : NodeMeta :=
  { decl := ``complex_stiefel_ascent_and_living_dielectric_lyapunov_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.{bondFreeEnergy, e_vac, E_clr, K_vac, R_plus, R_plus_bounds, phiPlus, phiPlusSlope, phiPlus_hasDerivAt, clrDriftPlus, clrDriftPlus_eq_mobility_form}, Mod94.{softeningExcess, softeningExcess_zero, softeningExcess_pos}",
      "MODEL: complex Stiefel manifold St(N, M) = {X in C^{M x N} : X^H X = I_N}, projector P(X) = X X^H, real Frobenius pairing <A,B>_F = Re Tr(A^H B), Euclidean gradient stiefelGrad X G = G - X herm(X^H G), horizontal kinetic-metric direction horizPrecondDir Ainv X G = (1 - P) Ainv (1 - P) G, nonlinear self-consistent energy electronicEnergy h L X = Re Tr(h P) + (1/2) Re Tr(P^H L(P)), and variational living dielectric energy livingDielectricEnergy identifying K/K_vac with inverse permittivity eps^{-1}",
      "SCOPE: proves exact U(N) gauge invariance of P(X), constructive HasDerivAt chain rule differentiating P(t) = X(t) X(t)^H directly (never assuming energy differentiability as a hypothesis), Euclidean Stiefel dissipation dE/dt = -2 ||stiefelGrad||_F^2 <= 0, horizontal preconditioned nonincrease dE/dt = -2 <(1-P)G, Ainv (1-P)G>_F <= 0 under quadratic-form nonnegativity of Ainv (with separate strict-positivity corollary horizPrecond_dissipation_zero_iff_brillouin establishing zero dissipation iff Brillouin stationarity (1-P) F P = 0), exact Frozen vacuum reduction of livingDielectricEnergy, exact positive-mobility fixed-strain living CliffordCLR Lyapunov descent dU/dt <= 0, and exact equilibrium dielectric softening excess sum w_i u_* softeningExcess r s_i >= 0. Supporting Part 1 theorems proved separately in the same section: stiefelGrad_tangent, realFrob_stiefelGrad_eq_on_tangent, horizPrecondDir_horizontal, horizPrecondDir_tangent, horiz_stationary_iff_brillouin, horizPrecond_dissipation_zero_iff_brillouin, electronicEnergy_hasDerivAt, livingDielectricEnergy_softening_excess. HARD BOUNDARY: empirical atomic settling convergence and continuum refinement scaling of living dielectric shifts are planned empirical tests in EXP-LP-095"
    ],
    title := "PART 1 (MOD 95) — COMPLEX STIEFEL/GRASSMANN HORIZONTAL COHERENCE ASCENT & VARIATIONAL LIVING DIELECTRIC LYAPUNOV LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean (Module 95, Part 1)" }

def node_bosonic_collapse_vs_stiefel_pauli_and_shell_counting_law : NodeMeta :=
  { decl := ``bosonic_collapse_vs_stiefel_pauli_and_shell_counting_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Finset.sum_lt_sum, Finset.sum_bij, Fin.sum_univ_castSucc}",
      "MODEL: diagonal-eigenbasis single-particle energy eigEnergy lam X = sum_i lam_i sum_a |X_{i,a}|^2 for monotone lam : Fin M -> R, Bosonic unit-column constraint vs. Stiefel orthonormality X^H X = I_N, and separate representation-counting sequences so4ShellCap n = 2 sum_{l<n} (2l+1) and Madelung period lengths [2, 8, 8, 18, 18, 32, 32]",
      "SCOPE: proves exact Bosonic collapse lower bound N * lam 0 <= eigEnergy lam X (attained by bosonGroundMat with zero marginal jump), elementary Ky Fan Stiefel Pauli lower bound sum_{k<N} lam k <= eigEnergy lam X (derived from 0 <= w_i <= 1 via orthogonal complement Q = 1 - P, attained by stiefelGroundMat), strict Bosonic-Stiefel separation for N > d_0, exact fixed-Hamiltonian chemical-potential shell cliff lam d_0 - lam 0 > 0 at N = d_0 + 1, and separate representation-counting identities so4ShellCap n = 2 n^2, 3 * so4CumulativeClosure n = n(n+1)(2n+1) (yielding 28 != 18 at n = 3 so bare SO(4) misses Argon), vs. Madelung cumulative closures [2, 10, 18, 36, 54, 86, 118]. HARD BOUNDARY: fixed-Hamiltonian shell cliffs are distinct from Z-varying experimental He->Li ionization steps, and screened Madelung inversions (K/Ca 4s < 3d) are planned empirical tests in EXP-LP-095"
    ],
    title := "PART 2 (MOD 95) — ELEMENTARY KY FAN BOSONIC-VS-STIEFEL PAULI SEPARATION & `SO(4)` VS. MADELUNG SHELL COUNTING",
    paper := "Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean (Module 95, Part 2)" }

def node_isotropy_sp3_quartet_time_reversal_and_clr_dichotomy_law : NodeMeta :=
  { decl := ``isotropy_sp3_quartet_time_reversal_and_clr_dichotomy_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_SU2, alignedCliffordCLR_U1_existsUnique_iff, alignedCliffordCLR_SU2_existsUnique_iff}, Mod92.{subcriticalDecayRate, closed_shell_exponential_decoupling_u1_su2}",
      "MODEL: O(3) rotation action on complete p-multiplet density, normalized 4x4 Hadamard matrix hadamardSp3Complex in U(4) and tetrahedral axes sp3Axis, gauge-invariant time-reversal spin-imbalance timeReversalImbalance N P P_TR = ||P - P_TR||_F^2 / (2N), and Module 92 interval-certified living CliffordCLR dynamics on subcritical [c_lo, c_hi] subset [0, 4/rEff) vs. supercritical (4/rEff, infty)",
      "SCOPE: proves exact O(3) isotropy of complete p-multiplet density without an assumed addition theorem; exact U(4) unitarity of hadamardSp3Complex preserving ANY 4-state valence-quartet projector P_val = X_val X_val^H while giving unit tetrahedral axes u_a . u_b = -1/3 (a != b) and sum u_a = 0 (distinct from isolated neutral Carbon 1s^2 2s^2 2p^2); exact identity c_Theta = 1 - Re Tr(P^H P_TR)/N, range [0, 1], and vanishing iff P = P_TR; and complete Module 92 interval dichotomy combining uniform subcritical exponential severing (continuous + forward-Euler, strictly below Frozen) with supercritical existence and uniqueness of positive living equilibrium K_* > 0 for both U(1) and SU(2) (leaving c * rEff = 4 separate). HARD BOUNDARY: physical mapping from settled atomic subspaces and dipole polarizability to external alignment c_ext(Z) is a planned non-tuned empirical test in EXP-LP-095"
    ],
    title := "PART 3 (MOD 95) — `O(3)` MULTIPLET ISOTROPY, `O(4)` HADAMARD `sp³` QUARTET, TIME-REVERSAL IMBALANCE & MODULE 92 INTERVAL CLR DICHOTOMY",
    paper := "Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean (Module 95, Part 3)" }

def node_variational_nuclear_to_atomic_error_propagation_law : NodeMeta :=
  { decl := ``variational_nuclear_to_atomic_error_propagation_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod95.Part1.{realFrob, stiefelProj}",
      "MODEL: general interacting N-electron Stiefel functional generalAtomicEnergy h W X = Re Tr(h P(X)) + W(P(X)) with arbitrary shared many-body interaction W(P) and operator-norm 1-body nuclear perturbation bound |<v, (h_2 - h_1) v>| <= delta ||v||^2",
      "SCOPE: proves exact variational minimum perturbation bound |E_N(h_2) - E_N(h_1)| <= N * delta and first ionization energy transfer |IE_1(h_2) - IE_1(h_1)| <= (2N - 1) * delta for all 1 <= N (reducing to |delta IE_1(H)| <= delta at N = 1). Supporting Part 4 theorem proved separately: stiefel_one_body_perturbation_bound. HARD BOUNDARY: explicit physical nuclear-to-atomic potential transfer sensitivity L_transfer is planned to be supplied and tested in EXP-LP-095"
    ],
    title := "PART 4 (MOD 95) — VARIATIONAL NUCLEAR-TO-ATOMIC ERROR PROPAGATION LAW (`|δE_N| ≤ N δ`, `|δIE₁| ≤ (2N - 1) δ`)",
    paper := "Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean (Module 95, Part 4)" }

def node_canonical_living_atomic_stiefel_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_atomic_stiefel_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec, canonicalSubstrate_exists}, Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_SU2, alignedCliffordCLR_U1_existsUnique_iff, alignedCliffordCLR_SU2_existsUnique_iff}, Mod92.{subcriticalDecayRate, closed_shell_exponential_decoupling_u1_su2}, Mod93.{LivingSolitonEmergencePackage, K_vac, B_bag}, Mod94.{LivingMultiNucleonPackage, softeningExcess, richardsonEst, richardsonErrBound, canonical_living_multi_nucleon_substrate_bridge, canonical_living_multi_nucleon_instantiation}, Mod95.Parts1-4",
      "MODEL: strictly irreducible (5 data / 6 proof fields) bridge package LivingAtomicStiefelPackage S P N_nuc parametrizing atomic number Z_atom >= 1, external probe coordination r_ext > 0, closed-shell upper alignment c_closed_hi in [0, 4/r_ext), open-valence lower alignment c_open_lo > 4/r_ext, and visible EFT nuclear-to-atomic transfer Lipschitz constant L_transfer > 0 over ANY Rung-0 SubstrateSpec S, Rung-2.2 LivingSolitonEmergencePackage S, and Rung-2.3 LivingMultiNucleonPackage S P",
      "SCOPE: strictly zero-piggybacking rooted bridge (every data/proof field of A strictly necessary for the exported conclusion, including closed-interval nonemptiness 0 <= c_closed_hi and conditional positivity 0 < richardsonErrBound -> 0 < derivedNuclearDeltaH) chaining Rung-0 SubstrateSpec S -> Rung-2.2/2.3 living softening & Richardson nuclear remainder -> Rung-2.4 variational atomic energy & ionization error ceilings (Z_atom * delta_h and (2 Z_atom - 1) * delta_h under explicit formal L_transfer input) -> Module 92 interval-certified closed-shell exponential severing (continuous + forward-Euler strictly below Frozen) and open-valence unique positive supercritical equilibrium (U(1) & SU(2)). Mathematical non-vacuity with both positive ceilings and realized nonzero errors (Delta E_2 = 9/175000, Delta IE_1 = -9/350000 on a synthetic M = 2 realization with h_1 = 0, h_2 = delta_h I, W = 0, r_L = -1/100, r_2L = 1/1000) is proved by canonical_living_atomic_stiefel_instantiation (B = 4, Z_atom = 2, r_ext = 6, L_transfer = 1/100: delta_h = 9/350000, B_E = 9/175000 < 1e-4, B_IE = 27/350000 < 1e-4), accompanied by the separate B = 1 Hydrogen theorem hydrogen_B1_living_atomic_transfer requiring no B >= 2 nuclear witness. HARD BOUNDARY (eft_interface_bridged): formal theorem inputs Z_atom and L_transfer are distinct from external physical electric charge identification, fine-structure constant alpha, and physical length/energy unit conversion scales; physical helium accuracy and Z = 1..118 atomic settling are planned empirical tests in EXP-LP-095"
    ],
    title := "PART 5 (MOD 95) — STRICTLY IRREDUCIBLE `LivingAtomicStiefelPackage` SUBSTRATE BRIDGE & NUCLEAR-TO-ATOMIC ERROR TRANSFER (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean (Module 95, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas

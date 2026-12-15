/-
  Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean
  (Module 96 — Rung 2.5: Generalized Löwdin Stiefel Coherence Ascent, Exact Two-Center
   Pauli Covalency & Global `CliffordCLR` Attraction, Continuous Reaction Corridor Rewiring
   & Index-1 Saddle Geometry, Constructive 3D Debye Positivity & `R3D` Spectral Transfer,
   and Strictly Irreducible `LivingCovalentPackage` Substrate Bridge)

  Strictly aligned with:
    - Module 76: Foundation/Rung2_Matter_3D/UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds.lean
    - Module 92: Foundation/Rung2_Matter_3D/AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff.lean
    - Module 95: Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean
    - MolecularFieldGeometry: Foundation/Rung2_Matter_3D/MolecularFieldGeometry.lean
    - Companion Benchmark: experiments/lattice_physics/exp_lp096_living_covalent_bonding_and_cgc.py

  Five load-bearing theorem parts (0 sorry, strictly [propext, Classical.choice, Quot.sound],
  0 native_decide, 0 set_option, 0 custom axioms, 0 warnings):
    Part 1 (`.mathematics`): Generalized Overlap-Metric (`S ≻ 0`) Löwdin Stiefel Coherence
            Ascent, Moving-Basis Metric-Transport Law, and Gauge-Invariant Mayer vs.
            Löwdin–Wiberg & `SO(3)` Spin-Resolved Bond Orders.
    Part 2 (`.mathematics`): Exact Two-Center Covalency Observable `c_AB = g(s) b`,
            Singlet CI Stabilization, Heitler–London Splitting, Pauli Wall + Coulomb Lower
            Bound, and Global Asymptotic Attraction of Positive `CliffordCLR` Equilibria.
    Part 3 (`.mathematics`): Continuous Reaction Corridor-Rewiring Crossover & Exact
            Weaker-Corridor Identity, Complex 6-Cycle Pericyclic Loop Invariant, Generalized
            Hellmann–Feynman/Pulay Gradient, and Exact Index-1 Transition-State Saddle Law.
    Part 4 (`.mathematics`): Unified Measure/Quadrature Radial-to-Debye Form-Factor Law,
            `E(3)` Invariance, Constructive 3D Ball-Integral Proof of Debye Positivity
            `I(k) ≥ 0`, and Exact `L¹` Spectral Transfer Bound.
    Part 5 (`.rooted`, `eft_interface_bridged`): Strictly Irreducible `LivingCovalentPackage`
            Substrate Bridge (`2` data / `5` proof fields) with Separate `B = 1` Hydrogen
            Dimer Path and Non-Vacuous Canonical Witness.
-/

import Foundation.Rung2_Matter_3D.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
import Foundation.Rung2_Matter_3D.MolecularFieldGeometry

namespace Foundation.Rung2.LivingCovalentBondingAndReactionPathwayGeometry

open scoped BigOperators Matrix ComplexConjugate ComplexOrder
open Real Finset Set Matrix Filter Topology MeasureTheory
open Foundation.Meta
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_SU2 R_SU2_div_id_strictAntiOn)
open Foundation.Rung2 (sqNorm3 sqDist3 sqNorm3_nonneg sqDist3_nonneg
  sqNorm3_eq_dotProduct sqNorm3_orth_invariant sqDist3_orth_translate_invariant
  orth_det_eq_one_or_neg_one)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_SU2
   alignedCliffordCLR_U1_existsUnique_iff alignedCliffordCLR_SU2_existsUnique_iff
   R_U1_div_id_strictAntiOn)
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
  (subcriticalDecayRate)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
  (LivingSolitonEmergencePackage K_vac B_bag)
open Foundation.Rung2.LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure
  (LivingMultiNucleonPackage)
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (realFrob frobNormSq stiefelProj horizGrad horizPrecondDir electronicEnergy fockOp
   realFrob_eq_trace_re realFrob_comm realFrob_add_left realFrob_add_right
   realFrob_sub_left realFrob_sub_right realFrob_neg_right
   realFrob_mul_left_adj realFrob_mul_right_adj
   frobNormSq_eq_sum_normSq frobNormSq_nonneg frobNormSq_eq_zero_iff
   stiefelProj_unitary_invariant stiefelProj_hermitian stiefelProj_idempotent
   horizPrecondDir_horizontal horizPrecondDir_tangent
   realFrob_grad_horizPrecondDir horiz_stationary_iff_brillouin
   horizPrecond_dissipation_zero_iff_brillouin electronicEnergy_hasDerivAt
   hasDerivAt_re_im_of_complex hasDerivAt_realFrob_pair
   module92_interval_closed_vs_open_clr_dichotomy
   LivingAtomicStiefelPackage derivedNuclearDeltaH
   canonical_living_atomic_stiefel_substrate_bridge
   canonical_living_atomic_stiefel_instantiation
   hydrogen_B1_living_atomic_transfer)

noncomputable section

/-! ##########################################################################################
    PART 1 — GENERALIZED LÖWDIN STIEFEL COHERENCE ASCENT, MOVING-BASIS TRANSPORT &
             GAUGE-INVARIANT MAYER VS. LÖWDIN–WIBERG BOND ORDERS
    ########################################################################################## -/

section GeneralizedLowdinStiefel

/-- Constructive Hermitian positive-definite Löwdin square root `T = S^{1/2}` via the spectral
decomposition of `S ≻ 0`. -/
def lowdinSqrt {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    Matrix (Fin M) (Fin M) ℂ :=
  let U : Matrix (Fin M) (Fin M) ℂ := hS.isHermitian.eigenvectorUnitary
  U * Matrix.diagonal (fun i => ((Real.sqrt (hS.isHermitian.eigenvalues i) : ℝ) : ℂ)) * Uᴴ

/-- Constructive Hermitian positive-definite Löwdin inverse square root `W = S^{-1/2}`. -/
def lowdinInvSqrt {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    Matrix (Fin M) (Fin M) ℂ :=
  let U : Matrix (Fin M) (Fin M) ℂ := hS.isHermitian.eigenvectorUnitary
  U * Matrix.diagonal (fun i => (((Real.sqrt (hS.isHermitian.eigenvalues i))⁻¹ : ℝ) : ℂ)) * Uᴴ

private lemma eigenvectorUnitary_mul_conjTranspose {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ}
    (hS : S.IsHermitian) :
    (hS.eigenvectorUnitary : Matrix (Fin M) (Fin M) ℂ) *
      (hS.eigenvectorUnitary : Matrix (Fin M) (Fin M) ℂ)ᴴ = 1 :=
  (Matrix.mem_unitaryGroup_iff.mp hS.eigenvectorUnitary.property)

private lemma conjTranspose_mul_eigenvectorUnitary {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ}
    (hS : S.IsHermitian) :
    (hS.eigenvectorUnitary : Matrix (Fin M) (Fin M) ℂ)ᴴ *
      (hS.eigenvectorUnitary : Matrix (Fin M) (Fin M) ℂ) = 1 :=
  (Matrix.mem_unitaryGroup_iff'.mp hS.eigenvectorUnitary.property)

private lemma diagonal_ofReal_conjTranspose {M : ℕ} (d : Fin M → ℝ) :
    (Matrix.diagonal (fun i => (d i : ℂ)))ᴴ = Matrix.diagonal (fun i => (d i : ℂ)) := by
  ext i j
  simp only [Matrix.conjTranspose_apply, Matrix.diagonal_apply]
  by_cases h : j = i
  · subst h; simp
  · have h' : i ≠ j := Ne.symm h
    simp [h, h']

lemma lowdinSqrt_hermitian {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    (lowdinSqrt hS)ᴴ = lowdinSqrt hS := by
  unfold lowdinSqrt
  simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
    diagonal_ofReal_conjTranspose, Matrix.mul_assoc]

lemma lowdinInvSqrt_hermitian {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    (lowdinInvSqrt hS)ᴴ = lowdinInvSqrt hS := by
  unfold lowdinInvSqrt
  simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose,
    diagonal_ofReal_conjTranspose, Matrix.mul_assoc]

lemma lowdinSqrt_sq {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    lowdinSqrt hS * lowdinSqrt hS = S := by
  unfold lowdinSqrt
  set U : Matrix (Fin M) (Fin M) ℂ := (hS.isHermitian.eigenvectorUnitary : Matrix (Fin M) (Fin M) ℂ)
  set D : Matrix (Fin M) (Fin M) ℂ :=
    Matrix.diagonal (fun i => ((Real.sqrt (hS.isHermitian.eigenvalues i) : ℝ) : ℂ))
  have hU' : Uᴴ * U = 1 := conjTranspose_mul_eigenvectorUnitary hS.isHermitian
  have hDD : D * D = Matrix.diagonal (fun i => ((hS.isHermitian.eigenvalues i : ℝ) : ℂ)) := by
    dsimp [D]
    rw [Matrix.diagonal_mul_diagonal]
    congr 1
    funext i
    have heig : 0 ≤ hS.isHermitian.eigenvalues i := (hS.eigenvalues_pos i).le
    exact_mod_cast Real.mul_self_sqrt heig
  have hspec : U * Matrix.diagonal (fun i => ((hS.isHermitian.eigenvalues i : ℝ) : ℂ)) * Uᴴ = S := by
    have h0 := hS.isHermitian.spectral_theorem.symm
    rw [Unitary.conjStarAlgAut_apply] at h0
    simpa [U, Matrix.mul_assoc, Function.comp_def, RCLike.ofReal_eq_complex_ofReal,
      Matrix.star_eq_conjTranspose] using h0
  calc (U * D * Uᴴ) * (U * D * Uᴴ)
      = U * D * (Uᴴ * U) * D * Uᴴ := by simp [Matrix.mul_assoc]
    _ = U * (D * D) * Uᴴ := by rw [hU', Matrix.mul_one]; simp [Matrix.mul_assoc]
    _ = U * Matrix.diagonal (fun i => ((hS.isHermitian.eigenvalues i : ℝ) : ℂ)) * Uᴴ := by
        rw [hDD]
    _ = S := hspec

lemma lowdinSqrt_mul_invSqrt {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    lowdinSqrt hS * lowdinInvSqrt hS = 1 := by
  unfold lowdinSqrt lowdinInvSqrt
  dsimp only
  set U : Matrix (Fin M) (Fin M) ℂ := (hS.isHermitian.eigenvectorUnitary : Matrix (Fin M) (Fin M) ℂ)
  set D1 : Matrix (Fin M) (Fin M) ℂ :=
    Matrix.diagonal (fun i => ((Real.sqrt (hS.isHermitian.eigenvalues i) : ℝ) : ℂ))
  set D2 : Matrix (Fin M) (Fin M) ℂ :=
    Matrix.diagonal (fun i => (((Real.sqrt (hS.isHermitian.eigenvalues i))⁻¹ : ℝ) : ℂ))
  have hU : U * Uᴴ = 1 := eigenvectorUnitary_mul_conjTranspose hS.isHermitian
  have hU' : Uᴴ * U = 1 := conjTranspose_mul_eigenvectorUnitary hS.isHermitian
  have hdiag : D1 * D2 = 1 := by
    dsimp [D1, D2]
    rw [Matrix.diagonal_mul_diagonal]
    have hfun : (fun i =>
        ((Real.sqrt (hS.isHermitian.eigenvalues i) : ℝ) : ℂ) *
        (((Real.sqrt (hS.isHermitian.eigenvalues i))⁻¹ : ℝ) : ℂ)) = fun _ => (1 : ℂ) := by
      funext i
      have hpos : Real.sqrt (hS.isHermitian.eigenvalues i) ≠ 0 :=
        (Real.sqrt_pos.mpr (hS.eigenvalues_pos i)).ne'
      exact_mod_cast mul_inv_cancel₀ hpos
    rw [hfun, Matrix.diagonal_one]
  calc (U * D1 * Uᴴ) * (U * D2 * Uᴴ)
      = U * D1 * (Uᴴ * U) * D2 * Uᴴ := by simp [Matrix.mul_assoc]
    _ = U * (D1 * D2) * Uᴴ := by rw [hU', Matrix.mul_one]; simp [Matrix.mul_assoc]
    _ = U * 1 * Uᴴ := by rw [hdiag]
    _ = 1 := by rw [Matrix.mul_one, hU]

lemma lowdinInvSqrt_mul_sqrt {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    lowdinInvSqrt hS * lowdinSqrt hS = 1 := by
  have h := congrArg Matrix.conjTranspose (lowdinSqrt_mul_invSqrt hS)
  rw [Matrix.conjTranspose_mul, lowdinInvSqrt_hermitian hS, lowdinSqrt_hermitian hS,
    Matrix.conjTranspose_one] at h
  exact h

lemma lowdinInvSqrt_sq {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) :
    lowdinInvSqrt hS * lowdinInvSqrt hS = S⁻¹ := by
  have hmul : (lowdinInvSqrt hS * lowdinInvSqrt hS) * S = 1 := by
    calc (lowdinInvSqrt hS * lowdinInvSqrt hS) * S
        = lowdinInvSqrt hS * lowdinInvSqrt hS * (lowdinSqrt hS * lowdinSqrt hS) := by
            rw [lowdinSqrt_sq hS]
      _ = lowdinInvSqrt hS * (lowdinInvSqrt hS * lowdinSqrt hS) * lowdinSqrt hS := by
            simp [Matrix.mul_assoc]
      _ = 1 := by rw [lowdinInvSqrt_mul_sqrt hS, Matrix.mul_one, lowdinInvSqrt_mul_sqrt hS]
  exact (Matrix.inv_eq_left_inv hmul).symm

/-- Exact Löwdin orthonormality equivalence: `Xᴴ S X = 1 ↔ (S^{1/2} X)ᴴ (S^{1/2} X) = 1`. -/
theorem lowdin_stiefel_iff {M N : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    (X : Matrix (Fin M) (Fin N) ℂ) :
    Xᴴ * S * X = 1 ↔ (lowdinSqrt hS * X)ᴴ * (lowdinSqrt hS * X) = 1 := by
  have hEq : (lowdinSqrt hS * X)ᴴ * (lowdinSqrt hS * X) = Xᴴ * S * X := by
    calc (lowdinSqrt hS * X)ᴴ * (lowdinSqrt hS * X)
        = Xᴴ * (lowdinSqrt hS)ᴴ * (lowdinSqrt hS * X) := by rw [Matrix.conjTranspose_mul]
      _ = Xᴴ * (lowdinSqrt hS * lowdinSqrt hS) * X := by
            rw [lowdinSqrt_hermitian]; simp [Matrix.mul_assoc]
      _ = Xᴴ * S * X := by rw [lowdinSqrt_sq hS]
  rw [hEq]

/-- Exact Löwdin projector identities: when `Xᴴ S X = 1`, `P = X Xᴴ` and `D = T P T` satisfy
`P S P = P`, `(P S)² = P S`, `D² = D`, and `Dᴴ = D`. -/
theorem lowdin_projector_identities {M N : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    {X : Matrix (Fin M) (Fin N) ℂ} (hX : Xᴴ * S * X = 1) :
    let T := lowdinSqrt hS
    let P := stiefelProj X
    let D := T * P * T
    P * S * P = P ∧ (P * S) * (P * S) = P * S ∧ D * D = D ∧ Dᴴ = D := by
  intro T P D
  have hY : (T * X)ᴴ * (T * X) = 1 := (lowdin_stiefel_iff hS X).mp hX
  have hPSP : P * S * P = P := by
    dsimp [P, stiefelProj]
    calc (X * Xᴴ) * S * (X * Xᴴ)
        = X * (Xᴴ * S * X) * Xᴴ := by simp [Matrix.mul_assoc]
      _ = X * Xᴴ := by rw [hX, Matrix.mul_one]
  have hPS2 : (P * S) * (P * S) = P * S := by
    calc (P * S) * (P * S) = (P * S * P) * S := by simp [Matrix.mul_assoc]
      _ = P * S := by rw [hPSP]
  have hD_eq : D = stiefelProj (T * X) := by
    simp [D, P, T, stiefelProj, Matrix.conjTranspose_mul, lowdinSqrt_hermitian, Matrix.mul_assoc]
  have hD2 : D * D = D := by
    rw [hD_eq]
    exact stiefelProj_idempotent hY
  have hDh : Dᴴ = D := by
    rw [hD_eq]
    exact stiefelProj_hermitian (T * X)
  exact ⟨hPSP, hPS2, hD2, hDh⟩

/-- Exact `S`-metric inner-product isometry: `Re Tr(Vᴴ S U) = Re Tr((T V)ᴴ (T U))`. -/
theorem lowdin_metric_isometry {M N : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    (U V : Matrix (Fin M) (Fin N) ℂ) :
    realFrob V (S * U) = realFrob (lowdinSqrt hS * V) (lowdinSqrt hS * U) := by
  rw [realFrob_mul_left_adj, lowdinSqrt_hermitian, ← Matrix.mul_assoc, lowdinSqrt_sq hS]

/-- Transported one-body operator `h̃ = W h W`. -/
def lowdinTransportOp {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    (A : Matrix (Fin M) (Fin M) ℂ) : Matrix (Fin M) (Fin M) ℂ :=
  lowdinInvSqrt hS * A * lowdinInvSqrt hS

/-- Transported real-linear interaction operator `L̃(D) = W L(W D W) W`. -/
def lowdinTransportLin {M : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    (L : Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ) :
    Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ where
  toFun D := lowdinInvSqrt hS * L (lowdinInvSqrt hS * D * lowdinInvSqrt hS) * lowdinInvSqrt hS
  map_add' A B := by
    simp only [Matrix.mul_add, Matrix.add_mul, map_add]
  map_smul' r A := by
    have hsm : lowdinInvSqrt hS * (r • A) * lowdinInvSqrt hS =
        r • (lowdinInvSqrt hS * A * lowdinInvSqrt hS) := by
      simp
    rw [hsm, map_smul]
    simp

lemma electronicEnergy_lowdin_eq {M N : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    (h : Matrix (Fin M) (Fin M) ℂ)
    (L : Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ)
    (X : Matrix (Fin M) (Fin N) ℂ) :
    electronicEnergy h L X =
      electronicEnergy (lowdinTransportOp hS h) (lowdinTransportLin hS L) (lowdinSqrt hS * X) := by
  set T := lowdinSqrt hS
  set W := lowdinInvSqrt hS
  have hWT : W * T = 1 := lowdinInvSqrt_mul_sqrt hS
  have hWh : Wᴴ = W := lowdinInvSqrt_hermitian hS
  have hTh : Tᴴ = T := lowdinSqrt_hermitian hS
  have hP : W * stiefelProj (T * X) * W = stiefelProj X := by
    unfold stiefelProj
    rw [Matrix.conjTranspose_mul, hTh]
    calc W * (T * X * (Xᴴ * T)) * W
        = (W * T) * X * Xᴴ * (T * W) := by simp [Matrix.mul_assoc]
      _ = X * Xᴴ := by rw [hWT, lowdinSqrt_mul_invSqrt hS, Matrix.one_mul, Matrix.mul_one]
  have h1 : realFrob (lowdinTransportOp hS h) (stiefelProj (T * X)) =
      realFrob h (stiefelProj X) := by
    unfold lowdinTransportOp
    rw [Matrix.mul_assoc, realFrob_mul_left_adj, hWh, realFrob_comm,
      realFrob_mul_right_adj, hWh, realFrob_comm, hP]
  have h2 : realFrob (stiefelProj (T * X)) (lowdinTransportLin hS L (stiefelProj (T * X))) =
      realFrob (stiefelProj X) (L (stiefelProj X)) := by
    dsimp [lowdinTransportLin]
    rw [hP, realFrob_comm, Matrix.mul_assoc, realFrob_mul_left_adj, hWh,
      realFrob_comm, realFrob_mul_right_adj, hWh, hP, realFrob_comm]
  unfold electronicEnergy
  rw [h1, h2]

/-- Generalized Brillouin / Roothaan stationarity equivalence:
`(1 - Y Yᴴ) (W F W) Y = 0 ↔ F X = S X (Xᴴ F X)` for `Y = S^{1/2} X`, `Xᴴ S X = 1`. -/
theorem lowdin_horiz_stationary_iff_roothaan {M N : ℕ}
    {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    {X : Matrix (Fin M) (Fin N) ℂ}
    (F : Matrix (Fin M) (Fin M) ℂ) :
    horizGrad (lowdinSqrt hS * X) (lowdinTransportOp hS F * (lowdinSqrt hS * X)) = 0 ↔
      F * X = S * X * (Xᴴ * F * X) := by
  set T := lowdinSqrt hS
  set W := lowdinInvSqrt hS
  have hTW : T * W = 1 := lowdinSqrt_mul_invSqrt hS
  have hWT : W * T = 1 := lowdinInvSqrt_mul_sqrt hS
  have hTh : Tᴴ = T := lowdinSqrt_hermitian hS
  have hTT : T * T = S := lowdinSqrt_sq hS
  have hsimp : horizGrad (T * X) (lowdinTransportOp hS F * (T * X)) =
      W * (F * X - S * X * (Xᴴ * F * X)) := by
    unfold horizGrad stiefelProj lowdinTransportOp
    rw [Matrix.sub_mul, Matrix.one_mul, Matrix.conjTranspose_mul, hTh]
    have hL : W * F * W * (T * X) = W * (F * X) := by
      calc W * F * W * (T * X)
          = W * F * (W * T) * X := by simp [Matrix.mul_assoc]
        _ = W * (F * X) := by rw [hWT, Matrix.mul_one, Matrix.mul_assoc]
    have hR : T * X * (Xᴴ * T) * (W * F * W * (T * X)) = W * (S * X * (Xᴴ * F * X)) := by
      rw [hL]
      calc T * X * (Xᴴ * T) * (W * (F * X))
          = T * X * (Xᴴ * (T * W) * F * X) := by simp [Matrix.mul_assoc]
        _ = T * X * (Xᴴ * F * X) := by rw [hTW, Matrix.mul_one]
        _ = (W * T) * (T * X * (Xᴴ * F * X)) := by rw [hWT, Matrix.one_mul]
        _ = W * ((T * T) * X * (Xᴴ * F * X)) := by simp [Matrix.mul_assoc]
        _ = W * (S * X * (Xᴴ * F * X)) := by rw [hTT]
    rw [hR, hL, ← Matrix.mul_sub]
  rw [hsimp]
  constructor
  · intro h0
    have := congrArg (fun A => T * A) h0
    rw [← Matrix.mul_assoc, hTW, Matrix.one_mul, Matrix.mul_zero] at this
    exact sub_eq_zero.mp this
  · intro hRooth
    rw [hRooth, sub_self, Matrix.mul_zero]

/-- **Constructive Generalized Overlap-Metric Stiefel Coherence Ascent (`dI/dt ≤ 0`):**
for fixed `S ≻ 0`, transported Fock operator `F̃ = W F W`, `Y = T X`, `G = (1 - Y Yᴴ) F̃ Y`,
preconditioned horizontal flow `Y' = -(1 - Y Yᴴ) A⁻¹ (1 - Y Yᴴ) F̃ Y`, `X' = W Y'`,
proves exact `HasDerivAt` with `d/dt E(X(t)) = -2 ⟨G, A⁻¹ G⟩_F ≤ 0`, vanishing (when
`A⁻¹` is strictly positive) iff generalized Roothaan stationarity `F X = S X (Xᴴ F X)` holds. -/
theorem lowdin_precond_stiefel_ascent {M N : ℕ}
    {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    (h : Matrix (Fin M) (Fin M) ℂ) (hh : hᴴ = h)
    (L : Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ)
    (hLherm : ∀ P, Pᴴ = P → (L P)ᴴ = L P)
    (hLsa : ∀ A B, realFrob A (L B) = realFrob (L A) B)
    (Ainv : Matrix (Fin M) (Fin M) ℂ)
    (hAnn : ∀ V : Matrix (Fin M) (Fin N) ℂ, 0 ≤ realFrob V (Ainv * V))
    {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {t : ℝ}
    (hX_orth : (X t)ᴴ * S * X t = 1)
    (hX_deriv : ∀ i a, HasDerivAt (fun τ => X τ i a)
      ((-(lowdinInvSqrt hS *
        horizPrecondDir Ainv (lowdinSqrt hS * X t)
          (lowdinTransportOp hS (fockOp h L (stiefelProj (X t))) * (lowdinSqrt hS * X t)))) i a) t) :
    let Yt := lowdinSqrt hS * X t
    let Ft := fockOp h L (stiefelProj (X t))
    let G := horizGrad Yt (lowdinTransportOp hS Ft * Yt)
    HasDerivAt (fun τ => electronicEnergy h L (X τ)) (-2 * realFrob G (Ainv * G)) t ∧
    -2 * realFrob G (Ainv * G) ≤ 0 ∧
    ((∀ V : Matrix (Fin M) (Fin N) ℂ, V ≠ 0 → 0 < realFrob V (Ainv * V)) →
      (-2 * realFrob G (Ainv * G) = 0 ↔ Ft * X t = S * X t * ((X t)ᴴ * Ft * X t))) := by
  intro Yt Ft G
  set T := lowdinSqrt hS
  set W := lowdinInvSqrt hS
  have hTW : T * W = 1 := lowdinSqrt_mul_invSqrt hS
  have hWT : W * T = 1 := lowdinInvSqrt_mul_sqrt hS
  have hWh : Wᴴ = W := lowdinInvSqrt_hermitian hS
  have hTh : Tᴴ = T := lowdinSqrt_hermitian hS
  let Y : ℝ → Matrix (Fin M) (Fin N) ℂ := fun τ => T * X τ
  let Y' : Matrix (Fin M) (Fin N) ℂ :=
    -(horizPrecondDir Ainv Yt (lowdinTransportOp hS Ft * Yt))
  have hY_deriv : ∀ i a, HasDerivAt (fun τ => Y τ i a) (Y' i a) t := by
    intro i a
    have hsum : HasDerivAt
        (fun τ => ∑ k : Fin M, T i k * X τ k a)
        (∑ k : Fin M, T i k * (-(W * horizPrecondDir Ainv Yt (lowdinTransportOp hS Ft * Yt))) k a) t :=
      HasDerivAt.fun_sum fun k _ => (hX_deriv k a).const_mul (T i k)
    convert hsum using 1
    have hTWmul : T * (-(W * horizPrecondDir Ainv Yt (lowdinTransportOp hS Ft * Yt))) = Y' := by
      dsimp [Y']
      rw [Matrix.mul_neg, ← Matrix.mul_assoc, hTW, Matrix.one_mul]
    rw [← hTWmul]
    simp [Matrix.mul_apply]
  have hh_tilde : (lowdinTransportOp hS h)ᴴ = lowdinTransportOp hS h := by
    unfold lowdinTransportOp
    simp only [Matrix.conjTranspose_mul, lowdinInvSqrt_hermitian, hh, Matrix.mul_assoc]
  have hL_tilde_herm : ∀ D, Dᴴ = D → (lowdinTransportLin hS L D)ᴴ = lowdinTransportLin hS L D := by
    intro D hD
    dsimp [lowdinTransportLin]
    have hWDW : (lowdinInvSqrt hS * D * lowdinInvSqrt hS)ᴴ =
        lowdinInvSqrt hS * D * lowdinInvSqrt hS := by
      simp only [Matrix.conjTranspose_mul, lowdinInvSqrt_hermitian, hD, Matrix.mul_assoc]
    have hLW : (L (lowdinInvSqrt hS * D * lowdinInvSqrt hS))ᴴ =
        L (lowdinInvSqrt hS * D * lowdinInvSqrt hS) := hLherm _ hWDW
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, lowdinInvSqrt_hermitian, hLW,
      ← Matrix.mul_assoc]
  have hL_tilde_sa : ∀ A B, realFrob A (lowdinTransportLin hS L B) =
      realFrob (lowdinTransportLin hS L A) B := by
    intro A B
    dsimp [lowdinTransportLin]
    have h1 : realFrob A (W * L (W * B * W) * W) = realFrob (W * A * W) (L (W * B * W)) := by
      rw [realFrob_comm, Matrix.mul_assoc, realFrob_mul_left_adj, hWh, realFrob_comm,
        realFrob_mul_right_adj, hWh]
    have h2 : realFrob (W * L (W * A * W) * W) B = realFrob (L (W * A * W)) (W * B * W) := by
      rw [Matrix.mul_assoc, realFrob_mul_left_adj, hWh, realFrob_comm,
        realFrob_mul_right_adj, hWh, realFrob_comm]
    rw [h1, h2, hLsa]
  have hF_tilde_eq :
      fockOp (lowdinTransportOp hS h) (lowdinTransportLin hS L) (stiefelProj Yt) =
        lowdinTransportOp hS Ft := by
    have hP : W * stiefelProj Yt * W = stiefelProj (X t) := by
      dsimp [Yt, stiefelProj]
      rw [Matrix.conjTranspose_mul, hTh]
      calc W * (T * X t * ((X t)ᴴ * T)) * W
          = (W * T) * X t * (X t)ᴴ * (T * W) := by simp [Matrix.mul_assoc]
        _ = X t * (X t)ᴴ := by rw [hWT, hTW, Matrix.one_mul, Matrix.mul_one]
    dsimp [Ft, fockOp, lowdinTransportOp, lowdinTransportLin]
    rw [hP, Matrix.mul_add, Matrix.add_mul]
  have hE_deriv0 := electronicEnergy_hasDerivAt (lowdinTransportOp hS h) hh_tilde
    (lowdinTransportLin hS L) hL_tilde_herm hL_tilde_sa hY_deriv
  have hE_eq : (fun τ => electronicEnergy h L (X τ)) =
      (fun τ => electronicEnergy (lowdinTransportOp hS h) (lowdinTransportLin hS L) (Y τ)) := by
    funext τ
    exact electronicEnergy_lowdin_eq hS h L (X τ)
  rw [hF_tilde_eq] at hE_deriv0
  have hval : 2 * realFrob (lowdinTransportOp hS Ft * Yt) Y' = -2 * realFrob G (Ainv * G) := by
    dsimp [Y', G]
    rw [realFrob_neg_right, realFrob_grad_horizPrecondDir]
    ring
  rw [hval] at hE_deriv0
  rw [← hE_eq] at hE_deriv0
  refine ⟨hE_deriv0, by linarith [hAnn G], ?_⟩
  intro hApos
  have hY_orth : Ytᴴ * Yt = 1 := (lowdin_stiefel_iff hS (X t)).mp hX_orth
  have hbrill := horizPrecond_dissipation_zero_iff_brillouin hY_orth
    (lowdinTransportOp hS Ft) Ainv hApos
  rw [hbrill, ← horiz_stationary_iff_brillouin hY_orth (lowdinTransportOp hS Ft)]
  exact lowdin_horiz_stationary_iff_roothaan hS Ft

/-- **Critical Moving-Basis Metric-Transport Identity:**
along any differentiable curve `(X(t), S(t))` preserving `X(t)ᴴ S(t) X(t) = 1`, the entrywise
derivative obeys `X'ᴴ S X + Xᴴ S' X + Xᴴ S X' = 0`. A pure fixed-`S` tangent violates this by
`Xᴴ S' X`, whereas adding `X_transport = -(1/2) S⁻¹ S' X` (for Hermitian `S, S'`) restores
metric-orthonormality identically. -/
theorem moving_basis_metric_transport_law {M N : ℕ}
    {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {X' : Matrix (Fin M) (Fin N) ℂ}
    {S : ℝ → Matrix (Fin M) (Fin M) ℂ} {S' : Matrix (Fin M) (Fin M) ℂ} {t : ℝ}
    (hX : ∀ i a, HasDerivAt (fun τ => X τ i a) (X' i a) t)
    (hS : ∀ i j, HasDerivAt (fun τ => S τ i j) (S' i j) t)
    (horth : ∀ τ, (X τ)ᴴ * S τ * X τ = 1) :
    (X'ᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * X' = 0) ∧
    ((S t).PosDef → (S')ᴴ = S' →
      let Xtr : Matrix (Fin M) (Fin N) ℂ := -(((1 / 2 : ℝ) : ℂ) • ((S t)⁻¹ * S' * X t))
      Xtrᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * Xtr = 0) := by
  constructor
  · ext a b
    have hconst : ∀ τ, ((X τ)ᴴ * S τ * X τ) a b = (1 : Matrix (Fin N) (Fin N) ℂ) a b := fun τ => by
      rw [horth τ]
    have hzero : HasDerivAt (fun τ => (((X τ)ᴴ * S τ * X τ) a b).re) 0 t ∧
        HasDerivAt (fun τ => (((X τ)ᴴ * S τ * X τ) a b).im) 0 t := by
      simp_rw [hconst]
      exact ⟨hasDerivAt_const t _, hasDerivAt_const t _⟩
    have hprod :
        HasDerivAt (fun τ => (((X τ)ᴴ * S τ * X τ) a b).re)
          ((X'ᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * X') a b).re t ∧
        HasDerivAt (fun τ => (((X τ)ᴴ * S τ * X τ) a b).im)
          ((X'ᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * X') a b).im t := by
      have hreX : ∀ i k, HasDerivAt (fun τ => (X τ i k).re) (X' i k).re t :=
        fun i k => (hasDerivAt_re_im_of_complex (hX i k)).1
      have himX : ∀ i k, HasDerivAt (fun τ => (X τ i k).im) (X' i k).im t :=
        fun i k => (hasDerivAt_re_im_of_complex (hX i k)).2
      have hreS : ∀ i j, HasDerivAt (fun τ => (S τ i j).re) (S' i j).re t :=
        fun i j => (hasDerivAt_re_im_of_complex (hS i j)).1
      have himS : ∀ i j, HasDerivAt (fun τ => (S τ i j).im) (S' i j).im t :=
        fun i j => (hasDerivAt_re_im_of_complex (hS i j)).2
      have hSX : ∀ i,
          HasDerivAt (fun τ => ((S τ * X τ) i b).re) ((S' * X t + S t * X') i b).re t ∧
          HasDerivAt (fun τ => ((S τ * X τ) i b).im) ((S' * X t + S t * X') i b).im t := by
        intro i
        constructor
        · have hd := HasDerivAt.fun_sum fun j (_ : j ∈ Finset.univ) =>
            ((hreS i j).mul (hreX j b)).sub ((himS i j).mul (himX j b))
          convert hd using 1
          · ext τ
            simp only [Matrix.mul_apply, Complex.re_sum, Complex.mul_re, Pi.sub_apply, Pi.mul_apply]
          · simp only [Matrix.add_apply, Matrix.mul_apply, Complex.add_re, Complex.re_sum,
              Complex.mul_re]
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun j _ => by ring
        · have hd := HasDerivAt.fun_sum fun j (_ : j ∈ Finset.univ) =>
            ((hreS i j).mul (himX j b)).add ((himS i j).mul (hreX j b))
          convert hd using 1
          · ext τ
            simp only [Matrix.mul_apply, Complex.im_sum, Complex.mul_im, Pi.add_apply, Pi.mul_apply]
          · simp only [Matrix.add_apply, Matrix.mul_apply, Complex.add_im, Complex.im_sum,
              Complex.mul_im]
            rw [← Finset.sum_add_distrib]
            refine Finset.sum_congr rfl fun j _ => by ring
      constructor
      · have hd := HasDerivAt.fun_sum fun i (_ : i ∈ Finset.univ) =>
          ((hreX i a).mul (hSX i).1).add ((himX i a).mul (hSX i).2)
        convert hd using 1
        · ext τ
          rw [Matrix.mul_assoc]
          simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.re_sum,
            Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im,
            Pi.add_apply, Pi.mul_apply]
          refine Finset.sum_congr rfl fun i _ => by ring
        · have hfactor : X'ᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * X' =
              X'ᴴ * (S t * X t) + (X t)ᴴ * (S' * X t + S t * X') := by
            simp [Matrix.mul_add, Matrix.mul_assoc, add_assoc]
          rw [hfactor]
          simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
            Complex.add_re, Complex.re_sum, Complex.mul_re, Complex.star_def, Complex.conj_re,
            Complex.conj_im]
          rw [← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun i _ => by ring
      · have hd := HasDerivAt.fun_sum fun i (_ : i ∈ Finset.univ) =>
          ((hreX i a).mul (hSX i).2).sub ((himX i a).mul (hSX i).1)
        convert hd using 1
        · ext τ
          rw [Matrix.mul_assoc]
          simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.im_sum,
            Complex.mul_im, Complex.star_def, Complex.conj_re, Complex.conj_im,
            Pi.sub_apply, Pi.mul_apply]
          refine Finset.sum_congr rfl fun i _ => by ring
        · have hfactor : X'ᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * X' =
              X'ᴴ * (S t * X t) + (X t)ᴴ * (S' * X t + S t * X') := by
            simp [Matrix.mul_add, Matrix.mul_assoc, add_assoc]
          rw [hfactor]
          simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.conjTranspose_apply,
            Complex.add_im, Complex.im_sum, Complex.mul_im, Complex.star_def, Complex.conj_re,
            Complex.conj_im]
          rw [← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun i _ => by ring
    apply Complex.ext
    · exact hprod.1.unique hzero.1
    · exact hprod.2.unique hzero.2
  · intro hSpd hS'h Xtr
    have hSinv_h : ((S t)⁻¹)ᴴ = (S t)⁻¹ := by
      rw [← lowdinInvSqrt_sq hSpd, Matrix.conjTranspose_mul, lowdinInvSqrt_hermitian]
    have hS_inv_mul : S t * (S t)⁻¹ = 1 := by
      calc S t * (S t)⁻¹
          = (lowdinSqrt hSpd * lowdinSqrt hSpd) * (lowdinInvSqrt hSpd * lowdinInvSqrt hSpd) := by
              rw [lowdinSqrt_sq hSpd, lowdinInvSqrt_sq hSpd]
        _ = lowdinSqrt hSpd * (lowdinSqrt hSpd * lowdinInvSqrt hSpd) * lowdinInvSqrt hSpd := by
              simp [Matrix.mul_assoc]
        _ = 1 := by rw [lowdinSqrt_mul_invSqrt hSpd, Matrix.mul_one, lowdinSqrt_mul_invSqrt hSpd]
    have hinv_S_mul : (S t)⁻¹ * S t = 1 := by
      calc (S t)⁻¹ * S t
          = (lowdinInvSqrt hSpd * lowdinInvSqrt hSpd) * (lowdinSqrt hSpd * lowdinSqrt hSpd) := by
              rw [lowdinSqrt_sq hSpd, lowdinInvSqrt_sq hSpd]
        _ = lowdinInvSqrt hSpd * (lowdinInvSqrt hSpd * lowdinSqrt hSpd) * lowdinSqrt hSpd := by
              simp [Matrix.mul_assoc]
        _ = 1 := by rw [lowdinInvSqrt_mul_sqrt hSpd, Matrix.mul_one, lowdinInvSqrt_mul_sqrt hSpd]
    have h1 : Xtrᴴ * S t * X t = -(((1 / 2 : ℝ) : ℂ) • ((X t)ᴴ * S' * X t)) := by
      dsimp [Xtr]
      rw [Matrix.conjTranspose_neg, Matrix.conjTranspose_smul,
        Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, hS'h, hSinv_h]
      simp only [Matrix.neg_mul, Matrix.smul_mul, Matrix.mul_assoc]
      rw [← Matrix.mul_assoc ((S t)⁻¹) (S t) (X t), hinv_S_mul, Matrix.one_mul]
      ext a b
      simp
    have h2 : (X t)ᴴ * S t * Xtr = -(((1 / 2 : ℝ) : ℂ) • ((X t)ᴴ * S' * X t)) := by
      dsimp [Xtr]
      simp only [Matrix.mul_neg, Matrix.mul_smul, Matrix.mul_assoc]
      rw [← Matrix.mul_assoc (S t) ((S t)⁻¹) (S' * X t), hS_inv_mul, Matrix.one_mul]
    rw [h1, h2]
    ext a b
    simp only [Matrix.add_apply, Matrix.neg_apply, Matrix.smul_apply, Matrix.zero_apply,
      smul_eq_mul]
    push_cast
    ring

/-- Mayer nonorthogonal bond-order index `B^M_{AB} = Re Tr[(maskA (P S) maskB)(maskB (P S) maskA)]`. -/
def mayerBondOrder {M : ℕ} (maskA maskB P S : Matrix (Fin M) (Fin M) ℂ) : ℝ :=
  (((maskA * (P * S) * maskB) * (maskB * (P * S) * maskA)).trace).re

/-- Löwdin-orthogonalized Wiberg bond-order index `B^W_{AB} = ‖maskA D maskB‖_F² ≥ 0`
(valid for any correlated fractional-occupation orthogonal density `D`, without assuming `D² = D`). -/
def wibergLowdinBondOrder {M : ℕ} (maskA maskB D : Matrix (Fin M) (Fin M) ℂ) : ℝ :=
  frobNormSq (maskA * D * maskB)

/-- For Hermitian `D` and Hermitian masks, `wibergLowdinBondOrder` equals the cyclic trace
`Re Tr[(maskA D maskB)(maskB D maskA)]`. -/
lemma wibergLowdinBondOrder_eq_trace_re {M : ℕ} {maskA maskB D : Matrix (Fin M) (Fin M) ℂ}
    (hA : maskAᴴ = maskA) (hB : maskBᴴ = maskB) (hD : Dᴴ = D) :
    wibergLowdinBondOrder maskA maskB D =
      (((maskA * D * maskB) * (maskB * D * maskA)).trace).re := by
  unfold wibergLowdinBondOrder frobNormSq
  rw [realFrob_eq_trace_re]
  have hconj : (maskA * D * maskB)ᴴ = maskB * D * maskA := by
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_mul, hB, hD, hA, Matrix.mul_assoc]
  rw [hconj, Matrix.trace_mul_comm]

/-- Both Mayer and Löwdin–Wiberg bond orders are strictly `U(N)` occupied-orbital gauge invariant,
and `wibergLowdinBondOrder` is unconditionally nonnegative (including correlated fractional `D`). -/
theorem bond_order_unitary_invariance_and_nonneg {M N : ℕ}
    {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
    (maskA maskB : Matrix (Fin M) (Fin M) ℂ)
    (X : Matrix (Fin M) (Fin N) ℂ) (U : Matrix (Fin N) (Fin N) ℂ) (hU : U * Uᴴ = 1) :
    mayerBondOrder maskA maskB (stiefelProj (X * U)) S =
      mayerBondOrder maskA maskB (stiefelProj X) S ∧
    wibergLowdinBondOrder maskA maskB (lowdinSqrt hS * stiefelProj (X * U) * lowdinSqrt hS) =
      wibergLowdinBondOrder maskA maskB (lowdinSqrt hS * stiefelProj X * lowdinSqrt hS) ∧
    ∀ D : Matrix (Fin M) (Fin M) ℂ, 0 ≤ wibergLowdinBondOrder maskA maskB D := by
  refine ⟨?_, ?_, fun D => frobNormSq_nonneg _⟩
  · rw [stiefelProj_unitary_invariant X U hU]
  · rw [stiefelProj_unitary_invariant X U hU]

/-- **Concrete Sign-Separation Witness (Mayer vs. Löwdin–Wiberg):**
for `S = [[1, 1/2], [1/2, 1]] ≻ 0` and real normalized orbital `x ∝ (1, -3/10)` (`xᵀ S x = 1`),
the nonorthogonal Mayer bond order is strictly NEGATIVE (`-510 / 6241 < 0`), proving Mayer
and nonnegative Löwdin–Wiberg (`≥ 0`) must never be conflated. -/
theorem mayer_negative_sign_witness :
    ∃ (S : Matrix (Fin 2) (Fin 2) ℂ) (X : Matrix (Fin 2) (Fin 1) ℂ)
      (maskA maskB : Matrix (Fin 2) (Fin 2) ℂ),
      S.PosDef ∧ Xᴴ * S * X = 1 ∧
      mayerBondOrder maskA maskB (stiefelProj X) S < 0 := by
  let S : Matrix (Fin 2) (Fin 2) ℂ :=
    Matrix.of ![![(1 : ℂ), ((1 / 2 : ℝ) : ℂ)], ![((1 / 2 : ℝ) : ℂ), (1 : ℂ)]]
  let normSq : ℝ := 79 / 100
  let s_inv : ℝ := (Real.sqrt normSq)⁻¹
  let X : Matrix (Fin 2) (Fin 1) ℂ :=
    Matrix.of ![![(s_inv : ℂ)], ![((-(3 / 10 : ℝ) * s_inv : ℝ) : ℂ)]]
  let maskA : Matrix (Fin 2) (Fin 2) ℂ := Matrix.of ![![1, 0], ![0, 0]]
  let maskB : Matrix (Fin 2) (Fin 2) ℂ := Matrix.of ![![0, 0], ![0, 1]]
  have hnorm_pos : 0 < normSq := by norm_num [normSq]
  have hS_herm : S.IsHermitian := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [S, Matrix.conjTranspose_apply]
  have hS_pd : S.PosDef := by
    rw [Matrix.posDef_iff_dotProduct_mulVec]
    refine ⟨hS_herm, fun v hv => ?_⟩
    have hre : (star v ⬝ᵥ S *ᵥ v) =
        (((3 / 4 : ℝ) * Complex.normSq (v 0) +
          Complex.normSq (((1 / 2 : ℝ) : ℂ) * v 0 + v 1) : ℝ) : ℂ) := by
      simp only [dotProduct, Matrix.mulVec, Fin.sum_univ_two, S, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, Pi.star_apply,
        Complex.normSq_apply]
      apply Complex.ext <;>
        simp [Complex.add_re, Complex.add_im, Complex.mul_re, Complex.mul_im,
          Complex.conj_re, Complex.conj_im] <;> ring
    rw [hre]
    have hpos : 0 < (3 / 4 : ℝ) * Complex.normSq (v 0) +
        Complex.normSq (((1 / 2 : ℝ) : ℂ) * v 0 + v 1) := by
      have h0 : 0 ≤ Complex.normSq (v 0) := Complex.normSq_nonneg _
      have h1 : 0 ≤ Complex.normSq (((1 / 2 : ℝ) : ℂ) * v 0 + v 1) := Complex.normSq_nonneg _
      by_contra hle
      push Not at hle
      have hv0 : v 0 = 0 := Complex.normSq_eq_zero.mp (by linarith)
      have hv1 : ((1 / 2 : ℝ) : ℂ) * v 0 + v 1 = 0 := Complex.normSq_eq_zero.mp (by linarith)
      rw [hv0, mul_zero, zero_add] at hv1
      apply hv
      funext i; fin_cases i <;> assumption
    exact_mod_cast hpos
  have hs2 : s_inv * s_inv = 100 / 79 := by
    dsimp [s_inv, normSq]
    rw [← mul_inv, Real.mul_self_sqrt (by norm_num)]
    norm_num
  have hX0 : X 0 0 = (s_inv : ℂ) := rfl
  have hX1 : X 1 0 = ((-(3 / 10 : ℝ) * s_inv : ℝ) : ℂ) := rfl
  have hX_orth : Xᴴ * S * X = 1 := by
    ext i j
    fin_cases i; fin_cases j
    change ∑ k : Fin 2, (∑ l : Fin 2, star (X l 0) * S l k) * X k 0 = 1
    simp only [Fin.sum_univ_two, hX0, hX1, S, Matrix.of_apply, Matrix.cons_val_zero,
      Matrix.cons_val_one, Complex.star_def, Complex.conj_ofReal]
    have hreal : (((s_inv : ℂ) * 1 + ((-(3 / 10 : ℝ) * s_inv : ℝ) : ℂ) * ((1 / 2 : ℝ) : ℂ)) * (s_inv : ℂ) +
        ((s_inv : ℂ) * ((1 / 2 : ℝ) : ℂ) + ((-(3 / 10 : ℝ) * s_inv : ℝ) : ℂ) * 1) *
          ((-(3 / 10 : ℝ) * s_inv : ℝ) : ℂ)) =
        (((s_inv * s_inv * (79 / 100 : ℝ)) : ℝ) : ℂ) := by push_cast; ring
    rw [hreal, hs2]; push_cast; norm_num
  have hmayer : mayerBondOrder maskA maskB (stiefelProj X) S < 0 := by
    unfold mayerBondOrder stiefelProj
    have hval_c : ((maskA * (X * Xᴴ * S) * maskB) * (maskB * (X * Xᴴ * S) * maskA)).trace =
        (((-(51 / 1000 : ℝ) * (s_inv * s_inv) * (s_inv * s_inv)) : ℝ) : ℂ) := by
      simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.conjTranspose_apply,
        Fin.sum_univ_two, Fin.sum_univ_one, hX0, hX1, maskA, maskB, S, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, Complex.star_def, Complex.conj_ofReal]
      push_cast; ring
    rw [hval_c, Complex.ofReal_re, hs2]
    norm_num
  exact ⟨S, X, maskA, maskB, hS_pd, hX_orth, hmayer⟩

/-- **Exact `SO(3)` Spin-Quantization-Axis Invariance of GHF Spin-Resolved Bond Order:**
for charge block `D₀` and Pauli spin-density vector blocks `(D₁, D₂, D₃)` with arbitrary `O(3)`
spin rotation `R ∈ O(3)` transforming `D'_k = ∑ l, R_{k l} • D_l`, the total spin-resolved
Wiberg bond index `B_charge + ∑_{k=1}^3 B_{s_k}` is identically invariant. -/
theorem ghf_spin_bond_order_O3_invariant {M : ℕ}
    (maskA maskB D₀ : Matrix (Fin M) (Fin M) ℂ)
    (Dspin : Fin 3 → Matrix (Fin M) (Fin M) ℂ)
    (R : Matrix (Fin 3) (Fin 3) ℝ) (hR : Rᵀ * R = 1) :
    wibergLowdinBondOrder maskA maskB D₀ +
      ∑ k : Fin 3, wibergLowdinBondOrder maskA maskB
        (∑ l : Fin 3, ((R k l : ℝ) : ℂ) • Dspin l) =
    wibergLowdinBondOrder maskA maskB D₀ +
      ∑ k : Fin 3, wibergLowdinBondOrder maskA maskB (Dspin k) := by
  congr 1
  unfold wibergLowdinBondOrder
  simp_rw [frobNormSq_eq_sum_normSq]
  rw [Finset.sum_comm]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_comm]
  conv_rhs => rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun j _ => ?_
  let A : Fin 3 → ℂ := fun l => (maskA * Dspin l * maskB) i j
  have hlin : ∀ k : Fin 3,
      (maskA * (∑ l : Fin 3, ((R k l : ℝ) : ℂ) • Dspin l) * maskB) i j =
        ∑ l : Fin 3, ((R k l : ℝ) : ℂ) * A l := by
    intro k
    have hmul : maskA * (∑ l : Fin 3, ((R k l : ℝ) : ℂ) • Dspin l) * maskB =
        ∑ l : Fin 3, ((R k l : ℝ) : ℂ) • (maskA * Dspin l * maskB) := by
      rw [Matrix.mul_sum, Matrix.sum_mul]
      refine Finset.sum_congr rfl fun l _ => by simp
    rw [hmul, Matrix.sum_apply]
    refine Finset.sum_congr rfl fun l _ => by simp [A, Matrix.smul_apply]
  simp_rw [hlin]
  have hsplit : ∀ v : Fin 3 → ℂ,
      ∑ k : Fin 3, Complex.normSq (∑ l : Fin 3, ((R k l : ℝ) : ℂ) * v l) =
      (∑ k : Fin 3, (R.mulVec (fun l => (v l).re) k) ^ 2) +
      (∑ k : Fin 3, (R.mulVec (fun l => (v l).im) k) ^ 2) := by
    intro v
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [Complex.normSq_apply, Complex.re_sum, Complex.im_sum]
    have hre : ∑ l : Fin 3, (((R k l : ℝ) : ℂ) * v l).re = R.mulVec (fun l => (v l).re) k := by
      simp [Matrix.mulVec, dotProduct]
    have him : ∑ l : Fin 3, (((R k l : ℝ) : ℂ) * v l).im = R.mulVec (fun l => (v l).im) k := by
      simp [Matrix.mulVec, dotProduct]
    rw [hre, him]
    ring
  rw [hsplit A]
  have hRmem : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ :=
    (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mpr hR
  have hre_inv := sqNorm3_orth_invariant hRmem (fun l => (A l).re)
  have him_inv := sqNorm3_orth_invariant hRmem (fun l => (A l).im)
  unfold sqNorm3 at hre_inv him_inv
  rw [hre_inv, him_inv, ← Finset.sum_add_distrib]
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [Complex.normSq_apply]; ring

/-- **HEADLINE PART 1 (`.mathematics`) — GENERALIZED LÖWDIN STIEFEL COHERENCE ASCENT,
MOVING-BASIS METRIC TRANSPORT & GAUGE-INVARIANT MAYER/WIBERG/GHF BOND LAW:** -/
theorem lowdin_metric_stiefel_ascent_and_bond_gauge_law :
    (∀ {M N : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef) (X : Matrix (Fin M) (Fin N) ℂ),
      (Xᴴ * S * X = 1 ↔ (lowdinSqrt hS * X)ᴴ * (lowdinSqrt hS * X) = 1) ∧
      (Xᴴ * S * X = 1 →
        stiefelProj X * S * stiefelProj X = stiefelProj X ∧
        (stiefelProj X * S) * (stiefelProj X * S) = stiefelProj X * S ∧
        (lowdinSqrt hS * stiefelProj X * lowdinSqrt hS) *
          (lowdinSqrt hS * stiefelProj X * lowdinSqrt hS) =
          lowdinSqrt hS * stiefelProj X * lowdinSqrt hS) ∧
      ∀ U : Matrix (Fin M) (Fin N) ℂ,
        realFrob X (S * U) = realFrob (lowdinSqrt hS * X) (lowdinSqrt hS * U)) ∧
    (∀ {M N : ℕ} {S : Matrix (Fin M) (Fin M) ℂ} (hS : S.PosDef)
      (h : Matrix (Fin M) (Fin M) ℂ), hᴴ = h →
      ∀ (L : Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ),
      (∀ P, Pᴴ = P → (L P)ᴴ = L P) → (∀ A B, realFrob A (L B) = realFrob (L A) B) →
      ∀ (Ainv : Matrix (Fin M) (Fin M) ℂ),
      (∀ V : Matrix (Fin M) (Fin N) ℂ, 0 ≤ realFrob V (Ainv * V)) →
      ∀ {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {t : ℝ}, (X t)ᴴ * S * X t = 1 →
      (∀ i a, HasDerivAt (fun τ => X τ i a)
        ((-(lowdinInvSqrt hS *
          horizPrecondDir Ainv (lowdinSqrt hS * X t)
            (lowdinTransportOp hS (fockOp h L (stiefelProj (X t))) *
              (lowdinSqrt hS * X t)))) i a) t) →
      let Yt := lowdinSqrt hS * X t
      let Ft := fockOp h L (stiefelProj (X t))
      let G := horizGrad Yt (lowdinTransportOp hS Ft * Yt)
      HasDerivAt (fun τ => electronicEnergy h L (X τ)) (-2 * realFrob G (Ainv * G)) t ∧
      -2 * realFrob G (Ainv * G) ≤ 0 ∧
      ((∀ V : Matrix (Fin M) (Fin N) ℂ, V ≠ 0 → 0 < realFrob V (Ainv * V)) →
        (-2 * realFrob G (Ainv * G) = 0 ↔ Ft * X t = S * X t * ((X t)ᴴ * Ft * X t)))) ∧
    (∀ {M N : ℕ} {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {X' : Matrix (Fin M) (Fin N) ℂ}
      {S : ℝ → Matrix (Fin M) (Fin M) ℂ} {S' : Matrix (Fin M) (Fin M) ℂ} {t : ℝ},
      (∀ i a, HasDerivAt (fun τ => X τ i a) (X' i a) t) →
      (∀ i j, HasDerivAt (fun τ => S τ i j) (S' i j) t) →
      (∀ τ, (X τ)ᴴ * S τ * X τ = 1) →
      X'ᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * X' = 0) ∧
    (∃ (S : Matrix (Fin 2) (Fin 2) ℂ) (X : Matrix (Fin 2) (Fin 1) ℂ)
       (maskA maskB : Matrix (Fin 2) (Fin 2) ℂ),
       S.PosDef ∧ Xᴴ * S * X = 1 ∧ mayerBondOrder maskA maskB (stiefelProj X) S < 0) ∧
    (∀ {M : ℕ} (maskA maskB D₀ : Matrix (Fin M) (Fin M) ℂ)
      (Dspin : Fin 3 → Matrix (Fin M) (Fin M) ℂ) (R : Matrix (Fin 3) (Fin 3) ℝ),
      Rᵀ * R = 1 →
      wibergLowdinBondOrder maskA maskB D₀ +
        ∑ k : Fin 3, wibergLowdinBondOrder maskA maskB
          (∑ l : Fin 3, ((R k l : ℝ) : ℂ) • Dspin l) =
      wibergLowdinBondOrder maskA maskB D₀ +
        ∑ k : Fin 3, wibergLowdinBondOrder maskA maskB (Dspin k)) := by
  refine ⟨?_, ?_, ?_, mayer_negative_sign_witness, ?_⟩
  · intro M N S hS X
    refine ⟨lowdin_stiefel_iff hS X, fun hX => ?_, fun U => lowdin_metric_isometry hS U X⟩
    have hP := lowdin_projector_identities hS hX
    exact ⟨hP.1, hP.2.1, hP.2.2.1⟩
  · intro M N S hS h hh L hLh hLsa Ainv hAnn X t hXo hXd
    exact lowdin_precond_stiefel_ascent hS h hh L hLh hLsa Ainv hAnn hXo hXd
  · intro M N X X' S S' t hX hS horth
    exact (moving_basis_metric_transport_law hX hS horth).1
  · intro M maskA maskB D₀ Dspin R hR
    exact ghf_spin_bond_order_O3_invariant maskA maskB D₀ Dspin R hR

end GeneralizedLowdinStiefel

/-! ##########################################################################################
    PART 2 — EXACT TWO-CENTER COVALENCY, SINGLET CI / HEITLER–LONDON / PAULI WALL &
             GLOBAL ASYMPTOTIC ATTRACTION OF POSITIVE `CliffordCLR` EQUILIBRIA
    ########################################################################################## -/

section TwoCenterCovalencyAndCLRAttraction

/-- Exact symmetric-orthogonal two-center Wiberg bond order `B^W_{AB} = ((n_g - n_u) / 2)²`. -/
def wibergTwoCenter (n_g n_u : ℝ) : ℝ :=
  ((n_g - n_u) / 2) ^ 2

/-- Parameter-free normalized Heitler–London overlap coherence factor `g(s) = 2s / (1 + s²)`. -/
def hlCoherence (s : ℝ) : ℝ :=
  2 * s / (1 + s ^ 2)

/-- Parameter-free two-center coherence observable `c_AB = g(s) * b`. -/
def twoCenterCoherence (s b : ℝ) : ℝ :=
  hlCoherence s * b

/-- Measured two-center coherence from bonding/antibonding populations `(n_g, n_u)` and pair
electron count `N_pair`: `c_AB = g(s) * max(n_g - n_u, 0) / N_pair`. -/
def twoCenterMeasuredCoherence (s n_g n_u N_pair : ℝ) : ℝ :=
  twoCenterCoherence s (max (n_g - n_u) 0 / N_pair)

lemma hlCoherence_bounds {s : ℝ} (hs0 : 0 ≤ s) (hs1 : s < 1) :
    0 ≤ hlCoherence s ∧ hlCoherence s < 1 := by
  unfold hlCoherence
  have hden : 0 < 1 + s ^ 2 := by positivity
  refine ⟨div_nonneg (by linarith) hden.le, ?_⟩
  rw [div_lt_one hden]
  nlinarith [sq_pos_of_pos (sub_pos.mpr hs1)]

lemma hlCoherence_strictMonoOn : StrictMonoOn hlCoherence (Set.Icc (0 : ℝ) 1) := by
  intro a ha b hb hab
  unfold hlCoherence
  have hda : 0 < 1 + a ^ 2 := by positivity
  have hdb : 0 < 1 + b ^ 2 := by positivity
  rw [div_lt_div_iff₀ hda hdb]
  have hab1 : a * b < 1 := by
    have ha1 : a < 1 := lt_of_lt_of_le hab hb.2
    nlinarith [ha.1, hb.1, hb.2]
  nlinarith

/-- All-separation exact bounds on `c_AB = g(s) * max(n_g - n_u, 0) / N_pair` for distinct centers
(`0 ≤ s < 1`):
- General physical regime `0 ≤ b ≤ 1`: `0 ≤ c_AB < 1`.
- Four-electron `He₂` (`N_pair = 4`, `0 ≤ n_g ≤ 2`, `0 ≤ n_u`): `c_AB < 1/2` STRICTLY at ALL `R`!
- Polarized two-electron triplet (`N_pair = 2`, `0 ≤ n_g ≤ 1`, `0 ≤ n_u`): `c_AB < 1/2` STRICTLY!
- Minimal 2-orbital triplet `(1, 1)` and `He₂` `(2, 2)`: `c_AB = 0` AND `B^W = 0` identically!
- Heitler–London singlet (`n_g = (1+s)²/(1+s²)`, `n_u = (1-s)²/(1+s²)`, exact total occupation
  `n_g + n_u = 2`, `0 ≤ n_u`, `n_g ≤ 2`, `(n_g - n_u)/2 = g(s)`): both `c_AB = g(s)²` AND
  `B^W = g(s)²`; at `s = 3/4`, `c_AB = 576/625 > 2/3`.
- Dissociation limit: `|c_AB| ≤ 2s` for all `0 ≤ b ≤ 1`, so `s → 0⁺ ⟹ c_AB → 0` uniformly. -/
theorem two_center_covalency_all_R_guarantees :
    (wibergTwoCenter 2 0 = 1 ∧
     (∀ α β : ℝ, wibergTwoCenter (2 * α ^ 2) (2 * β ^ 2) = (α ^ 2 - β ^ 2) ^ 2) ∧
     wibergTwoCenter 1 1 = 0 ∧
     wibergTwoCenter 2 2 = 0 ∧
     ∀ s : ℝ,
       let n_g := (1 + s) ^ 2 / (1 + s ^ 2)
       let n_u := (1 - s) ^ 2 / (1 + s ^ 2)
       n_g + n_u = 2 ∧
       (n_g - n_u) / 2 = hlCoherence s ∧
       wibergTwoCenter n_g n_u = (hlCoherence s) ^ 2 ∧
       (0 ≤ s → twoCenterMeasuredCoherence s n_g n_u 2 = (hlCoherence s) ^ 2)) ∧
    (∀ {s b : ℝ}, 0 ≤ s → s < 1 → 0 ≤ b → b ≤ 1 →
      0 ≤ twoCenterCoherence s b ∧ twoCenterCoherence s b < 1 ∧
      twoCenterCoherence s b ≤ 2 * s) ∧
    (∀ {s n_g n_u : ℝ}, 0 ≤ s → s < 1 → 0 ≤ n_g → n_g ≤ 2 → 0 ≤ n_u →
      twoCenterMeasuredCoherence s n_g n_u 4 < 1 / 2) ∧
    (∀ {s n_g n_u : ℝ}, 0 ≤ s → s < 1 → 0 ≤ n_g → n_g ≤ 1 → 0 ≤ n_u →
      twoCenterMeasuredCoherence s n_g n_u 2 < 1 / 2) ∧
    (∀ s : ℝ, twoCenterMeasuredCoherence s 1 1 2 = 0 ∧
      twoCenterMeasuredCoherence s 2 2 4 = 0) ∧
    (twoCenterCoherence (3 / 4) (hlCoherence (3 / 4)) = 576 / 625 ∧
      (2 / 3 : ℝ) < twoCenterCoherence (3 / 4) (hlCoherence (3 / 4))) := by
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ?_, ?_, ?_, ?_, ?_⟩
  · unfold wibergTwoCenter; norm_num
  · intro α β; unfold wibergTwoCenter; ring
  · unfold wibergTwoCenter; norm_num
  · unfold wibergTwoCenter; norm_num
  · intro s n_g n_u
    have hden : (1 + s ^ 2 : ℝ) ≠ 0 := by positivity
    have hsum : n_g + n_u = 2 := by dsimp [n_g, n_u]; field_simp [hden]; ring
    have hdiff : (n_g - n_u) / 2 = hlCoherence s := by
      dsimp [n_g, n_u]; unfold hlCoherence; field_simp [hden]; ring
    have hwib : wibergTwoCenter n_g n_u = (hlCoherence s) ^ 2 := by
      unfold wibergTwoCenter; rw [hdiff]
    refine ⟨hsum, hdiff, hwib, fun hs0 => ?_⟩
    unfold twoCenterMeasuredCoherence twoCenterCoherence
    have hsub : n_g - n_u = 2 * hlCoherence s := by linarith
    have hnn : 0 ≤ n_g - n_u := by
      rw [hsub]; unfold hlCoherence; positivity
    rw [max_eq_left hnn, hdiff]; ring
  · intro s b hs0 hs1 hb0 hb1
    obtain ⟨hg0, hg1⟩ := hlCoherence_bounds hs0 hs1
    refine ⟨mul_nonneg hg0 hb0, ?_, ?_⟩
    · calc twoCenterCoherence s b = hlCoherence s * b := rfl
        _ ≤ hlCoherence s * 1 := mul_le_mul_of_nonneg_left hb1 hg0
        _ < 1 := by linarith
    · have hgle : hlCoherence s ≤ 2 * s := by
        unfold hlCoherence
        have hden : 1 ≤ 1 + s ^ 2 := by nlinarith
        exact div_le_self (by linarith) hden
      calc hlCoherence s * b ≤ hlCoherence s * 1 := mul_le_mul_of_nonneg_left hb1 hg0
        _ ≤ 2 * s := by linarith
  · intro s n_g n_u hs0 hs1 hng0 hng2 hnu0
    obtain ⟨hg0, hg1⟩ := hlCoherence_bounds hs0 hs1
    unfold twoCenterMeasuredCoherence twoCenterCoherence
    have hfrac : max (n_g - n_u) 0 / 4 ≤ 1 / 2 := by
      have : max (n_g - n_u) 0 ≤ 2 := max_le (by linarith) (by norm_num)
      linarith
    have hfrac0 : 0 ≤ max (n_g - n_u) 0 / 4 := div_nonneg (le_max_right _ _) (by norm_num)
    calc hlCoherence s * (max (n_g - n_u) 0 / 4)
        ≤ hlCoherence s * (1 / 2) := mul_le_mul_of_nonneg_left hfrac hg0
      _ < 1 * (1 / 2) := by linarith
      _ = 1 / 2 := by ring
  · intro s n_g n_u hs0 hs1 hng0 hng1 hnu0
    obtain ⟨hg0, hg1⟩ := hlCoherence_bounds hs0 hs1
    unfold twoCenterMeasuredCoherence twoCenterCoherence
    have hfrac : max (n_g - n_u) 0 / 2 ≤ 1 / 2 := by
      have : max (n_g - n_u) 0 ≤ 1 := max_le (by linarith) (by norm_num)
      linarith
    calc hlCoherence s * (max (n_g - n_u) 0 / 2)
        ≤ hlCoherence s * (1 / 2) := mul_le_mul_of_nonneg_left hfrac hg0
      _ < 1 * (1 / 2) := by linarith
      _ = 1 / 2 := by ring
  · intro s
    unfold twoCenterMeasuredCoherence twoCenterCoherence
    simp
  · unfold twoCenterCoherence hlCoherence
    norm_num

/-- Exact 2-state even-singlet CI stabilization (including explicit derivation of the ground
eigenvector occupation imbalance `2 α² - 2 β² = 2 (B - A) / D > 0` from any normalized eigenstate
of `[[A, V], [V, B]]`), Heitler–London exchange splitting, 4-electron one-body Pauli wall, and
short-range divergence of the analytic Coulomb lower-bound expression
`Z_A Z_B / R - N (Z_A + Z_B)² / 2 → +∞` as `R → 0⁺` (which bounds the molecular Coulomb energy from
below once the external hydrogenic kinetic-plus-attraction lower bound is supplied). -/
theorem two_center_ci_hl_pauli_and_coulomb_wall :
    (∀ {A B V T : ℝ}, A < B → V ≠ 0 →
      let D := Real.sqrt ((B - A) ^ 2 + 4 * V ^ 2)
      let E_minus := (A + B - D) / 2
      E_minus < A ∧ 0 < 2 * (B - A) / D ∧ (A < T → E_minus < T) ∧
      (∀ α β : ℝ, α ^ 2 + β ^ 2 = 1 →
        A * α + V * β = E_minus * α → V * α + B * β = E_minus * β →
        2 * α ^ 2 - 2 * β ^ 2 = 2 * (B - A) / D)) ∧
    (∀ {s H_d H_x : ℝ}, 0 ≤ s → s < 1 →
      (H_d - H_x) / (1 - s ^ 2) - (H_d + H_x) / (1 + s ^ 2) =
        2 * (s ^ 2 * H_d - H_x) / (1 - s ^ 4) ∧
      ((H_d + H_x) / (1 + s ^ 2) < (H_d - H_x) / (1 - s ^ 2) ↔ H_x < s ^ 2 * H_d)) ∧
    (∀ {ε_g ε_u : ℝ}, ε_g < ε_u →
      2 * ε_g + 2 * ε_u - 4 * ε_g = 2 * (ε_u - ε_g) ∧ 0 < 2 * (ε_u - ε_g)) ∧
    (∀ {Z_A Z_B N : ℝ}, 0 < Z_A → 0 < Z_B →
      Tendsto (fun R : ℝ => Z_A * Z_B / R - N * (Z_A + Z_B) ^ 2 / 2) (nhdsWithin 0 (Ioi 0)) atTop) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro A B V T hAB hV D E_minus
    have hV2 : 0 < 4 * V ^ 2 := by positivity
    have hBA : 0 < B - A := sub_pos.mpr hAB
    have hDgt : B - A < D := by
      calc B - A = Real.sqrt ((B - A) ^ 2) := (Real.sqrt_sq hBA.le).symm
        _ < D := Real.sqrt_lt_sqrt (sq_nonneg _) (by linarith)
    have hDpos : 0 < D := lt_trans hBA hDgt
    have hEm : E_minus < A := by dsimp [E_minus]; linarith
    refine ⟨hEm, div_pos (by linarith) hDpos, fun hAT => lt_trans hEm hAT, ?_⟩
    intro α β hnorm he1 he2
    have hsub : B * β ^ 2 - A * α ^ 2 = E_minus * (β ^ 2 - α ^ 2) := by
      have h1 : A * α ^ 2 + V * α * β = E_minus * α ^ 2 := by
        calc A * α ^ 2 + V * α * β = (A * α + V * β) * α := by ring
          _ = (E_minus * α) * α := by rw [he1]
          _ = E_minus * α ^ 2 := by ring
      have h2 : V * α * β + B * β ^ 2 = E_minus * β ^ 2 := by
        calc V * α * β + B * β ^ 2 = (V * α + B * β) * β := by ring
          _ = (E_minus * β) * β := by rw [he2]
          _ = E_minus * β ^ 2 := by ring
      linarith
    have hmul : D * (α ^ 2 - β ^ 2) = B - A := by
      dsimp [E_minus] at hsub
      nlinarith [hnorm, hsub]
    rw [eq_div_iff hDpos.ne']
    linarith
  · intro s H_d H_x hs0 hs1
    have h1m : 0 < 1 - s ^ 2 := by nlinarith
    have h1p : 0 < 1 + s ^ 2 := by positivity
    have h14 : 0 < 1 - s ^ 4 := by
      have : 1 - s ^ 4 = (1 - s ^ 2) * (1 + s ^ 2) := by ring
      rw [this]; exact mul_pos h1m h1p
    have hid : (H_d - H_x) / (1 - s ^ 2) - (H_d + H_x) / (1 + s ^ 2) =
        2 * (s ^ 2 * H_d - H_x) / (1 - s ^ 4) := by
      have hfac : 1 - s ^ 4 = (1 - s ^ 2) * (1 + s ^ 2) := by ring
      rw [hfac]
      field_simp [h1m.ne', h1p.ne']
      ring
    refine ⟨hid, ?_⟩
    rw [← sub_pos, hid, div_pos_iff_of_pos_right h14]
    constructor <;> intro h <;> linarith
  · intro ε_g ε_u hlt
    exact ⟨by ring, by linarith⟩
  · intro Z_A Z_B N hZA hZB
    have hinv : Tendsto (fun R : ℝ => R⁻¹) (nhdsWithin 0 (Ioi 0)) atTop :=
      tendsto_inv_nhdsGT_zero
    have hmul : Tendsto (fun R : ℝ => (Z_A * Z_B) * R⁻¹) (nhdsWithin 0 (Ioi 0)) atTop :=
      Tendsto.const_mul_atTop (mul_pos hZA hZB) hinv
    have hsub : Tendsto (fun R : ℝ => (Z_A * Z_B) * R⁻¹ + (-(N * (Z_A + Z_B) ^ 2 / 2)))
        (nhdsWithin 0 (Ioi 0)) atTop :=
      hmul.atTop_add tendsto_const_nhds
    simpa [div_eq_mul_inv, sub_eq_add_neg] using hsub

/-- Bregman / KL Lyapunov potential centered at the unique positive `CliffordCLR` equilibrium
`K_* > 0`: `V(K_*, K) = K - K_* - K_* * log(K / K_*)`. -/
def clrBregmanV (Kstar K : ℝ) : ℝ :=
  K - Kstar - Kstar * Real.log (K / Kstar)

lemma clrBregmanV_nonneg_and_zero_iff {Kstar K : ℝ} (hKs : 0 < Kstar) (hK : 0 < K) :
    0 ≤ clrBregmanV Kstar K ∧ (clrBregmanV Kstar K = 0 ↔ K = Kstar) := by
  unfold clrBregmanV
  have hdiv : 0 < K / Kstar := div_pos hK hKs
  have hlog : Real.log (K / Kstar) ≤ K / Kstar - 1 := Real.log_le_sub_one_of_pos hdiv
  have hmul : Kstar * Real.log (K / Kstar) ≤ K - Kstar := by
    have := mul_le_mul_of_nonneg_left hlog hKs.le
    have heq : Kstar * (K / Kstar - 1) = K - Kstar := by field_simp [hKs.ne']
    linarith
  refine ⟨by linarith, ?_⟩
  constructor
  · intro h0
    have hlog_eq : Real.log (K / Kstar) = K / Kstar - 1 := by
      have h1 : Kstar * Real.log (K / Kstar) = Kstar * (K / Kstar - 1) := by
        have heq : Kstar * (K / Kstar - 1) = K - Kstar := by field_simp [hKs.ne']
        linarith
      exact mul_left_cancel₀ hKs.ne' h1
    have hratio1 : K / Kstar = 1 := by
      by_contra hne
      have hlt := Real.log_lt_sub_one_of_pos hdiv hne
      linarith
    exact (div_eq_one_iff_eq hKs.ne').mp hratio1
  · rintro rfl
    rw [div_self hKs.ne', Real.log_one]; ring

lemma clrBregmanV_hasDerivAt {Kstar : ℝ} (hKs : 0 < Kstar)
    {K : ℝ → ℝ} {K' t : ℝ} (hK : 0 < K t) (hKd : HasDerivAt K K' t) :
    HasDerivAt (fun τ => clrBregmanV Kstar (K τ)) ((1 - Kstar / K t) * K') t := by
  unfold clrBregmanV
  have hdiv : HasDerivAt (fun τ => K τ / Kstar) (K' / Kstar) t := hKd.div_const Kstar
  have hdiv_ne : K t / Kstar ≠ 0 := (div_pos hK hKs).ne'
  have hlog : HasDerivAt (fun τ => Real.log (K τ / Kstar)) ((K' / Kstar) / (K t / Kstar)) t :=
    hdiv.log hdiv_ne
  have hsub : HasDerivAt (fun τ => K τ - Kstar - Kstar * Real.log (K τ / Kstar))
      (K' - Kstar * ((K' / Kstar) / (K t / Kstar))) t :=
    (hKd.sub_const Kstar).sub (hlog.const_mul Kstar)
  convert hsub using 1
  field_simp [hKs.ne', hK.ne']

/-- Generic global asymptotic attraction for any scalar ODE `K'(t) = η * (c * q(K) * K - 2 * K / r)`
with strictly antitone `q(K) = R(K)/K` on `(0, ∞)` and unique positive equilibrium `K_* > 0`:
proves Bregman Lyapunov strict descent AND `Tendsto K atTop (nhds K_*)` for EVERY positive global
solution `K : ℝ → ℝ` (`∀ t ≥ 0, 0 < K t`). -/
private theorem scalar_clr_global_attraction_of_strictAnti
    {q : ℝ → ℝ} (hq_anti : StrictAntiOn q (Set.Ioi (0 : ℝ)))
    {η r c Kstar : ℝ} (hη : 0 < η) (hr : 0 < r) (hc : 0 < c) (hKs : 0 < Kstar)
    (heq : q Kstar = 2 / (c * r))
    (K : ℝ → ℝ) (hKpos : ∀ t ≥ 0, 0 < K t)
    (hKode : ∀ t ≥ 0, HasDerivAt K (η * (c * (q (K t) * K t) - 2 * K t / r)) t) :
    (∀ t ≥ 0,
      HasDerivAt (fun τ => clrBregmanV Kstar (K τ))
        (η * c * (K t - Kstar) * (q (K t) - q Kstar)) t ∧
      η * c * (K t - Kstar) * (q (K t) - q Kstar) ≤ 0 ∧
      (K t ≠ Kstar → η * c * (K t - Kstar) * (q (K t) - q Kstar) < 0)) ∧
    Tendsto K atTop (nhds Kstar) := by
  have hdrift_eq : ∀ y > 0, η * (c * (q y * y) - 2 * y / r) = η * c * y * (q y - q Kstar) := by
    intro y _
    rw [heq]
    field_simp [hc.ne', hr.ne']
  have hV_deriv : ∀ t ≥ 0,
      HasDerivAt (fun τ => clrBregmanV Kstar (K τ))
        (η * c * (K t - Kstar) * (q (K t) - q Kstar)) t := by
    intro t ht
    have h0 := clrBregmanV_hasDerivAt hKs (hKpos t ht) (hKode t ht)
    convert h0 using 1
    rw [hdrift_eq (K t) (hKpos t ht)]
    have hKne : K t ≠ 0 := (hKpos t ht).ne'
    field_simp [hKne]
  have hV_neg : ∀ t ≥ 0,
      η * c * (K t - Kstar) * (q (K t) - q Kstar) ≤ 0 ∧
      (K t ≠ Kstar → η * c * (K t - Kstar) * (q (K t) - q Kstar) < 0) := by
    intro t ht
    rcases lt_trichotomy (K t) Kstar with hlt | heqt | hgt
    · have hqgt : q Kstar < q (K t) := hq_anti (hKpos t ht) hKs hlt
      have hprod : η * c * (K t - Kstar) * (q (K t) - q Kstar) < 0 := by
        have h1 : η * c * (K t - Kstar) < 0 := mul_neg_of_pos_of_neg (mul_pos hη hc) (by linarith)
        exact mul_neg_of_neg_of_pos h1 (by linarith)
      exact ⟨hprod.le, fun _ => hprod⟩
    · rw [heqt, sub_self, mul_zero, zero_mul]
      exact ⟨le_rfl, fun h => absurd rfl h⟩
    · have hqlt : q (K t) < q Kstar := hq_anti hKs (hKpos t ht) hgt
      have hprod : η * c * (K t - Kstar) * (q (K t) - q Kstar) < 0 := by
        have h1 : 0 < η * c * (K t - Kstar) := mul_pos (mul_pos hη hc) (by linarith)
        exact mul_neg_of_pos_of_neg h1 (by linarith)
      exact ⟨hprod.le, fun _ => hprod⟩
  -- V(K(t)) is antitone on [0, ∞)
  have hV_anti : AntitoneOn (fun τ => clrBregmanV Kstar (K τ)) (Set.Ici 0) := by
    apply antitoneOn_of_deriv_nonpos (convex_Ici 0)
    · intro t ht
      exact (hV_deriv t ht).continuousAt.continuousWithinAt
    · intro t ht
      exact (hV_deriv t (le_of_lt (by simpa using ht))).differentiableAt.differentiableWithinAt
    · intro t ht
      have ht0 : 0 ≤ t := le_of_lt (by simpa using ht)
      rw [(hV_deriv t ht0).deriv]
      exact (hV_neg t ht0).1
  -- Once K(t₁) = K_*, K(t) = K_* for all t ≥ t₁
  have htrap : ∀ t₁ ≥ 0, K t₁ = Kstar → ∀ t ≥ t₁, K t = Kstar := by
    intro t₁ ht₁ hKt₁ t htt₁
    have ht0 : 0 ≤ t := le_trans ht₁ htt₁
    have hle : clrBregmanV Kstar (K t) ≤ clrBregmanV Kstar (K t₁) :=
      hV_anti ht₁ ht0 htt₁
    have hV1 : clrBregmanV Kstar (K t₁) = 0 :=
      (clrBregmanV_nonneg_and_zero_iff hKs (hKpos t₁ ht₁)).2.mpr hKt₁
    have hVt0 : 0 ≤ clrBregmanV Kstar (K t) :=
      (clrBregmanV_nonneg_and_zero_iff hKs (hKpos t ht0)).1
    exact (clrBregmanV_nonneg_and_zero_iff hKs (hKpos t ht0)).2.mp (by linarith)
  have hK_cont : ContinuousOn K (Set.Ici 0) := fun t ht =>
    (hKode t ht).continuousAt.continuousWithinAt
  refine ⟨fun t ht => ⟨hV_deriv t ht, (hV_neg t ht).1, (hV_neg t ht).2⟩, ?_⟩
  rcases le_total (K 0) Kstar with hle0 | hge0
  · -- Case 1: K 0 ≤ Kstar → K(t) ≤ Kstar for all t ≥ 0 and K is monotone nondecreasing
    have hle_all : ∀ t ≥ 0, K t ≤ Kstar := by
      intro t ht
      by_contra hgt
      push Not at hgt
      have hcont_seg : ContinuousOn K (Set.Icc 0 t) :=
        hK_cont.mono (fun x hx => hx.1)
      have hmem : Kstar ∈ Set.Icc (K 0) (K t) := ⟨hle0, hgt.le⟩
      obtain ⟨t₁, ht₁, hKt₁⟩ := intermediate_value_Icc ht hcont_seg hmem
      have heq_t := htrap t₁ ht₁.1 hKt₁ t ht₁.2
      linarith
    have hK_mono : MonotoneOn K (Set.Ici 0) := by
      apply monotoneOn_of_deriv_nonneg (convex_Ici 0) hK_cont
      · intro t ht
        exact (hKode t (le_of_lt (by simpa using ht))).differentiableAt.differentiableWithinAt
      · intro t ht
        have ht0 : 0 ≤ t := le_of_lt (by simpa using ht)
        rw [(hKode t ht0).deriv, hdrift_eq (K t) (hKpos t ht0)]
        have hqge : q Kstar ≤ q (K t) := by
          rcases (hle_all t ht0).eq_or_lt with heqt | hlt
          · rw [heqt]
          · exact (hq_anti (hKpos t ht0) hKs hlt).le
        exact mul_nonneg (mul_nonneg (mul_pos hη hc).le (hKpos t ht0).le) (sub_nonneg.mpr hqge)
    -- Monotone bounded above on [0, ∞) → converges to L = sSup (K '' Ici 0) ≤ Kstar
    have hbdd : BddAbove (K '' Set.Ici 0) := ⟨Kstar, by rintro _ ⟨t, ht, rfl⟩; exact hle_all t ht⟩
    let L : ℝ := sSup (K '' Set.Ici 0)
    have hL_ge : ∀ t ≥ 0, K t ≤ L := fun t ht => le_csSup hbdd ⟨t, ht, rfl⟩
    have hne_im : (K '' Set.Ici 0).Nonempty := ⟨K 0, ⟨(0 : ℝ), Set.self_mem_Ici, rfl⟩⟩
    have hL_le : L ≤ Kstar := csSup_le hne_im (by rintro _ ⟨t, ht, rfl⟩; exact hle_all t ht)
    have htend : Tendsto K atTop (nhds L) := by
      rw [Metric.tendsto_atTop]
      intro ε hε
      have hlt : L - ε < L := by linarith
      obtain ⟨y, ⟨t₀, ht₀, rfl⟩, hy⟩ := exists_lt_of_lt_csSup hne_im hlt
      refine ⟨t₀, fun t htt₀ => ?_⟩
      have ht0 : 0 ≤ t := le_trans ht₀ htt₀
      have hge_y : K t₀ ≤ K t := hK_mono ht₀ ht0 htt₀
      have hle_L : K t ≤ L := hL_ge t ht0
      rw [Real.dist_eq, abs_of_nonpos (by linarith)]
      linarith
    have hL_eq : L = Kstar := by
      by_contra hne
      have hL_lt : L < Kstar := lt_of_le_of_ne hL_le hne
      have hL_pos : 0 < L := lt_of_lt_of_le (hKpos 0 le_rfl) (hL_ge 0 le_rfl)
      have hqgap : 0 < q L - q Kstar := sub_pos.mpr (hq_anti hL_pos hKs hL_lt)
      set δ : ℝ := η * c * K 0 * (q L - q Kstar)
      have hδ : 0 < δ := mul_pos (mul_pos (mul_pos hη hc) (hKpos 0 le_rfl)) hqgap
      have hT : 0 < (Kstar - K 0 + 1) / δ := div_pos (by linarith) hδ
      have hcont_seg : ContinuousOn K (Set.Icc 0 ((Kstar - K 0 + 1) / δ)) :=
        hK_cont.mono (fun x hx => hx.1)
      have hdiff_seg : ∀ x ∈ Set.Ioo 0 ((Kstar - K 0 + 1) / δ),
          HasDerivAt K (η * (c * (q (K x) * K x) - 2 * K x / r)) x :=
        fun x hx => hKode x hx.1.le
      obtain ⟨ξ, hξ, hslope⟩ := exists_hasDerivAt_eq_slope K _ hT hcont_seg hdiff_seg
      have hξ0 : 0 ≤ ξ := hξ.1.le
      have hKξ_ge : K 0 ≤ K ξ := hK_mono Set.self_mem_Ici hξ0 hξ0
      have hKξ_le : K ξ ≤ L := hL_ge ξ hξ0
      have hqξ : q L ≤ q (K ξ) := by
        rcases hKξ_le.eq_or_lt with heqξ | hltξ
        · rw [heqξ]
        · exact (hq_anti (hKpos ξ hξ0) hL_pos hltξ).le
      have hderiv_ge : δ ≤ η * (c * (q (K ξ) * K ξ) - 2 * K ξ / r) := by
        rw [hdrift_eq (K ξ) (hKpos ξ hξ0)]
        dsimp [δ]
        have h1 : η * c * K 0 ≤ η * c * K ξ :=
          mul_le_mul_of_nonneg_left hKξ_ge (mul_pos hη hc).le
        exact mul_le_mul h1 (by linarith) hqgap.le (mul_pos (mul_pos hη hc) (hKpos ξ hξ0)).le
      have hKT_ge : K ((Kstar - K 0 + 1) / δ) ≥ Kstar + 1 := by
        have hstep : K ((Kstar - K 0 + 1) / δ) - K 0 =
            η * (c * (q (K ξ) * K ξ) - 2 * K ξ / r) * ((Kstar - K 0 + 1) / δ) := by
          rw [hslope]; simp only [sub_zero]; field_simp [hT.ne']
        have hmul_ge : δ * ((Kstar - K 0 + 1) / δ) ≤
            η * (c * (q (K ξ) * K ξ) - 2 * K ξ / r) * ((Kstar - K 0 + 1) / δ) :=
          mul_le_mul_of_nonneg_right hderiv_ge hT.le
        have hcancel : δ * ((Kstar - K 0 + 1) / δ) = Kstar - K 0 + 1 := by
          field_simp [hδ.ne']
        linarith
      have hKT_le := hle_all ((Kstar - K 0 + 1) / δ) hT.le
      linarith
    rwa [hL_eq] at htend
  · -- Case 2: Kstar ≤ K 0 → Kstar ≤ K(t) for all t ≥ 0 and K is antitone nonincreasing
    have hge_all : ∀ t ≥ 0, Kstar ≤ K t := by
      intro t ht
      by_contra hlt
      push Not at hlt
      have hcont_seg : ContinuousOn K (Set.Icc 0 t) :=
        hK_cont.mono (fun x hx => hx.1)
      have hmem : Kstar ∈ Set.Icc (K t) (K 0) := ⟨hlt.le, hge0⟩
      obtain ⟨t₁, ht₁, hKt₁⟩ := intermediate_value_Icc' ht hcont_seg hmem
      have heq_t := htrap t₁ ht₁.1 hKt₁ t ht₁.2
      linarith
    have hK_anti : AntitoneOn K (Set.Ici 0) := by
      apply antitoneOn_of_deriv_nonpos (convex_Ici 0) hK_cont
      · intro t ht
        exact (hKode t (le_of_lt (by simpa using ht))).differentiableAt.differentiableWithinAt
      · intro t ht
        have ht0 : 0 ≤ t := le_of_lt (by simpa using ht)
        rw [(hKode t ht0).deriv, hdrift_eq (K t) (hKpos t ht0)]
        have hqle : q (K t) ≤ q Kstar := by
          rcases (hge_all t ht0).eq_or_lt with heqt | hgt
          · rw [← heqt]
          · exact (hq_anti hKs (hKpos t ht0) hgt).le
        exact mul_nonpos_of_nonneg_of_nonpos
          (mul_nonneg (mul_pos hη hc).le (hKpos t ht0).le) (sub_nonpos.mpr hqle)
    have hbdd : BddBelow (K '' Set.Ici 0) := ⟨Kstar, by rintro _ ⟨t, ht, rfl⟩; exact hge_all t ht⟩
    let L : ℝ := sInf (K '' Set.Ici 0)
    have hL_le : ∀ t ≥ 0, L ≤ K t := fun t ht => csInf_le hbdd ⟨t, ht, rfl⟩
    have hne_im : (K '' Set.Ici 0).Nonempty := ⟨K 0, ⟨(0 : ℝ), Set.self_mem_Ici, rfl⟩⟩
    have hL_ge : Kstar ≤ L := le_csInf hne_im (by rintro _ ⟨t, ht, rfl⟩; exact hge_all t ht)
    have htend : Tendsto K atTop (nhds L) := by
      rw [Metric.tendsto_atTop]
      intro ε hε
      have hgt : L < L + ε := by linarith
      obtain ⟨y, ⟨t₀, ht₀, rfl⟩, hy⟩ := exists_lt_of_csInf_lt hne_im hgt
      refine ⟨t₀, fun t htt₀ => ?_⟩
      have ht0 : 0 ≤ t := le_trans ht₀ htt₀
      have hle_y : K t ≤ K t₀ := hK_anti ht₀ ht0 htt₀
      have hge_L : L ≤ K t := hL_le t ht0
      rw [Real.dist_eq, abs_of_nonneg (by linarith)]
      linarith
    have hL_eq : L = Kstar := by
      by_contra hne
      have hL_gt : Kstar < L := lt_of_le_of_ne hL_ge (Ne.symm hne)
      have hL_pos : 0 < L := lt_trans hKs hL_gt
      have hqgap : 0 < q Kstar - q L := sub_pos.mpr (hq_anti hKs hL_pos hL_gt)
      set δ : ℝ := η * c * L * (q Kstar - q L)
      have hδ : 0 < δ := mul_pos (mul_pos (mul_pos hη hc) hL_pos) hqgap
      have hT : 0 < (K 0 - Kstar + 1) / δ := div_pos (by linarith) hδ
      have hcont_seg : ContinuousOn K (Set.Icc 0 ((K 0 - Kstar + 1) / δ)) :=
        hK_cont.mono (fun x hx => hx.1)
      have hdiff_seg : ∀ x ∈ Set.Ioo 0 ((K 0 - Kstar + 1) / δ),
          HasDerivAt K (η * (c * (q (K x) * K x) - 2 * K x / r)) x :=
        fun x hx => hKode x hx.1.le
      obtain ⟨ξ, hξ, hslope⟩ := exists_hasDerivAt_eq_slope K _ hT hcont_seg hdiff_seg
      have hξ0 : 0 ≤ ξ := hξ.1.le
      have hKξ_ge : L ≤ K ξ := hL_le ξ hξ0
      have hqξ : q (K ξ) ≤ q L := by
        rcases hKξ_ge.eq_or_lt with heqξ | hgtξ
        · rw [← heqξ]
        · exact (hq_anti hL_pos (hKpos ξ hξ0) hgtξ).le
      have hderiv_le : η * (c * (q (K ξ) * K ξ) - 2 * K ξ / r) ≤ -δ := by
        rw [hdrift_eq (K ξ) (hKpos ξ hξ0)]
        dsimp [δ]
        have h1 : η * c * L ≤ η * c * K ξ :=
          mul_le_mul_of_nonneg_left hKξ_ge (mul_pos hη hc).le
        have h2 : η * c * L * (q Kstar - q L) ≤ η * c * K ξ * (q Kstar - q (K ξ)) :=
          mul_le_mul h1 (by linarith) hqgap.le (mul_pos (mul_pos hη hc) (hKpos ξ hξ0)).le
        linarith
      have hKT_le : K ((K 0 - Kstar + 1) / δ) ≤ Kstar - 1 := by
        have hstep : K ((K 0 - Kstar + 1) / δ) - K 0 =
            η * (c * (q (K ξ) * K ξ) - 2 * K ξ / r) * ((K 0 - Kstar + 1) / δ) := by
          rw [hslope]; simp only [sub_zero]; field_simp [hT.ne']
        have hmul_le : η * (c * (q (K ξ) * K ξ) - 2 * K ξ / r) * ((K 0 - Kstar + 1) / δ) ≤
            (-δ) * ((K 0 - Kstar + 1) / δ) :=
          mul_le_mul_of_nonneg_right hderiv_le hT.le
        have hcancel : (-δ) * ((K 0 - Kstar + 1) / δ) = -(K 0 - Kstar + 1) := by
          field_simp [hδ.ne']
        linarith
      have hKT_ge := hge_all ((K 0 - Kstar + 1) / δ) hT.le
      linarith
    rwa [hL_eq] at htend

/-- **NEW GLOBAL ASYMPTOTIC ATTRACTION THEOREM FOR POSITIVE `CliffordCLR` EQUILIBRIA (`U(1)`):**
for constant `c > 0`, `r > 0`, `η > 0`, `c * r > 4`, let `K_* > 0` be the unique positive `U(1)`
equilibrium. Every global positive solution `K(t) > 0` (`t ≥ 0`) of
`K'(t) = alignedCliffordCLR_U1 η r c (K t)` strictly decreases `clrBregmanV K_* (K t)` away from
`K_*` AND converges asymptotically: `Tendsto K atTop (nhds K_*)`.
(Exceptions explicitly noted: `K(0) = 0` remains identically `0`, `c * r = 4` has no exponential
severing, and time-varying `c(t)` requires a separate tracking analysis.) -/
theorem alignedCliffordCLR_U1_global_attraction
    {η r c Kstar : ℝ} (hη : 0 < η) (hr : 0 < r) (hc : 0 < c)
    (hKs : 0 < Kstar) (heq : alignedCliffordCLR_U1 η r c Kstar = 0)
    (K : ℝ → ℝ) (hKpos : ∀ t ≥ 0, 0 < K t)
    (hKode : ∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 η r c (K t)) t) :
    (∀ t ≥ 0,
      HasDerivAt (fun τ => clrBregmanV Kstar (K τ))
        (η * c * (K t - Kstar) * (R_U1 (K t) / K t - R_U1 Kstar / Kstar)) t ∧
      η * c * (K t - Kstar) * (R_U1 (K t) / K t - R_U1 Kstar / Kstar) ≤ 0 ∧
      (K t ≠ Kstar →
        η * c * (K t - Kstar) * (R_U1 (K t) / K t - R_U1 Kstar / Kstar) < 0)) ∧
    Tendsto K atTop (nhds Kstar) := by
  have hqeq : R_U1 Kstar / Kstar = 2 / (c * r) := by
    unfold alignedCliffordCLR_U1 at heq
    have h0 := (mul_eq_zero.mp heq).resolve_left hη.ne'
    have hmul : c * R_U1 Kstar = 2 * Kstar / r := by linarith
    field_simp [hKs.ne', hc.ne', hr.ne'] at hmul ⊢
    linarith
  have hKode' : ∀ t ≥ 0,
      HasDerivAt K (η * (c * ((R_U1 (K t) / K t) * K t) - 2 * K t / r)) t := by
    intro t ht
    have h := hKode t ht
    unfold alignedCliffordCLR_U1 at h
    convert h using 1
    have hne : K t ≠ 0 := (hKpos t ht).ne'
    field_simp [hne]
  exact scalar_clr_global_attraction_of_strictAnti R_U1_div_id_strictAntiOn
    hη hr hc hKs hqeq K hKpos hKode'

/-- **NEW GLOBAL ASYMPTOTIC ATTRACTION THEOREM FOR POSITIVE `CliffordCLR` EQUILIBRIA (`SU(2)`):**
identical Bregman Lyapunov strict descent and global attraction `Tendsto K atTop (nhds K_*)`
for every global positive solution of `alignedCliffordCLR_SU2 η r c (K t)`. -/
theorem alignedCliffordCLR_SU2_global_attraction
    {η r c Kstar : ℝ} (hη : 0 < η) (hr : 0 < r) (hc : 0 < c)
    (hKs : 0 < Kstar) (heq : alignedCliffordCLR_SU2 η r c Kstar = 0)
    (K : ℝ → ℝ) (hKpos : ∀ t ≥ 0, 0 < K t)
    (hKode : ∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_SU2 η r c (K t)) t) :
    (∀ t ≥ 0,
      HasDerivAt (fun τ => clrBregmanV Kstar (K τ))
        (η * c * (K t - Kstar) * (R_SU2 (K t) / K t - R_SU2 Kstar / Kstar)) t ∧
      η * c * (K t - Kstar) * (R_SU2 (K t) / K t - R_SU2 Kstar / Kstar) ≤ 0 ∧
      (K t ≠ Kstar →
        η * c * (K t - Kstar) * (R_SU2 (K t) / K t - R_SU2 Kstar / Kstar) < 0)) ∧
    Tendsto K atTop (nhds Kstar) := by
  have hqeq : R_SU2 Kstar / Kstar = 2 / (c * r) := by
    unfold alignedCliffordCLR_SU2 at heq
    have h0 := (mul_eq_zero.mp heq).resolve_left hη.ne'
    have hmul : c * R_SU2 Kstar = 2 * Kstar / r := by linarith
    field_simp [hKs.ne', hc.ne', hr.ne'] at hmul ⊢
    linarith
  have hKode' : ∀ t ≥ 0,
      HasDerivAt K (η * (c * ((R_SU2 (K t) / K t) * K t) - 2 * K t / r)) t := by
    intro t ht
    have h := hKode t ht
    unfold alignedCliffordCLR_SU2 at h
    convert h using 1
    have hne : K t ≠ 0 := (hKpos t ht).ne'
    field_simp [hne]
  exact scalar_clr_global_attraction_of_strictAnti R_SU2_div_id_strictAntiOn
    hη hr hc hKs hqeq K hKpos hKode'

/-- **HEADLINE PART 2 (`.mathematics`) — TWO-CENTER PAULI COVALENCY SEPARATION &
GLOBAL `CliffordCLR` EQUILIBRIUM ATTRACTION LAW:** -/
theorem two_center_pauli_covalency_and_clr_attraction_law :
    (∀ {s n_g n_u : ℝ}, 0 ≤ s → s < 1 → 0 ≤ n_g → n_g ≤ 2 → 0 ≤ n_u →
      twoCenterMeasuredCoherence s n_g n_u 4 < 1 / 2) ∧
    (∀ {s n_g n_u : ℝ}, 0 ≤ s → s < 1 → 0 ≤ n_g → n_g ≤ 1 → 0 ≤ n_u →
      twoCenterMeasuredCoherence s n_g n_u 2 < 1 / 2) ∧
    (∀ s : ℝ, twoCenterMeasuredCoherence s 1 1 2 = 0 ∧
      twoCenterMeasuredCoherence s 2 2 4 = 0) ∧
    (∀ {A B V T : ℝ}, A < B → V ≠ 0 →
      let D := Real.sqrt ((B - A) ^ 2 + 4 * V ^ 2)
      let E_minus := (A + B - D) / 2
      E_minus < A ∧ 0 < 2 * (B - A) / D ∧ (A < T → E_minus < T) ∧
      (∀ α β : ℝ, α ^ 2 + β ^ 2 = 1 →
        A * α + V * β = E_minus * α → V * α + B * β = E_minus * β →
        2 * α ^ 2 - 2 * β ^ 2 = 2 * (B - A) / D)) ∧
    (∀ {ε_g ε_u : ℝ}, ε_g < ε_u → 0 < 2 * ε_g + 2 * ε_u - 4 * ε_g) ∧
    (∀ {η r c Kstar : ℝ}, 0 < η → 0 < r → 0 < c → 0 < Kstar →
      alignedCliffordCLR_U1 η r c Kstar = 0 →
      ∀ (K : ℝ → ℝ), (∀ t ≥ 0, 0 < K t) →
      (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 η r c (K t)) t) →
      Tendsto K atTop (nhds Kstar)) ∧
    (∀ {η r c Kstar : ℝ}, 0 < η → 0 < r → 0 < c → 0 < Kstar →
      alignedCliffordCLR_SU2 η r c Kstar = 0 →
      ∀ (K : ℝ → ℝ), (∀ t ≥ 0, 0 < K t) →
      (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_SU2 η r c (K t)) t) →
      Tendsto K atTop (nhds Kstar)) := by
  refine ⟨two_center_covalency_all_R_guarantees.2.2.1,
    two_center_covalency_all_R_guarantees.2.2.2.1,
    two_center_covalency_all_R_guarantees.2.2.2.2.1,
    two_center_ci_hl_pauli_and_coulomb_wall.1,
    fun hlt => by linarith,
    fun hη hr hc hKs heq K hKp hKd =>
      (alignedCliffordCLR_U1_global_attraction hη hr hc hKs heq K hKp hKd).2,
    fun hη hr hc hKs heq K hKp hKd =>
      (alignedCliffordCLR_SU2_global_attraction hη hr hc hKs heq K hKp hKd).2⟩

end TwoCenterCovalencyAndCLRAttraction

/-! ##########################################################################################
    PART 3 — CONTINUOUS CORRIDOR REWIRING, COMPLEX 6-CYCLE PERICYCLIC LOOP INVARIANT,
             GENERALIZED HELLMANN–FEYNMAN / PULAY GRADIENT & EXACT INDEX-1 SADDLE LAW
    ########################################################################################## -/

section ReactionPathwayAndSaddleGeometry

/-- Continuous corridor-rewiring crossover theorem, exact weaker-corridor identity
`min a b = (a + b - |a - b|) / 2 ≤ (a + b) / 2` (attaining its maximum `C / 2` at crossover
when `a + b = C`), and explicit witness `a(s) = 1 - s, b(s) = s` refuting global nonincrease. -/
theorem corridor_rewiring_crossover_and_min_identity :
    (∀ {a b : ℝ → ℝ}, ContinuousOn a (Icc 0 1) → ContinuousOn b (Icc 0 1) →
      b 0 < a 0 → a 1 < b 1 →
      ∃ s ∈ Ioo (0 : ℝ) 1, a s = b s) ∧
    (∀ {a b : ℝ → ℝ}, StrictAntiOn (fun s => a s - b s) (Icc 0 1) →
      ∀ {s₁ s₂ : ℝ}, s₁ ∈ Icc (0 : ℝ) 1 → s₂ ∈ Icc (0 : ℝ) 1 →
      a s₁ = b s₁ → a s₂ = b s₂ → s₁ = s₂) ∧
    (∀ x y : ℝ, min x y = (x + y - |x - y|) / 2 ∧ min x y ≤ (x + y) / 2 ∧
      (min x y = (x + y) / 2 ↔ x = y)) ∧
    (min (1 - (0 : ℝ)) 0 < min (1 - (1 / 2 : ℝ)) (1 / 2)) := by
  refine ⟨?_, ?_, ?_, by norm_num⟩
  · intro a b ha hb h0 h1
    have hcont : ContinuousOn (fun s => a s - b s) (Icc 0 1) := ha.sub hb
    have hmem : (0 : ℝ) ∈ Icc (a 1 - b 1) (a 0 - b 0) := ⟨by linarith, by linarith⟩
    obtain ⟨s, hs, hzs⟩ := intermediate_value_Icc' (by norm_num : (0 : ℝ) ≤ 1) hcont hmem
    have hs0 : s ≠ 0 := by rintro rfl; linarith
    have hs1 : s ≠ 1 := by rintro rfl; linarith
    exact ⟨s, ⟨lt_of_le_of_ne hs.1 hs0.symm, lt_of_le_of_ne hs.2 hs1⟩, sub_eq_zero.mp hzs⟩
  · intro a b hanti s₁ s₂ hs₁ hs₂ h1 h2
    rcases lt_trichotomy s₁ s₂ with hlt | rfl | hgt
    · have := hanti hs₁ hs₂ hlt; linarith
    · rfl
    · have := hanti hs₂ hs₁ hgt; linarith
  · intro x y
    rcases le_total x y with hxy | hyx
    · rw [min_eq_left hxy, abs_of_nonpos (sub_nonpos.mpr hxy)]
      refine ⟨by ring, by linarith, ⟨fun h => by linarith, fun h => by linarith⟩⟩
    · rw [min_eq_right hyx, abs_of_nonneg (sub_nonneg.mpr hyx)]
      refine ⟨by ring, by linarith, ⟨fun h => by linarith, fun h => by linarith⟩⟩

/-- Complex 6-cycle pericyclic coherence loop product `W_6 = ∏_{j=0}^5 z_j`. -/
def cyclicLoop6 (z : Fin 6 → ℂ) : ℂ :=
  ∏ j : Fin 6, z j

/-- Next cyclic vertex on the 6-cycle `(j + 1) mod 6`. -/
def next6 (j : Fin 6) : Fin 6 :=
  ⟨(j.val + 1) % 6, Nat.mod_lt _ (by decide)⟩

/-- Local `U(1)` phase-gauge invariance of `W_6` by telescoping, orientation reversal
`W_6 ↦ star W_6`, AM-GM amplitude ceiling `‖W_6‖ ≤ ((∑ ‖z_j‖) / 6)^6`, AND multi-orbital
unitary gauge invariance of the 6-cycle matrix trace `Tr(A₀ A₁ A₂ A₃ A₄ A₅)`. -/
theorem pericyclic_loop6_gauge_reversal_and_amgm :
    (∀ (z : Fin 6 → ℂ) (θ : Fin 6 → ℝ),
      cyclicLoop6 (fun j =>
        Complex.exp (-Complex.I * (θ j : ℂ)) * z j * Complex.exp (Complex.I * (θ (next6 j) : ℂ))) =
        cyclicLoop6 z) ∧
    (∀ z : Fin 6 → ℂ,
      cyclicLoop6 (fun j => star (z j)) = star (cyclicLoop6 z)) ∧
    (∀ z : Fin 6 → ℂ,
      ‖cyclicLoop6 z‖ ≤ ((∑ j : Fin 6, ‖z j‖) / 6) ^ 6) ∧
    (∀ {M : ℕ} (A U : Fin 6 → Matrix (Fin M) (Fin M) ℂ),
      (∀ j, U j * (U j)ᴴ = 1) →
      let B : Fin 6 → Matrix (Fin M) (Fin M) ℂ := fun j => (U j)ᴴ * A j * U (next6 j)
      (B 0 * B 1 * B 2 * B 3 * B 4 * B 5).trace =
        (A 0 * A 1 * A 2 * A 3 * A 4 * A 5).trace) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro z θ
    unfold cyclicLoop6
    simp only [Fin.prod_univ_six, next6]
    have hcancel : ∀ φ : ℝ,
        Complex.exp (Complex.I * (φ : ℂ)) * Complex.exp (-Complex.I * (φ : ℂ)) = 1 := fun φ => by
      rw [← Complex.exp_add]
      have : Complex.I * (φ : ℂ) + -Complex.I * (φ : ℂ) = 0 := by ring
      rw [this, Complex.exp_zero]
    calc
      (Complex.exp (-Complex.I * ↑(θ 0)) * z 0 * Complex.exp (Complex.I * ↑(θ 1))) *
      (Complex.exp (-Complex.I * ↑(θ 1)) * z 1 * Complex.exp (Complex.I * ↑(θ 2))) *
      (Complex.exp (-Complex.I * ↑(θ 2)) * z 2 * Complex.exp (Complex.I * ↑(θ 3))) *
      (Complex.exp (-Complex.I * ↑(θ 3)) * z 3 * Complex.exp (Complex.I * ↑(θ 4))) *
      (Complex.exp (-Complex.I * ↑(θ 4)) * z 4 * Complex.exp (Complex.I * ↑(θ 5))) *
      (Complex.exp (-Complex.I * ↑(θ 5)) * z 5 * Complex.exp (Complex.I * ↑(θ 0)))
        = (Complex.exp (Complex.I * ↑(θ 0)) * Complex.exp (-Complex.I * ↑(θ 0))) *
          (Complex.exp (Complex.I * ↑(θ 1)) * Complex.exp (-Complex.I * ↑(θ 1))) *
          (Complex.exp (Complex.I * ↑(θ 2)) * Complex.exp (-Complex.I * ↑(θ 2))) *
          (Complex.exp (Complex.I * ↑(θ 3)) * Complex.exp (-Complex.I * ↑(θ 3))) *
          (Complex.exp (Complex.I * ↑(θ 4)) * Complex.exp (-Complex.I * ↑(θ 4))) *
          (Complex.exp (Complex.I * ↑(θ 5)) * Complex.exp (-Complex.I * ↑(θ 5))) *
          (z 0 * z 1 * z 2 * z 3 * z 4 * z 5) := by ring
      _ = z 0 * z 1 * z 2 * z 3 * z 4 * z 5 := by
          simp only [hcancel, one_mul]
  · intro z
    unfold cyclicLoop6
    simp [Fin.prod_univ_six, mul_comm, mul_left_comm, mul_assoc]
  · intro z
    unfold cyclicLoop6
    rw [norm_prod]
    let m : ℝ := (∑ j : Fin 6, ‖z j‖) / 6
    by_cases hm : m = 0
    · have hsum0 : ∑ j : Fin 6, ‖z j‖ = 0 := by dsimp [m] at hm; linarith
      have hz0 : ‖z 0‖ = 0 :=
        (Finset.sum_eq_zero_iff_of_nonneg fun j _ => norm_nonneg _).mp hsum0 0 (Finset.mem_univ 0)
      rw [Fin.prod_univ_six, hz0, zero_mul, zero_mul, zero_mul, zero_mul, zero_mul]
      exact pow_nonneg (by positivity) 6
    · have hm_pos : 0 < m := lt_of_le_of_ne (div_nonneg (Finset.sum_nonneg fun _ _ => norm_nonneg _)
        (by norm_num)) (Ne.symm hm)
      have hterm : ∀ j : Fin 6, ‖z j‖ / m ≤ Real.exp (‖z j‖ / m - 1) := fun j => by
        linarith [Real.add_one_le_exp (‖z j‖ / m - 1)]
      have hprod_le : ∏ j : Fin 6, (‖z j‖ / m) ≤ ∏ j : Fin 6, Real.exp (‖z j‖ / m - 1) :=
        Finset.prod_le_prod (fun j _ => div_nonneg (norm_nonneg _) hm_pos.le) (fun j _ => hterm j)
      rw [← Real.exp_sum] at hprod_le
      have hsum_zero : ∑ j : Fin 6, (‖z j‖ / m - 1) = 0 := by
        rw [Finset.sum_sub_distrib, ← Finset.sum_div, Finset.sum_const, Finset.card_univ,
          Fintype.card_fin]
        simp only [nsmul_eq_mul, Nat.cast_ofNat, mul_one]
        dsimp [m]
        have hne : ∑ j : Fin 6, ‖z j‖ ≠ 0 := by
          intro h0; apply hm; dsimp [m]; rw [h0]; norm_num
        field_simp [hne]; ring
      rw [hsum_zero, Real.exp_zero] at hprod_le
      have hprod_div : ∏ j : Fin 6, (‖z j‖ / m) = (∏ j : Fin 6, ‖z j‖) / m ^ 6 := by
        rw [Finset.prod_div_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin]
      rw [hprod_div, div_le_one (pow_pos hm_pos 6)] at hprod_le
      exact hprod_le
  · intro M A U hU B
    have h01 : B 0 * B 1 = (U 0)ᴴ * (A 0 * A 1) * U 2 := by
      dsimp [B, next6]
      calc (U 0)ᴴ * A 0 * U 1 * ((U 1)ᴴ * A 1 * U 2)
          = (U 0)ᴴ * A 0 * (U 1 * (U 1)ᴴ) * A 1 * U 2 := by simp [Matrix.mul_assoc]
        _ = (U 0)ᴴ * (A 0 * A 1) * U 2 := by rw [hU 1, Matrix.mul_one]; simp [Matrix.mul_assoc]
    have h012 : B 0 * B 1 * B 2 = (U 0)ᴴ * (A 0 * A 1 * A 2) * U 3 := by
      rw [h01]; dsimp [B, next6]
      calc (U 0)ᴴ * (A 0 * A 1) * U 2 * ((U 2)ᴴ * A 2 * U 3)
          = (U 0)ᴴ * (A 0 * A 1) * (U 2 * (U 2)ᴴ) * A 2 * U 3 := by simp [Matrix.mul_assoc]
        _ = (U 0)ᴴ * (A 0 * A 1 * A 2) * U 3 := by rw [hU 2, Matrix.mul_one]; simp [Matrix.mul_assoc]
    have h0123 : B 0 * B 1 * B 2 * B 3 = (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3) * U 4 := by
      rw [h012]; dsimp [B, next6]
      calc (U 0)ᴴ * (A 0 * A 1 * A 2) * U 3 * ((U 3)ᴴ * A 3 * U 4)
          = (U 0)ᴴ * (A 0 * A 1 * A 2) * (U 3 * (U 3)ᴴ) * A 3 * U 4 := by simp [Matrix.mul_assoc]
        _ = (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3) * U 4 := by
              rw [hU 3, Matrix.mul_one]; simp [Matrix.mul_assoc]
    have h01234 : B 0 * B 1 * B 2 * B 3 * B 4 = (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3 * A 4) * U 5 := by
      rw [h0123]; dsimp [B, next6]
      calc (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3) * U 4 * ((U 4)ᴴ * A 4 * U 5)
          = (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3) * (U 4 * (U 4)ᴴ) * A 4 * U 5 := by
              simp [Matrix.mul_assoc]
        _ = (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3 * A 4) * U 5 := by
              rw [hU 4, Matrix.mul_one]; simp [Matrix.mul_assoc]
    have h012345 : B 0 * B 1 * B 2 * B 3 * B 4 * B 5 =
        (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3 * A 4 * A 5) * U 0 := by
      rw [h01234]; dsimp [B, next6]
      calc (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3 * A 4) * U 5 * ((U 5)ᴴ * A 5 * U 0)
          = (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3 * A 4) * (U 5 * (U 5)ᴴ) * A 5 * U 0 := by
              simp [Matrix.mul_assoc]
        _ = (U 0)ᴴ * (A 0 * A 1 * A 2 * A 3 * A 4 * A 5) * U 0 := by
              rw [hU 5, Matrix.mul_one]; simp [Matrix.mul_assoc]
    rw [h012345, Matrix.trace_mul_comm, ← Matrix.mul_assoc, hU 0, Matrix.one_mul]

/-- **Constructive Generalized Hellmann–Feynman & Pulay Overlap-Derivative Law:**
for stationary generalized Stiefel orbitals `X(t)` (`X(t)ᴴ S(t) X(t) = 1`) satisfying the
Roothaan condition `F(t) X(t) = S(t) X(t) Λ` (`Λ = X(t)ᴴ F(t) X(t)`), with energy-weighted
Pulay density matrix `W_E = X(t) Λ X(t)ᴴ`:
`d/dt E(h(t), L, X(t)) = Re Tr(h' P) - Re Tr(W_E S')` (exact cancellation of `X'`!). -/
theorem generalized_hellmann_feynman_pulay_law {M N : ℕ}
    {h S : ℝ → Matrix (Fin M) (Fin M) ℂ}
    {h' S' : Matrix (Fin M) (Fin M) ℂ}
    (L : Matrix (Fin M) (Fin M) ℂ →ₗ[ℝ] Matrix (Fin M) (Fin M) ℂ)
    {X : ℝ → Matrix (Fin M) (Fin N) ℂ} {X' : Matrix (Fin M) (Fin N) ℂ} {t : ℝ}
    (hh_t : (h t)ᴴ = h t) (hS_t : (S t)ᴴ = S t)
    (hLherm : ∀ P, Pᴴ = P → (L P)ᴴ = L P)
    (hLsa : ∀ A B, realFrob A (L B) = realFrob (L A) B)
    (hh_d : ∀ i j, HasDerivAt (fun τ => h τ i j) (h' i j) t)
    (hS_d : ∀ i j, HasDerivAt (fun τ => S τ i j) (S' i j) t)
    (hX_d : ∀ i a, HasDerivAt (fun τ => X τ i a) (X' i a) t)
    (horth : ∀ τ, (X τ)ᴴ * S τ * X τ = 1)
    (hstat : fockOp (h t) L (stiefelProj (X t)) * X t =
      S t * X t * ((X t)ᴴ * fockOp (h t) L (stiefelProj (X t)) * X t)) :
    let Pt := stiefelProj (X t)
    let Ft := fockOp (h t) L Pt
    let W_E := X t * ((X t)ᴴ * Ft * X t) * (X t)ᴴ
    HasDerivAt (fun τ => electronicEnergy (h τ) L (X τ))
      (realFrob h' Pt - realFrob W_E S') t := by
  intro Pt Ft W_E
  -- Differentiate E(h(τ), L, X(τ)) = realFrob (h τ) (P τ) + (1/2) realFrob (P τ) (L (P τ))
  have hfix : HasDerivAt (fun τ => electronicEnergy (h t) L (X τ))
      (2 * realFrob (Ft * X t) X') t :=
    electronicEnergy_hasDerivAt (h t) hh_t L hLherm hLsa hX_d
  have hP_d : ∀ i j,
      HasDerivAt (fun τ => (stiefelProj (X τ) i j).re)
        ((X' * (X t)ᴴ + X t * X'ᴴ) i j).re t ∧
      HasDerivAt (fun τ => (stiefelProj (X τ) i j).im)
        ((X' * (X t)ᴴ + X t * X'ᴴ) i j).im t := by
    intro i j
    have hre := fun a => (hasDerivAt_re_im_of_complex (hX_d i a)).1
    have him := fun a => (hasDerivAt_re_im_of_complex (hX_d i a)).2
    have hjre := fun a => (hasDerivAt_re_im_of_complex (hX_d j a)).1
    have hjim := fun a => (hasDerivAt_re_im_of_complex (hX_d j a)).2
    constructor
    · have h1 := HasDerivAt.fun_sum fun a (_ : a ∈ Finset.univ) =>
        ((hre a).mul (hjre a)).add ((him a).mul (hjim a))
      convert h1 using 1
      · ext τ
        simp only [stiefelProj, Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.re_sum,
          Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im,
          Pi.add_apply, Pi.mul_apply]
        refine Finset.sum_congr rfl fun a _ => by ring
      · simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.add_re,
          Complex.re_sum, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun a _ => by ring
    · have h1 := HasDerivAt.fun_sum fun a (_ : a ∈ Finset.univ) =>
        ((him a).mul (hjre a)).sub ((hre a).mul (hjim a))
      convert h1 using 1
      · ext τ
        simp only [stiefelProj, Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.im_sum,
          Complex.mul_im, Complex.star_def, Complex.conj_re, Complex.conj_im,
          Pi.sub_apply, Pi.mul_apply]
        refine Finset.sum_congr rfl fun a _ => by ring
      · simp only [Matrix.add_apply, Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.add_im,
          Complex.im_sum, Complex.mul_im, Complex.star_def, Complex.conj_re, Complex.conj_im]
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun a _ => by ring
  have hh_reim : ∀ i j,
      HasDerivAt (fun τ => (h τ i j).re) (h' i j).re t ∧
      HasDerivAt (fun τ => (h τ i j).im) (h' i j).im t :=
    fun i j => hasDerivAt_re_im_of_complex (hh_d i j)
  have hh_sub : ∀ i j,
      HasDerivAt (fun τ => ((h τ - h t) i j).re) (h' i j).re t ∧
      HasDerivAt (fun τ => ((h τ - h t) i j).im) (h' i j).im t := by
    intro i j
    exact ⟨by simpa [Matrix.sub_apply] using (hh_reim i j).1.sub_const (h t i j).re,
           by simpa [Matrix.sub_apply] using (hh_reim i j).2.sub_const (h t i j).im⟩
  have hdiff_h : HasDerivAt (fun τ => realFrob (h τ - h t) (stiefelProj (X τ)))
      (realFrob h' Pt) t := by
    have h0 := hasDerivAt_realFrob_pair hh_sub hP_d
    have hz : realFrob (0 : Matrix (Fin M) (Fin M) ℂ) (X' * (X t)ᴴ + X t * X'ᴴ) = 0 := by
      unfold realFrob; simp
    simpa [sub_self, hz, Pt] using h0
  have htot0 : HasDerivAt (fun τ => electronicEnergy (h τ) L (X τ))
      (realFrob h' Pt + 2 * realFrob (Ft * X t) X') t := by
    have hadd := hdiff_h.add hfix
    convert hadd using 1
    ext τ
    simp only [Pi.add_apply]
    unfold electronicEnergy
    rw [realFrob_sub_left]
    ring
  -- Now prove 2 * realFrob (Ft * X t) X' = - realFrob W_E S' using stationarity + moving-basis law!
  have hmb := (moving_basis_metric_transport_law hX_d hS_d horth).1
  have hFt_herm : Ftᴴ = Ft := by
    dsimp [Ft, fockOp]
    rw [Matrix.conjTranspose_add, hh_t, hLherm Pt (stiefelProj_hermitian (X t))]
  set Λ : Matrix (Fin N) (Fin N) ℂ := (X t)ᴴ * Ft * X t
  have hΛ_herm : Λᴴ = Λ := by
    dsimp [Λ]
    simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, hFt_herm,
      Matrix.mul_assoc]
  have hpulay : 2 * realFrob (Ft * X t) X' = -realFrob W_E S' := by
    have hA : realFrob (Ft * X t) X' = realFrob Λ ((X t)ᴴ * S t * X') := by
      rw [hstat, realFrob_mul_left_adj]
      have hSXh : (S t * X t)ᴴ = (X t)ᴴ * S t := by rw [Matrix.conjTranspose_mul, hS_t]
      rw [hSXh, Matrix.mul_assoc]
    have hB : realFrob Λ (X'ᴴ * S t * X t) = realFrob Λ ((X t)ᴴ * S t * X') := by
      rw [realFrob_eq_trace_re, realFrob_eq_trace_re, hΛ_herm]
      have htr : (Λ * (X'ᴴ * S t * X t)).trace = star ((Λ * ((X t)ᴴ * S t * X')).trace) := by
        have hconj : (Λ * ((X t)ᴴ * S t * X'))ᴴ = (X'ᴴ * S t * X t) * Λ := by
          simp only [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose, hΛ_herm, hS_t,
            Matrix.mul_assoc]
        rw [← Matrix.trace_conjTranspose, hconj, Matrix.trace_mul_comm]
      rw [htr, Complex.star_def, Complex.conj_re]
    have hsum0 : realFrob Λ (X'ᴴ * S t * X t + (X t)ᴴ * S' * X t + (X t)ᴴ * S t * X') = 0 := by
      rw [hmb]; unfold realFrob; simp
    rw [realFrob_add_right, realFrob_add_right, hB] at hsum0
    have hW : realFrob W_E S' = realFrob Λ ((X t)ᴴ * S' * X t) := by
      dsimp [W_E, Λ]
      rw [Matrix.mul_assoc, realFrob_mul_left_adj, realFrob_comm, realFrob_mul_right_adj,
        Matrix.conjTranspose_conjTranspose, realFrob_comm]
    linarith
  rw [hpulay] at htot0
  simpa [sub_eq_add_neg] using htot0

/-- **Exact Index-1 Transition-State Saddle Law on Internal Coordinates `ℝ^d`:**
given a symmetric Hessian `H = Hᵀ`, unit unstable mode `v` (`v ⬝ᵥ v = 1`), negative eigenvalue
`H *ᵥ v = (-λ) • v` (`λ > 0`), and strict transverse positivity `∀ w, v ⬝ᵥ w = 0 → w ≠ 0 →
0 < w ⬝ᵥ (H *ᵥ w)`:
1. Strict negative curvature along `v`: `v ⬝ᵥ (H *ᵥ v) = -λ < 0`;
2. Exact orthogonal decomposition `x = (v ⬝ᵥ x) • v + w` with `v ⬝ᵥ w = 0` and
   `x ⬝ᵥ (H *ᵥ x) = -λ * (v ⬝ᵥ x)² + w ⬝ᵥ (H *ᵥ w)`;
3. **Strict Index-1 Certification:** NO 2-dimensional negative-semidefinite subspace exists —
   for ANY two linearly independent vectors `x₁, x₂`, some nonzero linear combination
   `y = c₁ • x₁ + c₂ • x₂ ≠ 0` has strictly positive curvature `0 < y ⬝ᵥ (H *ᵥ y)`! -/
theorem index_one_saddle_law {d : ℕ} {H : Matrix (Fin d) (Fin d) ℝ} (hH : Hᵀ = H)
    {v : Fin d → ℝ} {lam : ℝ} (hv : v ⬝ᵥ v = 1) (hlam : 0 < lam)
    (heig : H *ᵥ v = (-lam) • v)
    (htrans : ∀ w : Fin d → ℝ, v ⬝ᵥ w = 0 → w ≠ 0 → 0 < w ⬝ᵥ (H *ᵥ w)) :
    (v ⬝ᵥ (H *ᵥ v) = -lam ∧ v ⬝ᵥ (H *ᵥ v) < 0) ∧
    (∀ x : Fin d → ℝ,
      let α := v ⬝ᵥ x
      let w := x - α • v
      v ⬝ᵥ w = 0 ∧ x ⬝ᵥ (H *ᵥ x) = -lam * α ^ 2 + w ⬝ᵥ (H *ᵥ w)) ∧
    (∀ x₁ x₂ : Fin d → ℝ,
      (∀ c₁ c₂ : ℝ, c₁ • x₁ + c₂ • x₂ = 0 → c₁ = 0 ∧ c₂ = 0) →
      ∃ c₁ c₂ : ℝ, (c₁ ≠ 0 ∨ c₂ ≠ 0) ∧
        0 < (c₁ • x₁ + c₂ • x₂) ⬝ᵥ (H *ᵥ (c₁ • x₁ + c₂ • x₂))) := by
  have hv_curv : v ⬝ᵥ (H *ᵥ v) = -lam := by
    rw [heig, dotProduct_smul, smul_eq_mul, hv, mul_one]
  refine ⟨⟨hv_curv, by linarith⟩, ?_, ?_⟩
  · intro x α w
    have hvw : v ⬝ᵥ w = 0 := by
      dsimp [w, α]
      rw [dotProduct_sub, dotProduct_smul, smul_eq_mul, hv, mul_one, sub_self]
    have hx : x = α • v + w := by dsimp [w]; abel
    have hHw : v ⬝ᵥ (H *ᵥ w) = 0 := by
      have hsym : v ⬝ᵥ (H *ᵥ w) = (H *ᵥ v) ⬝ᵥ w := by
        rw [Matrix.dotProduct_mulVec, ← Matrix.vecMul_transpose, hH]
      rw [hsym, heig, smul_dotProduct, smul_eq_mul, hvw, mul_zero]
    have hwHv : w ⬝ᵥ (H *ᵥ v) = 0 := by
      rw [heig, dotProduct_smul, smul_eq_mul, dotProduct_comm w v, hvw, mul_zero]
    refine ⟨hvw, ?_⟩
    conv_lhs => rw [hx]
    rw [Matrix.mulVec_add, Matrix.mulVec_smul, add_dotProduct, dotProduct_add, dotProduct_add,
      smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul,
      hv_curv, hHw, hwHv]
    simp only [smul_eq_mul, mul_zero, add_zero, zero_add]
    ring
  · intro x₁ x₂ hli
    let a₁ : ℝ := v ⬝ᵥ x₁
    let a₂ : ℝ := v ⬝ᵥ x₂
    by_cases h1 : a₁ = 0
    · refine ⟨1, 0, Or.inl one_ne_zero, ?_⟩
      have hne : (1 : ℝ) • x₁ + (0 : ℝ) • x₂ ≠ 0 := by
        intro h0; exact one_ne_zero (hli 1 0 h0).1
      have horth : v ⬝ᵥ ((1 : ℝ) • x₁ + (0 : ℝ) • x₂) = 0 := by
        simp [a₁, h1]
      exact htrans _ horth hne
    · refine ⟨-a₂, a₁, Or.inr h1, ?_⟩
      have hne : (-a₂) • x₁ + a₁ • x₂ ≠ 0 := by
        intro h0; exact h1 (hli (-a₂) a₁ h0).2
      have horth : v ⬝ᵥ ((-a₂) • x₁ + a₁ • x₂) = 0 := by
        rw [dotProduct_add, dotProduct_smul, dotProduct_smul]
        simp only [smul_eq_mul]
        dsimp [a₁, a₂]; ring
      exact htrans _ horth hne

/-- **HEADLINE PART 3 (`.mathematics`) — CONTINUOUS CORRIDOR REWIRING, PERICYCLIC LOOP
INVARIANT, GENERALIZED PULAY GRADIENT & EXACT INDEX-1 SADDLE LAW:** -/
theorem continuous_corridor_rewiring_loop_and_saddle_law :
    ((∀ {a b : ℝ → ℝ}, ContinuousOn a (Icc 0 1) → ContinuousOn b (Icc 0 1) →
        b 0 < a 0 → a 1 < b 1 → ∃ s ∈ Ioo (0 : ℝ) 1, a s = b s) ∧
      (∀ x y : ℝ, min x y = (x + y - |x - y|) / 2 ∧ min x y ≤ (x + y) / 2 ∧
        (min x y = (x + y) / 2 ↔ x = y)) ∧
      min (1 - (0 : ℝ)) 0 < min (1 - (1 / 2 : ℝ)) (1 / 2)) ∧
    ((∀ (z : Fin 6 → ℂ) (θ : Fin 6 → ℝ),
        cyclicLoop6 (fun j =>
          Complex.exp (-Complex.I * (θ j : ℂ)) * z j *
            Complex.exp (Complex.I * (θ (next6 j) : ℂ))) = cyclicLoop6 z) ∧
      (∀ z : Fin 6 → ℂ, cyclicLoop6 (fun j => star (z j)) = star (cyclicLoop6 z)) ∧
      (∀ z : Fin 6 → ℂ, ‖cyclicLoop6 z‖ ≤ ((∑ j : Fin 6, ‖z j‖) / 6) ^ 6)) ∧
    (∀ {d : ℕ} {H : Matrix (Fin d) (Fin d) ℝ}, Hᵀ = H →
      ∀ {v : Fin d → ℝ} {lam : ℝ}, v ⬝ᵥ v = 1 → 0 < lam → H *ᵥ v = (-lam) • v →
      (∀ w : Fin d → ℝ, v ⬝ᵥ w = 0 → w ≠ 0 → 0 < w ⬝ᵥ (H *ᵥ w)) →
      ∀ x₁ x₂ : Fin d → ℝ,
        (∀ c₁ c₂ : ℝ, c₁ • x₁ + c₂ • x₂ = 0 → c₁ = 0 ∧ c₂ = 0) →
        ∃ c₁ c₂ : ℝ, (c₁ ≠ 0 ∨ c₂ ≠ 0) ∧
          0 < (c₁ • x₁ + c₂ • x₂) ⬝ᵥ (H *ᵥ (c₁ • x₁ + c₂ • x₂))) := by
  refine ⟨⟨corridor_rewiring_crossover_and_min_identity.1,
           corridor_rewiring_crossover_and_min_identity.2.2.1,
           corridor_rewiring_crossover_and_min_identity.2.2.2⟩,
          ⟨pericyclic_loop6_gauge_reversal_and_amgm.1,
           pericyclic_loop6_gauge_reversal_and_amgm.2.1,
           pericyclic_loop6_gauge_reversal_and_amgm.2.2.1⟩, ?_⟩
  intro d H hH v lam hv hlam heig htrans x₁ x₂ hli
  exact (index_one_saddle_law hH hv hlam heig htrans).2.2 x₁ x₂ hli

end ReactionPathwayAndSaddleGeometry

/-! ##########################################################################################
    PART 4 — UNIFIED RADIAL-TO-DEBYE ATOMIC FORM-FACTOR LAW, `E(3)` INVARIANCE,
             CONSTRUCTIVE 3D BALL-INTEGRAL DEBYE POSITIVITY (`I(k) ≥ 0`) & `L¹` TRANSFER
    ########################################################################################## -/

section RadialFormFactorAndDebyePositivity

/-- Unified radial-to-Debye atomic form factor for ANY finite nonnegative radial measure `μ`
(encompassing both continuum `ρ_rad(r) dr` and discrete Gauss–Legendre quadrature):
`f(μ, k) = ∫ r, Real.sinc (k * r) ∂μ`. -/
def radialFormFactor (μ : Measure ℝ) (k : ℝ) : ℝ :=
  ∫ r : ℝ, Real.sinc (k * r) ∂μ

/-- Discrete Gauss–Legendre quadrature radial form factor matching `EXP-LP-096`'s `R3D` export:
`f_quad(r, w, ρ, k) = ∑ q, w_q * ρ_q * sinc(k * r_q)`. -/
def quadFormFactor {Q : ℕ} (r w ρ : Fin Q → ℝ) (k : ℝ) : ℝ :=
  ∑ q : Fin Q, w q * ρ q * Real.sinc (k * r q)

/-- Exact molecular Debye scattering intensity `I(R, f, k) = ∑_{a,b} f_a f_b sinc(k ‖R_a - R_b‖₂)`. -/
def debyeSpectrum {A : ℕ} (R : Fin A → (Fin 3 → ℝ)) (f : Fin A → ℝ) (k : ℝ) : ℝ :=
  ∑ a : Fin A, ∑ b : Fin A, f a * f b * Real.sinc (k * Real.sqrt (sqDist3 (R a) (R b)))

/-- Unified finite-measure atomic form-factor identities:
`f(0) = Z`, `f(-k) = f(k)`, `|f(k)| ≤ Z` (with `Z = μ.real univ`), plus discrete GL quadrature
exactness and `L¹` radial-to-form-factor perturbation bound. -/
theorem radial_form_factor_identities {μ : Measure ℝ} [IsFiniteMeasure μ] :
    radialFormFactor μ 0 = μ.real Set.univ ∧
    (∀ k : ℝ, radialFormFactor μ (-k) = radialFormFactor μ k) ∧
    (∀ k : ℝ, |radialFormFactor μ k| ≤ μ.real Set.univ) := by
  refine ⟨?_, ?_, ?_⟩
  · unfold radialFormFactor
    simp [Real.sinc_zero]
  · intro k
    unfold radialFormFactor
    refine MeasureTheory.integral_congr_ae (Filter.Eventually.of_forall fun r => ?_)
    dsimp only
    rw [neg_mul, Real.sinc_neg]
  · intro k
    unfold radialFormFactor
    have hint : Integrable (fun r : ℝ => Real.sinc (k * r)) μ := by
      refine Integrable.of_bound
        ((Real.continuous_sinc.comp (continuous_const.mul continuous_id)).aestronglyMeasurable)
        1 (Filter.Eventually.of_forall fun r => ?_)
      simpa [Real.norm_eq_abs] using Real.abs_sinc_le_one (k * r)
    calc |∫ r : ℝ, Real.sinc (k * r) ∂μ|
        ≤ ∫ r : ℝ, |Real.sinc (k * r)| ∂μ := MeasureTheory.abs_integral_le_integral_abs
      _ ≤ ∫ _r : ℝ, (1 : ℝ) ∂μ := by
          refine MeasureTheory.integral_mono_of_nonneg
            (Filter.Eventually.of_forall fun r => abs_nonneg _)
            (integrable_const 1)
            (Filter.Eventually.of_forall fun r => Real.abs_sinc_le_one (k * r))
      _ = μ.real Set.univ := by simp

/-- Exact discrete quadrature form-factor properties & `L¹` quadrature stability. -/
theorem quad_form_factor_identities {Q : ℕ} (r w ρ₁ ρ₂ : Fin Q → ℝ)
    (hw : ∀ q, 0 ≤ w q) (hρ : ∀ q, 0 ≤ ρ₁ q) :
    quadFormFactor r w ρ₁ 0 = ∑ q : Fin Q, w q * ρ₁ q ∧
    (∀ k : ℝ, quadFormFactor r w ρ₁ (-k) = quadFormFactor r w ρ₁ k) ∧
    (∀ k : ℝ, |quadFormFactor r w ρ₁ k| ≤ ∑ q : Fin Q, w q * ρ₁ q) ∧
    (∀ k : ℝ, |quadFormFactor r w ρ₁ k - quadFormFactor r w ρ₂ k| ≤
      ∑ q : Fin Q, w q * |ρ₁ q - ρ₂ q|) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold quadFormFactor; simp [Real.sinc_zero]
  · intro k; unfold quadFormFactor
    refine Finset.sum_congr rfl fun q _ => by rw [neg_mul, Real.sinc_neg]
  · intro k; unfold quadFormFactor
    calc |∑ q : Fin Q, w q * ρ₁ q * Real.sinc (k * r q)|
        ≤ ∑ q : Fin Q, |w q * ρ₁ q * Real.sinc (k * r q)| := Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ q : Fin Q, w q * ρ₁ q := by
          refine Finset.sum_le_sum fun q _ => ?_
          rw [abs_mul, abs_of_nonneg (mul_nonneg (hw q) (hρ q))]
          exact mul_le_of_le_one_right (mul_nonneg (hw q) (hρ q)) (Real.abs_sinc_le_one _)
  · intro k; unfold quadFormFactor
    rw [← Finset.sum_sub_distrib]
    calc |∑ q : Fin Q, (w q * ρ₁ q * Real.sinc (k * r q) - w q * ρ₂ q * Real.sinc (k * r q))|
        ≤ ∑ q : Fin Q, |w q * ρ₁ q * Real.sinc (k * r q) - w q * ρ₂ q * Real.sinc (k * r q)| :=
            Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ q : Fin Q, w q * |ρ₁ q - ρ₂ q| := by
          refine Finset.sum_le_sum fun q _ => ?_
          have hfac : w q * ρ₁ q * Real.sinc (k * r q) - w q * ρ₂ q * Real.sinc (k * r q) =
              (w q * (ρ₁ q - ρ₂ q)) * Real.sinc (k * r q) := by ring
          rw [hfac, abs_mul, abs_mul, abs_of_nonneg (hw q)]
          exact mul_le_of_le_one_right (mul_nonneg (hw q) (abs_nonneg _)) (Real.abs_sinc_le_one _)

/-- Exact `E(3)` rigid-motion invariance of `debyeSpectrum` via `MolecularFieldGeometry`. -/
theorem debyeSpectrum_E3_invariant {A : ℕ}
    {Q : Matrix (Fin 3) (Fin 3) ℝ} (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (t : Fin 3 → ℝ) (R : Fin A → (Fin 3 → ℝ)) (f : Fin A → ℝ) (k : ℝ) :
    debyeSpectrum (fun a => Q *ᵥ R a + t) f k = debyeSpectrum R f k := by
  unfold debyeSpectrum
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  rw [sqDist3_orth_translate_invariant hQ t (R a) (R b)]

/-- Exact molecular Debye spectral transfer bound: if `|f_a| ≤ Z_a`, `|g_a| ≤ Z_a`,
`|f_a - g_a| ≤ ε_a`, then `|I(R, f, k) - I(R, g, k)| ≤ 2 (∑ Z_a) (∑ ε_a)`. -/
theorem debyeSpectrum_transfer_bound {A : ℕ}
    (R : Fin A → (Fin 3 → ℝ)) (f g Z ε : Fin A → ℝ) (k : ℝ)
    (hf : ∀ a, |f a| ≤ Z a) (hg : ∀ a, |g a| ≤ Z a) (hfg : ∀ a, |f a - g a| ≤ ε a) :
    |debyeSpectrum R f k - debyeSpectrum R g k| ≤
      2 * (∑ a : Fin A, Z a) * (∑ a : Fin A, ε a) := by
  unfold debyeSpectrum
  rw [← Finset.sum_sub_distrib]
  have hZnn : ∀ a, 0 ≤ Z a := fun a => le_trans (abs_nonneg _) (hf a)
  have hεnn : ∀ a, 0 ≤ ε a := fun a => le_trans (abs_nonneg _) (hfg a)
  calc |∑ a : Fin A, (∑ b : Fin A, f a * f b * Real.sinc (k * Real.sqrt (sqDist3 (R a) (R b))) -
                      ∑ b : Fin A, g a * g b * Real.sinc (k * Real.sqrt (sqDist3 (R a) (R b))))|
      ≤ ∑ a : Fin A, |∑ b : Fin A,
          (f a * f b - g a * g b) * Real.sinc (k * Real.sqrt (sqDist3 (R a) (R b)))| := by
        refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum fun a _ => ?_)
        rw [← Finset.sum_sub_distrib]
        exact le_of_eq (congrArg abs (Finset.sum_congr rfl fun b _ => by ring))
    _ ≤ ∑ a : Fin A, ∑ b : Fin A, (ε a * Z b + Z a * ε b) := by
        refine Finset.sum_le_sum fun a _ => le_trans (Finset.abs_sum_le_sum_abs _ _)
          (Finset.sum_le_sum fun b _ => ?_)
        rw [abs_mul]
        have hdiff : |f a * f b - g a * g b| ≤ ε a * Z b + Z a * ε b := by
          have hsp : f a * f b - g a * g b = (f a - g a) * f b + g a * (f b - g b) := by ring
          rw [hsp]
          refine le_trans (abs_add_le _ _) ?_
          rw [abs_mul, abs_mul]
          exact add_le_add
            (mul_le_mul (hfg a) (hf b) (abs_nonneg _) (hεnn a))
            (mul_le_mul (hg a) (hfg b) (abs_nonneg _) (hZnn a))
        exact le_trans (mul_le_of_le_one_right (abs_nonneg _) (Real.abs_sinc_le_one _)) hdiff
    _ = 2 * (∑ a : Fin A, Z a) * (∑ a : Fin A, ε a) := by
        simp_rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul]
        ring

/-! ### Constructive 3D Ball-Integral Proof of Debye Scattering Positivity (`I(k) ≥ 0`)
Zero assumed Fourier theorems: we build an explicit Householder `Q ∈ O(3)` aligning each
interatomic difference vector `d` onto `e₀`, evaluate the 3D ball integral
`J(t) = ∫_{‖q‖₂ ≤ t} ‖∑_a f_a exp(i q·R_a)‖² dq` via Fubini + exact 1D antiderivative,
differentiate to obtain `J'(t) = 4π t² debyeSpectrum R f t`, and conclude `I(k) ≥ 0` from
monotonicity of `J(t)`. -/

/-- Explicit Householder orthogonal matrix `Q ∈ O(3)` mapping `d ∈ ℝ³` to `![‖d‖₂, 0, 0]`. -/
private def alignAxisMatrix (d : Fin 3 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  let r := Real.sqrt (sqNorm3 d)
  let e : Fin 3 → ℝ := ![r, 0, 0]
  let u := d - e
  if sqNorm3 u = 0 then 1
  else 1 - (2 / sqNorm3 u) • Matrix.of (fun i j => u i * u j)

private lemma alignAxisMatrix_orth_and_maps (d : Fin 3 → ℝ) :
    alignAxisMatrix d ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧
    (alignAxisMatrix d)ᵀ *ᵥ d = ![Real.sqrt (sqNorm3 d), 0, 0] := by
  unfold alignAxisMatrix
  set r := Real.sqrt (sqNorm3 d)
  set e : Fin 3 → ℝ := ![r, 0, 0]
  set u := d - e
  have he_norm : sqNorm3 e = sqNorm3 d := by
    have he0 : e 0 = r := rfl
    have he1 : e 1 = 0 := rfl
    have he2 : e 2 = 0 := rfl
    have hcalc : sqNorm3 e = r ^ 2 := by
      unfold sqNorm3
      rw [Fin.sum_univ_three, he0, he1, he2]; ring
    rw [hcalc]
    exact Real.sq_sqrt (sqNorm3_nonneg d)
  dsimp only
  split_ifs with hu0
  · have hde : d = e := by
      funext k
      have hk : (u k) ^ 2 = 0 := by
        have hsum : ∑ i : Fin 3, (u i) ^ 2 = 0 := hu0
        exact (Finset.sum_eq_zero_iff_of_nonneg fun i _ => sq_nonneg _).mp hsum k (Finset.mem_univ k)
      exact sub_eq_zero.mp (sq_eq_zero_iff.mp hk)
    refine ⟨one_mem _, ?_⟩
    simp [hde]
  · set M : Matrix (Fin 3) (Fin 3) ℝ := Matrix.of (fun i j => u i * u j)
    set s : ℝ := sqNorm3 u
    have hs_ne : s ≠ 0 := hu0
    set Q : Matrix (Fin 3) (Fin 3) ℝ := 1 - (2 / s) • M
    have hQt : Qᵀ = Q := by
      ext i j
      simp [Q, M, Matrix.one_apply, eq_comm, mul_comm]
    have hMM : M * M = s • M := by
      ext i j
      simp only [M, s, sqNorm3, Matrix.mul_apply, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul,
        Fin.sum_univ_three]
      ring
    have hQQ : Qᵀ * Q = 1 := by
      rw [hQt]
      dsimp [Q]
      simp only [Matrix.sub_mul, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one,
        Matrix.smul_mul, Matrix.mul_smul, hMM, smul_smul]
      ext i j
      simp only [Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul]
      field_simp [hs_ne]; ring
    have hQmem : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ :=
      (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mpr hQQ
    have h2ud : 2 * (u ⬝ᵥ d) = s := by
      have : s = sqNorm3 d + sqNorm3 e - 2 * (e ⬝ᵥ d) := by
        simp only [s, sqNorm3, dotProduct, u, Pi.sub_apply, Fin.sum_univ_three]; ring
      have hdot : u ⬝ᵥ d = sqNorm3 d - e ⬝ᵥ d := by
        simp only [sqNorm3, dotProduct, u, Pi.sub_apply, Fin.sum_univ_three]; ring
      linarith
    have hMd : M *ᵥ d = (u ⬝ᵥ d) • u := by
      funext i
      simp only [M, Matrix.mulVec, dotProduct, Matrix.of_apply, Pi.smul_apply, smul_eq_mul,
        Fin.sum_univ_three]
      ring
    have hQd : Qᵀ *ᵥ d = e := by
      rw [hQt]
      dsimp [Q]
      rw [Matrix.sub_mulVec, Matrix.one_mulVec, Matrix.smul_mulVec, hMd, smul_smul]
      have hcoeff : (2 / s) * (u ⬝ᵥ d) = 1 := by
        rw [div_mul_eq_mul_div, h2ud, div_self hs_ne]
      rw [hcoeff, one_smul]
      funext i
      simp only [u, Pi.sub_apply]; ring
    exact ⟨hQmem, hQd⟩

/-- Closed-form 3D Euclidean ball integral kernel `g(r, t) = π ∫_{-t}^t (t² - z²) cos(r z) dz`. -/
private def ballCosIntegral (r t : ℝ) : ℝ :=
  if r = 0 then (4 / 3 : ℝ) * Real.pi * t ^ 3
  else Real.pi * ((4 / r ^ 3) * Real.sin (r * t) - (4 * t / r ^ 2) * Real.cos (r * t))

private lemma ballCosIntegral_hasDerivAt (r t : ℝ) :
    HasDerivAt (fun τ => ballCosIntegral r τ) (4 * Real.pi * t ^ 2 * Real.sinc (t * r)) t := by
  unfold ballCosIntegral
  split_ifs with hr
  · subst hr
    simp only [mul_zero, Real.sinc_zero, mul_one]
    have h := (hasDerivAt_pow 3 t).const_mul ((4 / 3 : ℝ) * Real.pi)
    convert h using 1; ring
  · have hlinr : HasDerivAt (fun τ => r * τ) r t := by
      simpa using (hasDerivAt_id t).const_mul r
    have hsin : HasDerivAt (fun τ => Real.sin (r * τ)) (Real.cos (r * t) * r) t :=
      hlinr.sin
    have hcos : HasDerivAt (fun τ => Real.cos (r * τ)) (-(Real.sin (r * t)) * r) t :=
      hlinr.cos
    have ht1 : HasDerivAt (fun τ => (4 / r ^ 3) * Real.sin (r * τ))
        ((4 / r ^ 3) * (Real.cos (r * t) * r)) t := hsin.const_mul _
    have ht2 : HasDerivAt (fun τ => (4 * τ / r ^ 2) * Real.cos (r * τ))
        (((4 / r ^ 2) * Real.cos (r * t)) + (4 * t / r ^ 2) * (-(Real.sin (r * t)) * r)) t := by
      have hlin : HasDerivAt (fun τ => 4 * τ / r ^ 2) (4 / r ^ 2) t := by
        have h1 := ((hasDerivAt_id t).const_mul 4).div_const (r ^ 2)
        simpa [mul_one] using h1
      exact hlin.mul hcos
    have htot := (ht1.sub ht2).const_mul Real.pi
    convert htot using 1
    by_cases ht0 : t = 0
    · subst ht0
      simp only [zero_mul, mul_zero, Real.sin_zero, Real.cos_zero, mul_one, neg_zero, zero_div,
        add_zero, zero_pow (by decide : 2 ≠ 0)]
      field_simp [hr]; ring
    · have htr : t * r ≠ 0 := mul_ne_zero ht0 hr
      rw [Real.sinc_of_ne_zero htr, mul_comm t r]
      field_simp [hr, ht0]
      ring

private lemma intervalIntegral_parabola_cos (r t : ℝ) :
    Real.pi * (∫ z in (-t)..t, (t ^ 2 - z ^ 2) * Real.cos (r * z)) = ballCosIntegral r t := by
  unfold ballCosIntegral
  split_ifs with hr
  · subst hr
    simp only [zero_mul, Real.cos_zero, mul_one]
    have hderiv : ∀ z ∈ Set.uIcc (-t) t,
        HasDerivAt (fun u => t ^ 2 * u - u ^ 3 / 3) (t ^ 2 - z ^ 2) z := fun z _ => by
      have h1 : HasDerivAt (fun u => t ^ 2 * u) (t ^ 2) z := by
        simpa using (hasDerivAt_id z).const_mul (t ^ 2)
      have h2 : HasDerivAt (fun u => u ^ 3 / 3) (z ^ 2) z := by
        have := (hasDerivAt_pow 3 z).div_const 3
        convert this using 1; ring
      exact h1.sub h2
    have hint : IntervalIntegrable (fun z => t ^ 2 - z ^ 2) volume (-t) t :=
      (continuous_const.sub (continuous_pow 2)).intervalIntegrable _ _
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
    ring
  · let G : ℝ → ℝ := fun z =>
      ((t ^ 2 - z ^ 2) / r + 2 / r ^ 3) * Real.sin (r * z) - (2 * z / r ^ 2) * Real.cos (r * z)
    have hderiv : ∀ z ∈ Set.uIcc (-t) t,
        HasDerivAt G ((t ^ 2 - z ^ 2) * Real.cos (r * z)) z := fun z _ => by
      have hp : HasDerivAt (fun u => (t ^ 2 - u ^ 2) / r + 2 / r ^ 3) (-(2 * z) / r) z := by
        have h1 := ((hasDerivAt_const z (t ^ 2)).sub (hasDerivAt_pow 2 z)).div_const r
        have h2 := h1.add_const (2 / r ^ 3)
        convert h2 using 1; ring
      have hlinr : HasDerivAt (fun u => r * u) r z := by
        simpa using (hasDerivAt_id z).const_mul r
      have hsin : HasDerivAt (fun u => Real.sin (r * u)) (Real.cos (r * z) * r) z := hlinr.sin
      have hq : HasDerivAt (fun u => 2 * u / r ^ 2) (2 / r ^ 2) z := by
        have h1 := ((hasDerivAt_id z).const_mul 2).div_const (r ^ 2)
        simpa [mul_one] using h1
      have hcos : HasDerivAt (fun u => Real.cos (r * u)) (-(Real.sin (r * z)) * r) z := hlinr.cos
      have htot := (hp.mul hsin).sub (hq.mul hcos)
      convert htot using 1
      field_simp [hr]; ring
    have hint : IntervalIntegrable (fun z => (t ^ 2 - z ^ 2) * Real.cos (r * z)) volume (-t) t :=
      ((continuous_const.sub (continuous_pow 2)).mul
        (Real.continuous_cos.comp (continuous_const.mul continuous_id))).intervalIntegrable _ _
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint]
    dsimp [G]
    rw [mul_neg, Real.sin_neg, Real.cos_neg]
    field_simp [hr]; ring

/-- Exact 2D disk area `{p : Fin 2 → ℝ | (p 0)² + (p 1)² ≤ s}` equals `ENNReal.ofReal (π * s)`
for `s ≥ 0`. -/
private lemma volume_disk_fin2 {s : ℝ} (hs : 0 ≤ s) :
    (volume : Measure (Fin 2 → ℝ)).real {p : Fin 2 → ℝ | (p 0) ^ 2 + (p 1) ^ 2 ≤ s} =
      Real.pi * s := by
  let e : (Fin 2 → ℝ) ≃ᵐ ℂ :=
    (MeasurableEquiv.finTwoArrow (α := ℝ)).trans Complex.measurableEquivRealProd.symm
  have hmp : MeasurePreserving e volume volume := by
    have h1 : MeasurePreserving (MeasurableEquiv.finTwoArrow (α := ℝ)) volume volume :=
      MeasureTheory.volume_preserving_finTwoArrow ℝ
    have h2 : MeasurePreserving Complex.measurableEquivRealProd.symm volume volume :=
      Complex.volume_preserving_equiv_real_prod.symm
    exact h2.comp h1
  have hpre : {p : Fin 2 → ℝ | (p 0) ^ 2 + (p 1) ^ 2 ≤ s} =
      e ⁻¹' Metric.closedBall (0 : ℂ) (Real.sqrt s) := by
    ext p
    simp only [Set.mem_setOf_eq, Set.mem_preimage, Metric.mem_closedBall, dist_zero_right, e,
      MeasurableEquiv.trans_apply, MeasurableEquiv.finTwoArrow_apply]
    have hnorm : ‖Complex.measurableEquivRealProd.symm (p 0, p 1)‖ =
        Real.sqrt ((p 0) ^ 2 + (p 1) ^ 2) := by
      have hre : (Complex.measurableEquivRealProd.symm (p 0, p 1)).re = p 0 := rfl
      have him : (Complex.measurableEquivRealProd.symm (p 0, p 1)).im = p 1 := rfl
      rw [Complex.norm_def, Complex.normSq_apply, hre, him]
      congr 1; ring
    rw [hnorm, Real.sqrt_le_sqrt_iff hs]
  rw [hpre, Measure.real_def, hmp.measure_preimage_equiv, Complex.volume_closedBall]
  rw [ENNReal.toReal_mul, ENNReal.toReal_pow, ENNReal.toReal_ofReal (Real.sqrt_nonneg s),
    Real.sq_sqrt hs, ENNReal.coe_toReal]
  change s * Real.pi = Real.pi * s
  ring

/-- Exact 3D Euclidean ball integral of `cos(q · d)` on `{q : Fin 3 → ℝ | sqNorm3 q ≤ t²}`:
evaluates constructively to `ballCosIntegral (Real.sqrt (sqNorm3 d)) t` for `t ≥ 0`. -/
private lemma ball_integral_cos_eq (d : Fin 3 → ℝ) {t : ℝ} (ht : 0 ≤ t) :
    ∫ q in {q : Fin 3 → ℝ | sqNorm3 q ≤ t ^ 2}, Real.cos (dotProduct q d) =
      ballCosIntegral (Real.sqrt (sqNorm3 d)) t := by
  obtain ⟨hQ, hQd⟩ := alignAxisMatrix_orth_and_maps d
  set Q := alignAxisMatrix d
  set r := Real.sqrt (sqNorm3 d)
  -- Step 1: Rotate q ↦ Q *ᵥ q (linear equivalence with |det Q| = 1 preserves volume & ball)
  have hQdet_abs : |Q.det| = 1 := by
    rcases orth_det_eq_one_or_neg_one hQ with h1 | hneg1
    · rw [h1, abs_one]
    · rw [hneg1, abs_neg, abs_one]
  have hQunit : IsUnit Q.det := isUnit_iff_ne_zero.mpr (by intro h0; rw [h0, abs_zero] at hQdet_abs; norm_num at hQdet_abs)
  let eQ : (Fin 3 → ℝ) ≃ₗ[ℝ] (Fin 3 → ℝ) := Matrix.toLin' Q |>.equivOfDetNeZero (by
    rw [LinearMap.det_toLin']; exact hQunit.ne_zero)
  have hmpQ : MeasurePreserving eQ volume volume := by
    have hmeas : Measurable (eQ : (Fin 3 → ℝ) → (Fin 3 → ℝ)) :=
      eQ.toContinuousLinearEquiv.continuous.measurable
    refine ⟨hmeas, ?_⟩
    ext s hs
    rw [Measure.map_apply hmeas hs]
    have hdet_eq : LinearMap.det (eQ : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ)) = Q.det := by
      have : (eQ : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ)) = Matrix.toLin' Q := rfl
      rw [this, LinearMap.det_toLin']
    have hdet_symm : |LinearMap.det (eQ.symm : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ))| = 1 := by
      have hmul : LinearMap.det (eQ : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ)) *
          LinearMap.det (eQ.symm : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ)) = 1 := by
        rw [← LinearMap.det_comp, LinearEquiv.comp_symm, LinearMap.det_id]
      have habs : |LinearMap.det (eQ : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ))| *
          |LinearMap.det (eQ.symm : (Fin 3 → ℝ) →ₗ[ℝ] (Fin 3 → ℝ))| = 1 := by
        rw [← abs_mul, hmul, abs_one]
      rw [hdet_eq, hQdet_abs, one_mul] at habs
      exact habs
    have hpre := MeasureTheory.Measure.addHaar_preimage_linearEquiv (μ := (volume : Measure (Fin 3 → ℝ))) eQ s
    rw [hdet_symm, ENNReal.ofReal_one, one_mul] at hpre
    exact hpre
  have heQ_apply : ∀ q, eQ q = Q *ᵥ q := fun _ => rfl
  have hball_pre : eQ ⁻¹' {q : Fin 3 → ℝ | sqNorm3 q ≤ t ^ 2} =
      {q : Fin 3 → ℝ | sqNorm3 q ≤ t ^ 2} := by
    ext q
    simp only [Set.mem_preimage, Set.mem_setOf_eq, heQ_apply, sqNorm3_orth_invariant hQ]
  have hdot_rot : ∀ q : Fin 3 → ℝ, dotProduct (eQ q) d = r * q 0 := by
    intro q
    have htr : dotProduct (Q *ᵥ q) d = dotProduct q (Qᵀ *ᵥ d) := by
      simp [dotProduct, Matrix.mulVec, Matrix.transpose_apply, Fin.sum_univ_three]; ring
    rw [heQ_apply, htr, hQd]
    simp [dotProduct, Fin.sum_univ_three, mul_comm]
  have hrot : ∫ q in {q : Fin 3 → ℝ | sqNorm3 q ≤ t ^ 2}, Real.cos (dotProduct q d) =
      ∫ q in {q : Fin 3 → ℝ | sqNorm3 q ≤ t ^ 2}, Real.cos (r * q 0) := by
    have hch := hmpQ.setIntegral_preimage_emb eQ.toContinuousLinearEquiv.toHomeomorph.measurableEmbedding
      (fun q => Real.cos (dotProduct q d)) {q : Fin 3 → ℝ | sqNorm3 q ≤ t ^ 2}
    rw [hball_pre] at hch
    rw [← hch]
    refine MeasureTheory.setIntegral_congr_fun
      (isClosed_le (continuous_finsetSum _ fun k _ => (continuous_apply k).pow 2) continuous_const).measurableSet
      fun q _ => by rw [hdot_rot q]
  rw [hrot]
  -- Step 2: Split Fin 3 → ℝ into ℝ × (Fin 2 → ℝ) via volume_preserving_piFinSuccAbove
  let eSplit : (Fin 3 → ℝ) ≃ᵐ ℝ × (Fin 2 → ℝ) :=
    MeasurableEquiv.piFinSuccAbove (fun _ : Fin 3 => ℝ) 0
  have hmpSplit : MeasurePreserving eSplit volume (volume.prod volume) :=
    MeasureTheory.volume_preserving_piFinSuccAbove (fun _ : Fin 3 => ℝ) 0
  let B3 : Set (Fin 3 → ℝ) := {q | sqNorm3 q ≤ t ^ 2}
  let Bprod : Set (ℝ × (Fin 2 → ℝ)) := {p | p.1 ^ 2 + ((p.2 0) ^ 2 + (p.2 1) ^ 2) ≤ t ^ 2}
  have hsplit_pre : eSplit ⁻¹' Bprod = B3 := by
    ext q
    have h0 : (eSplit q).1 = q 0 := rfl
    have h1 : (eSplit q).2 0 = q 1 := rfl
    have h2 : (eSplit q).2 1 = q 2 := rfl
    simp only [Set.mem_preimage, Bprod, B3, Set.mem_setOf_eq, sqNorm3, Fin.sum_univ_three, h0, h1, h2]
    constructor <;> intro h <;> linarith
  have hprod_eq :
      ∫ q in B3, Real.cos (r * q 0) =
        ∫ p in Bprod, Real.cos (r * p.1) ∂(volume.prod volume) := by
    have hch := hmpSplit.setIntegral_preimage_emb eSplit.measurableEmbedding
      (fun p : ℝ × (Fin 2 → ℝ) => Real.cos (r * p.1)) Bprod
    rw [hsplit_pre] at hch
    simpa [eSplit] using hch
  rw [hprod_eq]
  -- Step 3: Fubini on Bprod = indicator integral over ℝ × (Fin 2 → ℝ)
  have hBprod_meas : MeasurableSet Bprod := by
    have hcont : Continuous (fun p : ℝ × (Fin 2 → ℝ) => p.1 ^ 2 + (p.2 0 ^ 2 + p.2 1 ^ 2)) :=
      (continuous_fst.pow 2).add
        ((((continuous_apply (0 : Fin 2)).comp continuous_snd).pow 2).add
         (((continuous_apply (1 : Fin 2)).comp continuous_snd).pow 2))
    exact (isClosed_le hcont continuous_const).measurableSet
  have hBprod_sub : Bprod ⊆ Set.Icc (-t) t ×ˢ (Set.univ.pi fun _ : Fin 2 => Set.Icc (-t) t) := by
    rintro ⟨z, p⟩ hp
    simp only [Bprod, Set.mem_setOf_eq] at hp
    have hz : -t ≤ z ∧ z ≤ t :=
      ⟨by nlinarith [sq_nonneg (p 0), sq_nonneg (p 1)],
       by nlinarith [sq_nonneg (p 0), sq_nonneg (p 1)]⟩
    have hp0 : -t ≤ p 0 ∧ p 0 ≤ t :=
      ⟨by nlinarith [sq_nonneg z, sq_nonneg (p 1)],
       by nlinarith [sq_nonneg z, sq_nonneg (p 1)]⟩
    have hp1 : -t ≤ p 1 ∧ p 1 ≤ t :=
      ⟨by nlinarith [sq_nonneg z, sq_nonneg (p 0)],
       by nlinarith [sq_nonneg z, sq_nonneg (p 0)]⟩
    refine ⟨hz, fun i _ => ?_⟩
    fin_cases i
    · exact hp0
    · exact hp1
  have hBprod_fin : (volume.prod volume) Bprod < ⊤ := by
    refine lt_of_le_of_lt (measure_mono hBprod_sub) ?_
    rw [Measure.prod_prod, MeasureTheory.volume_pi, Measure.pi_pi]
    exact ENNReal.mul_lt_top measure_Icc_lt_top
      (ENNReal.prod_lt_top fun _ _ => measure_Icc_lt_top)
  haveI : IsFiniteMeasure ((volume.prod volume).restrict Bprod) :=
    ⟨by rw [Measure.restrict_apply_univ]; exact hBprod_fin⟩
  have hint_on : IntegrableOn (fun p : ℝ × (Fin 2 → ℝ) => Real.cos (r * p.1)) Bprod
      (volume.prod volume) := by
    refine Integrable.of_bound
      ((Real.continuous_cos.comp (continuous_const.mul continuous_fst)).aestronglyMeasurable)
      1 (Filter.Eventually.of_forall fun p => ?_)
    simpa [Real.norm_eq_abs] using Real.abs_cos_le_one (r * p.1)
  have hint_prod : Integrable (Bprod.indicator fun p : ℝ × (Fin 2 → ℝ) => Real.cos (r * p.1))
      (volume.prod volume) :=
    hint_on.integrable_indicator hBprod_meas
  rw [← MeasureTheory.integral_indicator hBprod_meas, MeasureTheory.integral_prod _ hint_prod]
  have hinner : ∀ z : ℝ,
      (∫ p : Fin 2 → ℝ, Bprod.indicator (fun q : ℝ × (Fin 2 → ℝ) => Real.cos (r * q.1)) (z, p)) =
        (Set.Icc (-t) t).indicator (fun u => Real.pi * ((t ^ 2 - u ^ 2) * Real.cos (r * u))) z := by
    intro z
    by_cases hz : z ∈ Set.Icc (-t) t
    · have hs : 0 ≤ t ^ 2 - z ^ 2 := by nlinarith [hz.1, hz.2]
      let D : Set (Fin 2 → ℝ) := {p | (p 0) ^ 2 + (p 1) ^ 2 ≤ t ^ 2 - z ^ 2}
      have hD_meas : MeasurableSet D :=
        (isClosed_le (((continuous_apply 0).pow 2).add ((continuous_apply 1).pow 2))
          continuous_const).measurableSet
      have hfun : (fun p : Fin 2 → ℝ =>
            Bprod.indicator (fun q : ℝ × (Fin 2 → ℝ) => Real.cos (r * q.1)) (z, p)) =
          D.indicator (fun _ => Real.cos (r * z)) := by
        funext p
        by_cases hp : p ∈ D
        · have hbp : (z, p) ∈ Bprod := by
            simp only [D, Set.mem_setOf_eq] at hp
            simp only [Bprod, Set.mem_setOf_eq]; linarith
          simp [hp, hbp]
        · have hbp : (z, p) ∉ Bprod := by
            simp only [D, Set.mem_setOf_eq] at hp
            simp only [Bprod, Set.mem_setOf_eq]; linarith
          simp [hp, hbp]
      rw [hfun, MeasureTheory.integral_indicator_const _ hD_meas, smul_eq_mul,
        volume_disk_fin2 hs, Set.indicator_of_mem hz]
      ring
    · have hz2 : t ^ 2 < z ^ 2 := by
        simp only [Set.mem_Icc, not_and_or, not_le] at hz
        rcases hz with hlt | hgt <;> nlinarith
      have hfun : (fun p : Fin 2 → ℝ =>
            Bprod.indicator (fun q : ℝ × (Fin 2 → ℝ) => Real.cos (r * q.1)) (z, p)) =
          fun _ => (0 : ℝ) := by
        funext p
        have hbp : (z, p) ∉ Bprod := by
          simp only [Bprod, Set.mem_setOf_eq]
          nlinarith [sq_nonneg (p 0), sq_nonneg (p 1)]
        simp [hbp]
      rw [hfun, MeasureTheory.integral_zero, Set.indicator_of_notMem hz]
  simp_rw [hinner]
  rw [MeasureTheory.integral_indicator measurableSet_Icc, MeasureTheory.integral_Icc_eq_integral_Ioc,
    ← intervalIntegral.integral_of_le (by linarith : -t ≤ t),
    intervalIntegral.integral_const_mul, intervalIntegral_parabola_cos]

/-- **Constructive 3D Ball-Integral Proof of Molecular Debye Scattering Positivity (`I(k) ≥ 0`):**
proved strictly from Lebesgue `MeasureTheory.volume` on `ℝ³` with ZERO assumed Fourier theorems,
holding for EVERY real `k`, EVERY atom geometry `R : Fin A → (Fin 3 → ℝ)`, and EVERY real
atomic form-factor vector `f : Fin A → ℝ`. -/
theorem debyeSpectrum_nonneg {A : ℕ} (R : Fin A → (Fin 3 → ℝ)) (f : Fin A → ℝ) (k : ℝ) :
    0 ≤ debyeSpectrum R f k := by
  -- Helper: k > 0 via monotonicity of the 3D ball integral J(t)
  have hpos_case : ∀ t : ℝ, 0 < t → 0 ≤ debyeSpectrum R f t := by
    intro k0 hk0
    let B3 : ℝ → Set (Fin 3 → ℝ) := fun t => {q | sqNorm3 q ≤ t ^ 2}
    let g_int : (Fin 3 → ℝ) → ℝ := fun q =>
      Complex.normSq (∑ a : Fin A, (f a : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R a) : ℝ) : ℂ)))
    let J : ℝ → ℝ := fun t => ∫ q in B3 t, g_int q
    let J_closed : ℝ → ℝ := fun t =>
      ∑ a : Fin A, ∑ b : Fin A,
        f a * f b * ballCosIntegral (Real.sqrt (sqDist3 (R a) (R b))) t
    -- Pointwise expansion of g_int(q) = ∑_a ∑_b f_a f_b cos(q · (R_a - R_b))
    have hg_expand : ∀ q : Fin 3 → ℝ,
        g_int q = ∑ a : Fin A, ∑ b : Fin A, f a * f b * Real.cos (dotProduct q (R a - R b)) := by
      intro q
      dsimp [g_int]
      have hre : ∀ z : ℂ, (Complex.normSq z : ℂ) = z * star z := fun z => by
        rw [Complex.star_def, Complex.mul_conj]
      have hcast : (Complex.normSq (∑ a : Fin A,
            (f a : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R a) : ℝ) : ℂ))) : ℝ) =
          ((∑ a : Fin A, (f a : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R a) : ℝ) : ℂ))) *
           star (∑ b : Fin A, (f b : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R b) : ℝ) : ℂ)))).re := by
        rw [← hre, Complex.ofReal_re]
      rw [hcast, star_sum, Finset.sum_mul]
      rw [Complex.re_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum, Complex.re_sum]
      refine Finset.sum_congr rfl fun b _ => ?_
      have hstar : star ((f b : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R b) : ℝ) : ℂ))) =
          (f b : ℂ) * Complex.exp (-(Complex.I * ((dotProduct q (R b) : ℝ) : ℂ))) := by
        rw [star_mul', Complex.star_def, Complex.conj_ofReal, ← Complex.exp_conj]
        congr 1
        simp [Complex.conj_I, Complex.conj_ofReal]
      rw [hstar]
      have hmul : ((f a : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R a) : ℝ) : ℂ))) *
          ((f b : ℂ) * Complex.exp (-(Complex.I * ((dotProduct q (R b) : ℝ) : ℂ)))) =
          ((f a * f b : ℝ) : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R a - R b) : ℝ) : ℂ)) := by
        have hdot : dotProduct q (R a - R b) = dotProduct q (R a) - dotProduct q (R b) := by
          simp [dotProduct_sub]
        have hexp : Complex.I * ((dotProduct q (R a) : ℝ) : ℂ) +
            -(Complex.I * ((dotProduct q (R b) : ℝ) : ℂ)) =
            Complex.I * (((dotProduct q (R a - R b) : ℝ) : ℂ)) := by
          rw [hdot]; push_cast; ring
        calc ((f a : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R a) : ℝ) : ℂ))) *
              ((f b : ℂ) * Complex.exp (-(Complex.I * ((dotProduct q (R b) : ℝ) : ℂ))))
            = ((f a * f b : ℝ) : ℂ) *
              (Complex.exp (Complex.I * ((dotProduct q (R a) : ℝ) : ℂ)) *
               Complex.exp (-(Complex.I * ((dotProduct q (R b) : ℝ) : ℂ)))) := by
                push_cast; ring
          _ = ((f a * f b : ℝ) : ℂ) * Complex.exp (Complex.I * ((dotProduct q (R a - R b) : ℝ) : ℂ)) := by
                rw [← Complex.exp_add, hexp]
      rw [hmul, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
      set θ : ℝ := dotProduct q (R a - R b)
      have hce : (Complex.exp (Complex.I * (θ : ℂ))).re = Real.cos θ := by
        rw [mul_comm Complex.I, Complex.exp_mul_I]
        simp [Complex.cos_ofReal_re, Complex.sin_ofReal_im]
      rw [hce]
    -- Finite measure of B3(t) for t ≥ 0
    have hB3_fin : ∀ t ≥ 0, (volume : Measure (Fin 3 → ℝ)) (B3 t) < ⊤ := by
      intro t ht
      have hsub : B3 t ⊆ Set.univ.pi (fun _ : Fin 3 => Set.Icc (-t) t) := by
        intro q hq k _
        simp only [B3, Set.mem_setOf_eq, sqNorm3, Fin.sum_univ_three] at hq
        have hq0 : -t ≤ q 0 ∧ q 0 ≤ t :=
          ⟨by nlinarith [sq_nonneg (q 1), sq_nonneg (q 2)],
           by nlinarith [sq_nonneg (q 1), sq_nonneg (q 2)]⟩
        have hq1 : -t ≤ q 1 ∧ q 1 ≤ t :=
          ⟨by nlinarith [sq_nonneg (q 0), sq_nonneg (q 2)],
           by nlinarith [sq_nonneg (q 0), sq_nonneg (q 2)]⟩
        have hq2 : -t ≤ q 2 ∧ q 2 ≤ t :=
          ⟨by nlinarith [sq_nonneg (q 0), sq_nonneg (q 1)],
           by nlinarith [sq_nonneg (q 0), sq_nonneg (q 1)]⟩
        fin_cases k
        · exact hq0
        · exact hq1
        · exact hq2
      refine lt_of_le_of_lt (measure_mono hsub) ?_
      rw [MeasureTheory.volume_pi, Measure.pi_pi]
      exact ENNReal.prod_lt_top fun _ _ => measure_Icc_lt_top
    -- J(t) = J_closed(t) for all t ≥ 0
    have hJ_eq : ∀ t ≥ 0, J t = J_closed t := by
      intro t ht
      haveI : IsFiniteMeasure ((volume : Measure (Fin 3 → ℝ)).restrict (B3 t)) :=
        ⟨by rw [Measure.restrict_apply_univ]; exact hB3_fin t ht⟩
      have hint_term : ∀ a b : Fin A,
          IntegrableOn (fun q : Fin 3 → ℝ => f a * f b * Real.cos (dotProduct q (R a - R b)))
            (B3 t) volume := by
        intro a b
        have hcont : Continuous (fun q : Fin 3 → ℝ =>
            f a * f b * Real.cos (dotProduct q (R a - R b))) := by
          refine continuous_const.mul (Real.continuous_cos.comp ?_)
          simp only [dotProduct]
          exact continuous_finsetSum _ fun k _ => (continuous_apply k).mul continuous_const
        refine Integrable.of_bound hcont.aestronglyMeasurable |f a * f b|
          (Filter.Eventually.of_forall fun q => ?_)
        rw [Real.norm_eq_abs, abs_mul]
        exact mul_le_of_le_one_right (abs_nonneg _) (Real.abs_cos_le_one _)
      dsimp [J, J_closed]
      simp_rw [hg_expand]
      rw [MeasureTheory.integral_finsetSum _ (fun a _ => integrable_finsetSum _ fun b _ => hint_term a b)]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [MeasureTheory.integral_finsetSum _ (fun b _ => hint_term a b)]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [MeasureTheory.integral_const_mul]
      exact congrArg (fun x => f a * f b * x) (ball_integral_cos_eq (R a - R b) ht)
    -- J_closed has exact derivative 4π t² debyeSpectrum R f t
    have hJ_deriv : HasDerivAt J_closed (4 * Real.pi * k0 ^ 2 * debyeSpectrum R f k0) k0 := by
      have hd : HasDerivAt J_closed
          (∑ a : Fin A, ∑ b : Fin A,
            f a * f b * (4 * Real.pi * k0 ^ 2 *
              Real.sinc (k0 * Real.sqrt (sqDist3 (R a) (R b))))) k0 :=
        HasDerivAt.fun_sum fun a _ => HasDerivAt.fun_sum fun b _ =>
          (ballCosIntegral_hasDerivAt (Real.sqrt (sqDist3 (R a) (R b))) k0).const_mul (f a * f b)
      convert hd using 1
      unfold debyeSpectrum
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun a _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun b _ => by ring
    -- J is monotone on [0, ∞)
    have hJ_mono : MonotoneOn J (Set.Ici 0) := by
      intro t₁ ht₁ t₂ ht₂ hle
      have ht₁0 : 0 ≤ t₁ := Set.mem_Ici.mp ht₁
      have ht₂0 : 0 ≤ t₂ := Set.mem_Ici.mp ht₂
      haveI : IsFiniteMeasure ((volume : Measure (Fin 3 → ℝ)).restrict (B3 t₂)) :=
        ⟨by rw [Measure.restrict_apply_univ]; exact hB3_fin t₂ ht₂0⟩
      have hsub : B3 t₁ ⊆ B3 t₂ := fun q hq => by
        simp only [B3, Set.mem_setOf_eq] at hq ⊢
        nlinarith
      have hcont_g : Continuous g_int := by
        have hsum : Continuous (fun q : Fin 3 → ℝ =>
            ∑ a : Fin A, ∑ b : Fin A, f a * f b * Real.cos (dotProduct q (R a - R b))) :=
          continuous_finsetSum _ fun a _ => continuous_finsetSum _ fun b _ =>
            continuous_const.mul (Real.continuous_cos.comp
              (continuous_finsetSum _ fun k _ => (continuous_apply k).mul continuous_const))
        convert hsum using 1
        funext q; exact hg_expand q
      have hbdd : ∃ C : ℝ, ∀ q : Fin 3 → ℝ, ‖g_int q‖ ≤ C := by
        refine ⟨∑ a : Fin A, ∑ b : Fin A, |f a * f b|, fun q => ?_⟩
        rw [hg_expand q, Real.norm_eq_abs]
        refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum fun a _ => ?_)
        refine le_trans (Finset.abs_sum_le_sum_abs _ _) (Finset.sum_le_sum fun b _ => ?_)
        rw [abs_mul]
        exact mul_le_of_le_one_right (abs_nonneg _) (Real.abs_cos_le_one _)
      obtain ⟨C, hC⟩ := hbdd
      have hint2 : IntegrableOn g_int (B3 t₂) volume :=
        Integrable.of_bound hcont_g.aestronglyMeasurable C (Filter.Eventually.of_forall hC)
      exact MeasureTheory.setIntegral_mono_set hint2
        (Filter.Eventually.of_forall fun q => Complex.normSq_nonneg _)
        (Filter.Eventually.of_forall hsub)
    -- Nonnegativity of derivative from monotonicity on (0, ∞)
    have hderiv_nn : 0 ≤ 4 * Real.pi * k0 ^ 2 * debyeSpectrum R f k0 := by
      have hsl : Tendsto (fun t => (t - k0)⁻¹ * (J_closed t - J_closed k0))
          (nhdsWithin k0 (Set.Ioi k0)) (nhds (4 * Real.pi * k0 ^ 2 * debyeSpectrum R f k0)) := by
        have hsub_nhds : nhdsWithin k0 (Set.Ioi k0) ≤ nhdsWithin k0 {k0}ᶜ :=
          nhdsWithin_mono k0 (fun t (ht : k0 < t) => ne_of_gt ht)
        have h0 := (hasDerivAt_iff_tendsto_slope.mp hJ_deriv).mono_left hsub_nhds
        have hfun : slope J_closed k0 = fun t => (t - k0)⁻¹ * (J_closed t - J_closed k0) := by
          funext t; rw [slope_def_field, div_eq_inv_mul]
        rwa [hfun] at h0
      have hge0 : ∀ᶠ t in nhdsWithin k0 (Set.Ioi k0),
          0 ≤ (t - k0)⁻¹ * (J_closed t - J_closed k0) := by
        filter_upwards [self_mem_nhdsWithin] with t ht
        have htk : k0 < t := ht
        have ht0 : 0 ≤ t := le_trans hk0.le htk.le
        rw [← hJ_eq t ht0, ← hJ_eq k0 hk0.le]
        exact mul_nonneg (inv_nonneg.mpr (by linarith))
          (sub_nonneg.mpr (hJ_mono hk0.le ht0 htk.le))
      exact ge_of_tendsto hsl hge0
    have hpref : 0 < 4 * Real.pi * k0 ^ 2 := by positivity
    exact nonneg_of_mul_nonneg_right hderiv_nn hpref
  rcases lt_trichotomy k 0 with hneg | rfl | hpos
  · have heven : debyeSpectrum R f k = debyeSpectrum R f (-k) := by
      unfold debyeSpectrum
      refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
      rw [neg_mul, Real.sinc_neg]
    rw [heven]
    exact hpos_case (-k) (neg_pos.mpr hneg)
  · unfold debyeSpectrum
    simp only [zero_mul, Real.sinc_zero, mul_one]
    have hsq : ∑ a : Fin A, ∑ b : Fin A, f a * f b = (∑ a : Fin A, f a) ^ 2 := by
      rw [sq, Finset.sum_mul]
      refine Finset.sum_congr rfl fun a _ => by rw [Finset.mul_sum]
    rw [hsq]
    exact sq_nonneg _
  · exact hpos_case k hpos

/-- **HEADLINE PART 4 (`.mathematics`) — UNIFIED RADIAL-TO-DEBYE ATOMIC FORM-FACTOR LAW,
`E(3)` INVARIANCE, CONSTRUCTIVE 3D DEBYE POSITIVITY (`I(k) ≥ 0`) & `L¹` TRANSFER BOUND:** -/
theorem radial_form_factor_debye_E3_psd_and_transfer_law :
    (∀ {μ : Measure ℝ} [IsFiniteMeasure μ],
      radialFormFactor μ 0 = μ.real Set.univ ∧
      (∀ k : ℝ, radialFormFactor μ (-k) = radialFormFactor μ k) ∧
      (∀ k : ℝ, |radialFormFactor μ k| ≤ μ.real Set.univ)) ∧
    (∀ {Q : ℕ} (r w ρ₁ ρ₂ : Fin Q → ℝ), (∀ q, 0 ≤ w q) → (∀ q, 0 ≤ ρ₁ q) →
      quadFormFactor r w ρ₁ 0 = ∑ q : Fin Q, w q * ρ₁ q ∧
      ∀ k : ℝ, |quadFormFactor r w ρ₁ k - quadFormFactor r w ρ₂ k| ≤
        ∑ q : Fin Q, w q * |ρ₁ q - ρ₂ q|) ∧
    (∀ {A : ℕ} {Q : Matrix (Fin 3) (Fin 3) ℝ}, Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ →
      ∀ (t : Fin 3 → ℝ) (R : Fin A → (Fin 3 → ℝ)) (f : Fin A → ℝ) (k : ℝ),
      debyeSpectrum (fun a => Q *ᵥ R a + t) f k = debyeSpectrum R f k) ∧
    (∀ {A : ℕ} (R : Fin A → (Fin 3 → ℝ)) (f : Fin A → ℝ) (k : ℝ),
      0 ≤ debyeSpectrum R f k) ∧
    (∀ {A : ℕ} (R : Fin A → (Fin 3 → ℝ)) (f g Z ε : Fin A → ℝ) (k : ℝ),
      (∀ a, |f a| ≤ Z a) → (∀ a, |g a| ≤ Z a) → (∀ a, |f a - g a| ≤ ε a) →
      |debyeSpectrum R f k - debyeSpectrum R g k| ≤
        2 * (∑ a : Fin A, Z a) * (∑ a : Fin A, ε a)) := by
  refine ⟨fun {μ} _ => radial_form_factor_identities, ?_, ?_, ?_, ?_⟩
  · intro Q r w ρ₁ ρ₂ hw hρ
    have hq := quad_form_factor_identities r w ρ₁ ρ₂ hw hρ
    exact ⟨hq.1, hq.2.2.2⟩
  · intro A Q hQ t R f k
    exact debyeSpectrum_E3_invariant hQ t R f k
  · intro A R f k
    exact debyeSpectrum_nonneg R f k
  · intro A R f g Z ε k hf hg hfg
    exact debyeSpectrum_transfer_bound R f g Z ε k hf hg hfg

end RadialFormFactorAndDebyePositivity

/-! ##########################################################################################
    PART 5 — STRICTLY IRREDUCIBLE `LivingCovalentPackage` SUBSTRATE BRIDGE (`.rooted`),
             SEPARATE `B = 1` HYDROGEN DIMER PATH & CANONICAL NON-VACUITY WITNESS
    ########################################################################################## -/

section CovalentSubstrateBridge

/-- Strictly irreducible Rung-2.5 covalent bridge package (`2` data / `5` proof fields — every
field load-bearing and non-subsumed) chaining Rung-0 `SubstrateSpec S` → Rung-2.2
`LivingSolitonEmergencePackage S` → Rung-2.3 `LivingMultiNucleonPackage S P` → Rung-2.4
`LivingAtomicStiefelPackage S P N_nuc` → Rung-2.5 physical two-center covalent ignition window
`[sMin, 1) × [bMin, 1]` with supercritical positive equilibrium + global attraction AND uniform
all-separation Pauli/closed-shell exponential severing (`r_ext < 8`). -/
structure LivingCovalentPackage
    {S : SubstrateSpec}
    {P : LivingSolitonEmergencePackage S}
    {N_nuc : LivingMultiNucleonPackage S P}
    (A : LivingAtomicStiefelPackage S P N_nuc) where
  sMin : ℝ
  bMin : ℝ
  hs_nonneg : 0 ≤ sMin
  hs_lt_one : sMin < 1
  hb_le_one : bMin ≤ 1
  h_open_margin : A.c_open_lo * (1 + sMin ^ 2) ≤ 2 * sMin * bMin
  h_pauli_uniform : A.r_ext < 8

lemma livingCovalentPackage_pos_bounds
    {S : SubstrateSpec} {P : LivingSolitonEmergencePackage S}
    {N_nuc : LivingMultiNucleonPackage S P} {A : LivingAtomicStiefelPackage S P N_nuc}
    (C : LivingCovalentPackage A) :
    0 < A.c_open_lo ∧ 0 < C.sMin ∧ 0 < C.bMin := by
  have hc_pos : 0 < A.c_open_lo := by
    by_contra hle
    push Not at hle
    have : A.c_open_lo * A.r_ext ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hle A.h_r_ext_pos.le
    linarith [A.h_open_supercrit]
  have hprod_pos : 0 < 2 * C.sMin * C.bMin := by
    have hden : 0 < 1 + C.sMin ^ 2 := by positivity
    exact lt_of_lt_of_le (mul_pos hc_pos hden) C.h_open_margin
  have hs_pos : 0 < C.sMin := by
    rcases C.hs_nonneg.eq_or_lt with h0 | hpos
    · rw [← h0] at hprod_pos; norm_num at hprod_pos
    · exact hpos
  have hb_pos : 0 < C.bMin := by
    by_contra hle
    push Not at hle
    have : 2 * C.sMin * C.bMin ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by linarith) hle
    linarith
  exact ⟨hc_pos, hs_pos, hb_pos⟩

/-- **HEADLINE PART 5 (`.rooted`, `eft_interface_bridged`) — STRICTLY IRREDUCIBLE
`LivingCovalentPackage` SUBSTRATE BRIDGE:**
every field of `C : LivingCovalentPackage A` (2 data + 5 proof fields) is load-bearing over
the inherited Rung-0/2.2/2.3/2.4 chain `(S, P, N_nuc, A)` and exports:
1. Inherited Rung-0/2.2/2.3/2.4 living vacuum & certified nuclear-to-atomic error ceiling
   (`0 < S.η`, `0 < K_vac`, `0 < B_bag`, `0 ≤ derivedNuclearDeltaH A`);
2. Physical nonempty two-center covalent ignition window `0 < C.sMin < 1`, `0 < C.bMin ≤ 1`
   where EVERY `s ∈ [C.sMin, 1)` and `b ∈ [C.bMin, 1]` yields `A.c_open_lo ≤ c_AB(s, b) < 1`,
   unique strictly positive equilibrium `K_* > 0`, AND **global asymptotic attraction**
   `Tendsto K atTop (nhds K_*)` for BOTH `U(1)` and `SU(2)`;
3. Uniform all-separation Pauli + inherited closed-shell exponential severing:
   `γ_pauli = subcriticalDecayRate S.η A.r_ext (1/2) = S.η * (2 / A.r_ext - 1/4) > 0`
   AND joint closed-interval rate `γ_joint = subcriticalDecayRate S.η A.r_ext (max A.c_closed_hi (1/2)) > 0`
   governing continuous + forward-Euler exponential decay for EVERY `c ∈ [0, max A.c_closed_hi (1/2)]`
   (including all 4e `He₂` and polarized 2e triplet states at every separation `0 ≤ s < 1`). -/
theorem canonical_living_covalent_bonding_substrate_bridge
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S)
    (N_nuc : LivingMultiNucleonPackage S P)
    (A : LivingAtomicStiefelPackage S P N_nuc)
    (C : LivingCovalentPackage A) :
    (0 < S.η ∧ 0 < K_vac P.r_lat ∧ 0 < B_bag P.r_lat ∧ 0 ≤ derivedNuclearDeltaH A) ∧
    (0 < C.sMin ∧ C.sMin < 1 ∧ 0 < C.bMin ∧ C.bMin ≤ 1 ∧
      ∀ s b : ℝ, C.sMin ≤ s → s < 1 → C.bMin ≤ b → b ≤ 1 →
        let c := twoCenterCoherence s b
        A.c_open_lo ≤ c ∧ c < 1 ∧
        (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 S.η A.r_ext c K_U1 = 0 ∧
          ∀ K : ℝ → ℝ, (∀ t ≥ 0, 0 < K t) →
            (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 S.η A.r_ext c (K t)) t) →
            Tendsto K atTop (nhds K_U1)) ∧
        (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 S.η A.r_ext c K_SU2 = 0 ∧
          ∀ K : ℝ → ℝ, (∀ t ≥ 0, 0 < K t) →
            (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_SU2 S.η A.r_ext c (K t)) t) →
            Tendsto K atTop (nhds K_SU2))) ∧
    (let c_joint := max A.c_closed_hi (1 / 2 : ℝ)
      let γ_pauli := subcriticalDecayRate S.η A.r_ext (1 / 2 : ℝ)
      let γ_joint := subcriticalDecayRate S.η A.r_ext c_joint
      0 < γ_pauli ∧ γ_pauli = S.η * (2 / A.r_ext - 1 / 4) ∧ 0 < γ_joint ∧
      ∀ c ∈ Set.Icc (0 : ℝ) c_joint,
        (∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
          (∀ t ∈ Set.Icc 0 T, 0 < K t) →
          (∀ t ∈ Set.Icc 0 T,
            HasDerivAt K (alignedCliffordCLR_U1 S.η A.r_ext c (K t)) t ∨
            HasDerivAt K (alignedCliffordCLR_SU2 S.η A.r_ext c (K t)) t) →
          K T ≤ K 0 * Real.exp (-γ_joint * T) ∧ (0 < T → K T < K 0)) ∧
        (∀ (dt : ℝ) (Kseq : ℕ → ℝ), 0 < dt → dt * (2 * S.η / A.r_ext) < 1 →
          0 < Kseq 0 →
          (∀ n, Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_U1 S.η A.r_ext c (Kseq n) ∨
                Kseq (n + 1) = Kseq n + dt * alignedCliffordCLR_SU2 S.η A.r_ext c (Kseq n)) →
          ∀ n : ℕ, 0 < Kseq n ∧ Kseq n ≤ (1 - dt * γ_joint) ^ n * Kseq 0 ∧
            (0 < 1 - dt * γ_joint ∧ 1 - dt * γ_joint < 1))) := by
  have h95 := canonical_living_atomic_stiefel_substrate_bridge S P N_nuc A
  obtain ⟨hc_open_pos, hs_pos, hb_pos⟩ := livingCovalentPackage_pos_bounds C
  refine ⟨⟨h95.1.1, h95.1.2.1, h95.1.2.2.1, h95.2.1.1.1⟩,
    ⟨hs_pos, C.hs_lt_one, hb_pos, C.hb_le_one, ?_⟩, ?_⟩
  · intro s b hs_ge hs_lt hb_ge hb_le c
    have hc_min_ge : A.c_open_lo ≤ twoCenterCoherence C.sMin C.bMin := by
      unfold twoCenterCoherence hlCoherence
      have hden : 0 < 1 + C.sMin ^ 2 := by positivity
      rw [div_mul_eq_mul_div, le_div_iff₀ hden]
      exact C.h_open_margin
    have hg_mono : hlCoherence C.sMin ≤ hlCoherence s := by
      rcases hs_ge.eq_or_lt with rfl | hlt
      · exact le_rfl
      · exact (hlCoherence_strictMonoOn ⟨C.hs_nonneg, C.hs_lt_one.le⟩
          ⟨le_trans C.hs_nonneg hs_ge, hs_lt.le⟩ hlt).le
    have hg0 : 0 ≤ hlCoherence C.sMin := (hlCoherence_bounds C.hs_nonneg C.hs_lt_one).1
    have hc_ge : A.c_open_lo ≤ c := by
      dsimp [c, twoCenterCoherence]
      exact le_trans hc_min_ge (mul_le_mul hg_mono hb_ge hb_pos.le (le_trans hg0 hg_mono))
    have hc_lt1 : c < 1 :=
      (two_center_covalency_all_R_guarantees.2.1 (le_trans C.hs_nonneg hs_ge) hs_lt
        (le_trans hb_pos.le hb_ge) hb_le).2.1
    have hc_pos : 0 < c := lt_of_lt_of_le hc_open_pos hc_ge
    obtain ⟨hU1_eu, hSU2_eu⟩ := h95.2.2.2 c hc_ge
    refine ⟨hc_ge, hc_lt1, ?_, ?_⟩
    · obtain ⟨K1, ⟨hK1p, hK1e⟩, hK1u⟩ := hU1_eu
      refine ⟨K1, ⟨hK1p, hK1e, fun K hKp hKd =>
        (alignedCliffordCLR_U1_global_attraction S.h_η_pos A.h_r_ext_pos hc_pos
          hK1p hK1e K hKp hKd).2⟩, fun K' hK' => hK1u K' ⟨hK'.1, hK'.2.1⟩⟩
    · obtain ⟨K2, ⟨hK2p, hK2e⟩, hK2u⟩ := hSU2_eu
      refine ⟨K2, ⟨hK2p, hK2e, fun K hKp hKd =>
        (alignedCliffordCLR_SU2_global_attraction S.h_η_pos A.h_r_ext_pos hc_pos
          hK2p hK2e K hKp hKd).2⟩, fun K' hK' => hK2u K' ⟨hK'.1, hK'.2.1⟩⟩
  · intro c_joint γ_pauli γ_joint
    have hγp_eq : γ_pauli = S.η * (2 / A.r_ext - 1 / 4) := by
      dsimp [γ_pauli, subcriticalDecayRate]; ring
    have hγp_pos : 0 < γ_pauli := by
      rw [hγp_eq]
      have hdiv : (1 / 4 : ℝ) < 2 / A.r_ext := by
        rw [div_lt_div_iff₀ (by norm_num) A.h_r_ext_pos]
        linarith [C.h_pauli_uniform]
      exact mul_pos S.h_η_pos (by linarith)
    have hcj_nn : 0 ≤ c_joint := le_trans (by norm_num) (le_max_right _ _)
    have hcj_sub : c_joint * A.r_ext < 4 := by
      dsimp [c_joint]
      rcases le_total A.c_closed_hi (1 / 2 : ℝ) with hle | hge
      · rw [max_eq_right hle]; linarith [C.h_pauli_uniform]
      · rw [max_eq_left hge]; exact A.h_closed_subcrit
    have hdict := (module92_interval_closed_vs_open_clr_dichotomy S.h_η_pos A.h_r_ext_pos).1
      le_rfl hcj_nn hcj_sub
    exact ⟨hγp_pos, hγp_eq, hdict.1, hdict.2⟩

/-- **Separate `B = 1` Hydrogen Dimer (`H₂`) Living Covalent Path (no `B ≥ 2` nuclear witness):**
directly from any Rung-0 `SubstrateSpec S`, any `0 < r_ext < 8`, open-valence threshold
`4 < c_open_lo * r_ext`, and measured overlap/bonding window `0 ≤ sMin < 1`, `bMin ≤ 1`,
`c_open_lo * (1 + sMin²) ≤ 2 * sMin * bMin`, proves:
1. Inherited `B = 1` atomic variational error transfer (`hydrogen_B1_living_atomic_transfer`);
2. Supercritical positive equilibrium + global asymptotic attraction (`U(1)` & `SU(2)`) on
   `[sMin, 1) × [bMin, 1]`;
3. Uniform exponential severing (`γ_pauli = S.η * (2 / r_ext - 1/4) > 0`) for ALL polarized
   triplet `H₂` states (`c < 1/2` at every separation `0 ≤ s < 1`). -/
theorem hydrogen_dimer_B1_living_covalent_bridge
    (S : SubstrateSpec) {r_ext c_open_lo sMin bMin δ : ℝ}
    (hr : 0 < r_ext) (hr8 : r_ext < 8) (hopen : 4 < c_open_lo * r_ext)
    (hs0 : 0 ≤ sMin) (hs1 : sMin < 1) (hb1 : bMin ≤ 1)
    (hmargin : c_open_lo * (1 + sMin ^ 2) ≤ 2 * sMin * bMin) :
    (∀ {M : ℕ} {h₁ h₂ : Matrix (Fin M) (Fin M) ℂ}, h₁ᴴ = h₁ → h₂ᴴ = h₂ →
      (∀ v : Fin M → ℂ, |LivingStiefelManifoldPeriodicTableAndCouplingAtlas.quadFormRe (h₂ - h₁) v| ≤
        δ * ∑ i : Fin M, Complex.normSq (v i)) →
      ∀ (W : Matrix (Fin M) (Fin M) ℂ → ℝ) {X₁ X₂ : Matrix (Fin M) (Fin 1) ℂ},
      X₁ᴴ * X₁ = 1 → X₂ᴴ * X₂ = 1 →
      (∀ X : Matrix (Fin M) (Fin 1) ℂ, Xᴴ * X = 1 →
        LivingStiefelManifoldPeriodicTableAndCouplingAtlas.generalAtomicEnergy h₁ W X₁ ≤
        LivingStiefelManifoldPeriodicTableAndCouplingAtlas.generalAtomicEnergy h₁ W X) →
      (∀ X : Matrix (Fin M) (Fin 1) ℂ, Xᴴ * X = 1 →
        LivingStiefelManifoldPeriodicTableAndCouplingAtlas.generalAtomicEnergy h₂ W X₂ ≤
        LivingStiefelManifoldPeriodicTableAndCouplingAtlas.generalAtomicEnergy h₂ W X) →
      |LivingStiefelManifoldPeriodicTableAndCouplingAtlas.generalAtomicEnergy h₂ W X₂ -
       LivingStiefelManifoldPeriodicTableAndCouplingAtlas.generalAtomicEnergy h₁ W X₁| ≤ δ) ∧
    (0 < sMin ∧ sMin < 1 ∧ 0 < bMin ∧ bMin ≤ 1 ∧
      ∀ s b : ℝ, sMin ≤ s → s < 1 → bMin ≤ b → b ≤ 1 →
      let c := twoCenterCoherence s b;
      c_open_lo ≤ c ∧ c < 1 ∧
      (∃! K_U1 : ℝ, 0 < K_U1 ∧ alignedCliffordCLR_U1 S.η r_ext c K_U1 = 0 ∧
        ∀ K : ℝ → ℝ, (∀ t ≥ 0, 0 < K t) →
          (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_U1 S.η r_ext c (K t)) t) →
          Tendsto K atTop (nhds K_U1)) ∧
      (∃! K_SU2 : ℝ, 0 < K_SU2 ∧ alignedCliffordCLR_SU2 S.η r_ext c K_SU2 = 0 ∧
        ∀ K : ℝ → ℝ, (∀ t ≥ 0, 0 < K t) →
          (∀ t ≥ 0, HasDerivAt K (alignedCliffordCLR_SU2 S.η r_ext c (K t)) t) →
          Tendsto K atTop (nhds K_SU2))) ∧
    (let γ_pauli := subcriticalDecayRate S.η r_ext (1 / 2 : ℝ);
      0 < γ_pauli ∧
      ∀ {s n_g n_u : ℝ}, 0 ≤ s → s < 1 → 0 ≤ n_g → n_g ≤ 1 → 0 ≤ n_u →
        let c := twoCenterMeasuredCoherence s n_g n_u 2;
        ∀ (K : ℝ → ℝ) (T : ℝ), 0 ≤ T →
          (∀ t ∈ Set.Icc 0 T, 0 < K t) →
          (∀ t ∈ Set.Icc 0 T,
            HasDerivAt K (alignedCliffordCLR_U1 S.η r_ext c (K t)) t ∨
            HasDerivAt K (alignedCliffordCLR_SU2 S.η r_ext c (K t)) t) →
          K T ≤ K 0 * Real.exp (-γ_pauli * T) ∧ (0 < T → K T < K 0)) := by
  have hH := hydrogen_B1_living_atomic_transfer S (δ := δ) hr hopen
  have hc_pos : 0 < c_open_lo := by
    by_contra hle; push Not at hle
    have : c_open_lo * r_ext ≤ 0 := mul_nonpos_of_nonpos_of_nonneg hle hr.le
    linarith
  have hprod_pos : 0 < 2 * sMin * bMin :=
    lt_of_lt_of_le (mul_pos hc_pos (by positivity)) hmargin
  have hs_pos : 0 < sMin := by
    rcases hs0.eq_or_lt with rfl | hp
    · norm_num at hprod_pos
    · exact hp
  have hb_pos : 0 < bMin := by
    by_contra hle; push Not at hle
    have : 2 * sMin * bMin ≤ 0 := mul_nonpos_of_nonneg_of_nonpos (by linarith) hle
    linarith
  refine ⟨fun {M h₁ h₂} hh1 hh2 hop W {X₁ X₂} hX1 hX2 hm1 hm2 =>
    (hH.1 hh1 hh2 hop W hX1 hX2 hm1 hm2).1, ?_, ?_⟩
  · refine ⟨hs_pos, hs1, hb_pos, hb1, fun s b hs_ge hs_lt hb_ge hb_le => ?_⟩
    dsimp only
    set c := twoCenterCoherence s b
    have hc_min_ge : c_open_lo ≤ twoCenterCoherence sMin bMin := by
      unfold twoCenterCoherence hlCoherence
      have hden : 0 < 1 + sMin ^ 2 := by positivity
      rw [div_mul_eq_mul_div, le_div_iff₀ hden]; exact hmargin
    have hg_mono : hlCoherence sMin ≤ hlCoherence s := by
      rcases hs_ge.eq_or_lt with rfl | hlt
      · exact le_rfl
      · exact (hlCoherence_strictMonoOn ⟨hs0, hs1.le⟩ ⟨le_trans hs0 hs_ge, hs_lt.le⟩ hlt).le
    have hg0 : 0 ≤ hlCoherence sMin := (hlCoherence_bounds hs0 hs1).1
    have hc_ge : c_open_lo ≤ c := by
      dsimp [c, twoCenterCoherence]
      exact le_trans hc_min_ge (mul_le_mul hg_mono hb_ge hb_pos.le (le_trans hg0 hg_mono))
    have hc_lt1 : c < 1 :=
      (two_center_covalency_all_R_guarantees.2.1 (le_trans hs0 hs_ge) hs_lt
        (le_trans hb_pos.le hb_ge) hb_le).2.1
    obtain ⟨hU1_eu, hSU2_eu⟩ := hH.2 c hc_ge
    obtain ⟨K1, ⟨hK1p, hK1e⟩, hK1u⟩ := hU1_eu
    obtain ⟨K2, ⟨hK2p, hK2e⟩, hK2u⟩ := hSU2_eu
    have hc_pos' : 0 < c := lt_of_lt_of_le hc_pos hc_ge
    exact ⟨hc_ge, hc_lt1,
      ⟨K1, ⟨hK1p, hK1e, fun K hKp hKd =>
        (alignedCliffordCLR_U1_global_attraction S.h_η_pos hr hc_pos'
          hK1p hK1e K hKp hKd).2⟩, fun K' hK' => hK1u K' ⟨hK'.1, hK'.2.1⟩⟩,
      ⟨K2, ⟨hK2p, hK2e, fun K hKp hKd =>
        (alignedCliffordCLR_SU2_global_attraction S.h_η_pos hr hc_pos'
          hK2p hK2e K hKp hKd).2⟩, fun K' hK' => hK2u K' ⟨hK'.1, hK'.2.1⟩⟩⟩
  · dsimp only
    set γ_pauli := subcriticalDecayRate S.η r_ext (1 / 2 : ℝ)
    have hsub : (1 / 2 : ℝ) * r_ext < 4 := by linarith
    have hdict := (module92_interval_closed_vs_open_clr_dichotomy S.h_η_pos hr).1
      le_rfl (by norm_num : (0 : ℝ) ≤ 1 / 2) hsub
    refine ⟨hdict.1, fun {s n_g n_u} hs0' hs1' hng0 hng1 hnu0 => ?_⟩
    set c := twoCenterMeasuredCoherence s n_g n_u 2
    have hc_lt : c < 1 / 2 :=
      two_center_covalency_all_R_guarantees.2.2.2.1 hs0' hs1' hng0 hng1 hnu0
    have hc_nn : 0 ≤ c := by
      dsimp [c, twoCenterMeasuredCoherence, twoCenterCoherence]
      exact mul_nonneg (hlCoherence_bounds hs0' hs1').1 (div_nonneg (le_max_right _ _) (by norm_num))
    exact (hdict.2 c ⟨hc_nn, hc_lt.le⟩).1

/-- **Canonical Non-Vacuous Rung-2.5 Instantiation (`r_ext = 6, c_open_lo = 5/6, sMin = 3/4,
bMin = 9/10`):** proves `cMin = 108/125 > 5/6`, `γ_pauli = S.η / 12 > 0`, and non-vacuous
instantiation of `canonical_living_covalent_bonding_substrate_bridge`. -/
theorem canonical_living_covalent_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (N_nuc : LivingMultiNucleonPackage S P)
      (A : LivingAtomicStiefelPackage S P N_nuc)
      (C : LivingCovalentPackage A),
      A.r_ext = 6 ∧ A.c_open_lo = 5 / 6 ∧ C.sMin = 3 / 4 ∧ C.bMin = 9 / 10 ∧
      twoCenterCoherence C.sMin C.bMin = 108 / 125 ∧
      subcriticalDecayRate S.η A.r_ext (1 / 2 : ℝ) = S.η / 12 ∧
      0 < subcriticalDecayRate S.η A.r_ext (1 / 2 : ℝ) := by
  obtain ⟨S, P, N_nuc, _A, _, _, _, _, _, _, _, _, _, _⟩ :=
    canonical_living_atomic_stiefel_instantiation
  -- Construct canonical A explicitly on top of (S, P, N_nuc) so c_open_lo = 5/6 is exposed cleanly
  let A_can : LivingAtomicStiefelPackage S P N_nuc :=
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
  let C_can : LivingCovalentPackage A_can :=
    { sMin := 3 / 4
      bMin := 9 / 10
      hs_nonneg := by norm_num
      hs_lt_one := by norm_num
      hb_le_one := by norm_num
      h_open_margin := by dsimp [A_can]; norm_num
      h_pauli_uniform := by dsimp [A_can]; norm_num }
  have hcoh : twoCenterCoherence C_can.sMin C_can.bMin = 108 / 125 := by
    dsimp [C_can, twoCenterCoherence, hlCoherence]; norm_num
  have hγ : subcriticalDecayRate S.η A_can.r_ext (1 / 2 : ℝ) = S.η / 12 := by
    dsimp [A_can, subcriticalDecayRate]; ring
  have hγp : 0 < subcriticalDecayRate S.η A_can.r_ext (1 / 2 : ℝ) := by
    rw [hγ]; exact div_pos S.h_η_pos (by norm_num)
  exact ⟨S, P, N_nuc, A_can, C_can, rfl, rfl, rfl, rfl, hcoh, hγ, hγp⟩

end CovalentSubstrateBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 96)
    ########################################################################################## -/

section RegisteredNodes

def node_lowdin_metric_stiefel_ascent_and_bond_gauge_law : NodeMeta :=
  { decl := ``lowdin_metric_stiefel_ascent_and_bond_gauge_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod95.Part1.{realFrob, frobNormSq, stiefelProj, horizGrad, horizPrecondDir, electronicEnergy, fockOp, electronicEnergy_hasDerivAt, horizPrecond_dissipation_zero_iff_brillouin}, MolecularFieldGeometry.{sqNorm3_orth_invariant}",
      "MODEL: Hermitian positive-definite overlap metric S > 0 on C^{M x M}, constructive spectral Löwdin factors T = S^{1/2} and W = S^{-1/2}, generalized Stiefel constraint X^H S X = I_N, moving-basis metric transport X_tr = -(1/2) S^{-1} S' X, nonorthogonal Mayer index B^M_{AB} = Re Tr[(maskA (PS) maskB)(maskB (PS) maskA)], Löwdin-orthogonalized Wiberg index B^W_{AB} = ||maskA D maskB||_F^2 >= 0, and GHF Pauli-decomposed spin-resolved bond index B_0 + sum_{k=1}^3 B_k",
      "SCOPE: proves exact Löwdin isometry X^H S X = I <-> (T X)^H (T X) = I, projector identities P S P = P, (P S)^2 = P S, D^2 = D, metric pairing isometry, constructive HasDerivAt generalized horizontal coherence ascent dE/dt = -2 <G, A^{-1} G>_F <= 0 (vanishing iff generalized Roothaan stationarity F X = S X (X^H F X) when A^{-1} > 0), exact moving-basis orthogonality differential X'^H S X + X^H S' X + X^H S X' = 0 with metric-transport restoration (proved in moving_basis_metric_transport_law), U(N) invariance of both Mayer and Wiberg indices (bond_order_unitary_invariance_and_nonneg), concrete S > 0 negative Mayer witness separating Mayer from nonnegative Wiberg, and exact O(3) spin-quantization-axis invariance of the GHF spin-resolved Wiberg bond index. HARD BOUNDARY: finite-basis electronic convergence and empirical molecular settling are targeted by the paired companion benchmark EXP-LP-096"
    ],
    title := "PART 1 (MOD 96) — GENERALIZED LÖWDIN STIEFEL COHERENCE ASCENT, MOVING-BASIS METRIC TRANSPORT & GAUGE-INVARIANT MAYER/WIBERG/GHF BOND LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean (Module 96, Part 1)" }

def node_two_center_pauli_covalency_and_clr_attraction_law : NodeMeta :=
  { decl := ``two_center_pauli_covalency_and_clr_attraction_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod76.{R_U1, R_SU2, alignedCliffordCLR_U1, alignedCliffordCLR_SU2, R_U1_div_id_strictAntiOn, R_SU2_div_id_strictAntiOn}",
      "MODEL: parameter-free two-center overlap coherence g(s) = 2s/(1+s^2), measured covalency c_AB = g(s) * max(n_g - n_u, 0) / N_pair, exact two-center Wiberg index ((n_g - n_u)/2)^2, normalized Heitler-London occupations n_{g,u} = (1 +/- s)^2/(1 + s^2) (n_g + n_u = 2), 2x2 even-singlet CI block with explicit ground-eigenvector occupation imbalance, Heitler-London singlet-triplet splitting, 4e one-body Pauli wall + analytic short-range nuclear-repulsion expression Z_A Z_B / R - N(Z_A + Z_B)^2 / 2, and Bregman/KL Lyapunov functional clrBregmanV K_* K = K - K_* - K_* log(K/K_*) for constant-c supercritical CliffordCLR",
      "SCOPE: proves all-separation bounds for distinct centers (0 <= s < 1): 0 <= c_AB < 1 for general 0 <= b <= 1, strict c_AB < 1/2 for ALL 4-electron He_2 states (0 <= n_g <= 2) and ALL polarized 2-electron triplet states (0 <= n_g <= 1), exact c_AB = 0 and B^W = 0 for minimal triplet (1,1) and He_2 (2,2), exact normalized Heitler-London occupations n_{g,u} = (1 +/- s)^2/(1+s^2) yielding n_g + n_u = 2 and c_AB = B^W = g(s)^2 (576/625 > 2/3 at s = 3/4), uniform dissociation c_AB <= 2s -> 0, exact 2-state CI stabilization E_- < A with explicit normalized-eigenvector proof 2 alpha^2 - 2 beta^2 = 2(B-A)/D > 0, exact HL splitting sign condition E_S < E_T <-> s^2 H_d > H_x, 4e Pauli wall 2(eps_u - eps_g) > 0 and divergence of the analytic Coulomb lower-bound expression Z_A Z_B / R - N(Z_A+Z_B)^2/2 -> +inf as R -> 0+ (explicitly NOT proving a molecular-energy inequality without an external hydrogenic bound and NOT claiming universal absence of weak physical He_2 dispersion binding), AND the NEW global asymptotic attraction theorem proving strict Bregman Lyapunov descent and Tendsto K atTop (nhds K_*) for EVERY global positive solution of constant-c supercritical U(1) and SU(2) CliffordCLR (noting K(0)=0, c*r=4, and time-varying c(t) exceptions). Supporting theorems proved separately: two_center_covalency_all_R_guarantees, two_center_ci_hl_pauli_and_coulomb_wall, alignedCliffordCLR_U1_global_attraction, alignedCliffordCLR_SU2_global_attraction. HARD BOUNDARY: physical multi-basis bonding curves and living-vs-frozen reaction feedback are prospective empirical tests targeted by EXP-LP-096"
    ],
    title := "PART 2 (MOD 96) — TWO-CENTER PAULI COVALENCY SEPARATION, CI/HL/PAULI WALL & GLOBAL `CliffordCLR` EQUILIBRIUM ATTRACTION LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean (Module 96, Part 2)" }

def node_continuous_corridor_rewiring_loop_and_saddle_law : NodeMeta :=
  { decl := ``continuous_corridor_rewiring_loop_and_saddle_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod95.Part1.{realFrob, stiefelProj, electronicEnergy, fockOp, electronicEnergy_hasDerivAt}, Mod96.Part1.{moving_basis_metric_transport_law}",
      "MODEL: continuous reaction corridors a(s), b(s) on [0,1], complex 6-cycle pericyclic coherence loop W_6 = prod_{j=0}^5 z_j and multi-orbital matrix trace Tr(A_0 ... A_5), generalized stationary electronic energy with moving overlap S(t) and Pulay energy-weighted density W_E = X (X^H F X) X^H, and internal-coordinate symmetric Hessian H = H^T with one negative mode v and transverse positivity",
      "SCOPE: proves interior crossover existence (IVT) and uniqueness under StrictAntiOn(a - b), exact weaker-corridor identity min(a,b) = (a+b-|a-b|)/2 <= (a+b)/2 attaining its maximum C/2 at crossover when a+b=C alongside explicit witness a=1-s, b=s refuting naive global nonincrease; local U(1) telescoping gauge invariance, orientation reversal W_6 -> star W_6, AM-GM bound ||W_6|| <= ((sum ||z_j||)/6)^6, and multi-orbital unitary trace invariance (pericyclic_loop6_gauge_reversal_and_amgm); constructive HasDerivAt generalized Hellmann-Feynman + Pulay derivative dE/dt = Re Tr(h' P) - Re Tr(W_E S') (generalized_hellmann_feynman_pulay_law); and coordinate-free exact index-1 saddle certification proving NO 2-dimensional negative-semidefinite subspace exists (index_one_saddle_law). HARD BOUNDARY: empirical CI-NEB saddle discovery, numerical Hessian index verification, and IRC connectivity across the 5-reaction ladder are prospective empirical targets for EXP-LP-096"
    ],
    title := "PART 3 (MOD 96) — CONTINUOUS CORRIDOR REWIRING, COMPLEX 6-CYCLE PERICYCLIC LOOP INVARIANT, PULAY GRADIENT & EXACT INDEX-1 SADDLE LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean (Module 96, Part 3)" }

def node_radial_form_factor_debye_E3_psd_and_transfer_law : NodeMeta :=
  { decl := ``radial_form_factor_debye_E3_psd_and_transfer_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: MolecularFieldGeometry.{sqNorm3, sqDist3, sqNorm3_orth_invariant, sqDist3_orth_translate_invariant, orth_det_eq_one_or_neg_one}",
      "MODEL: unified finite nonnegative radial measure form factor f(mu, k) = integral sinc(k r) d mu(r), discrete Gauss-Legendre quadrature form factor quadFormFactor, and 3D molecular Debye scattering intensity debyeSpectrum R f k = sum_{a,b} f_a f_b sinc(k ||R_a - R_b||_2)",
      "SCOPE: proves f(0) = Z, evenness f(-k) = f(k), bound |f(k)| <= Z for BOTH general finite nonnegative radial measures and discrete GL quadratures, exact L^1 quadrature stability |f_1(k) - f_2(k)| <= sum w_q |rho_1 - rho_2|, exact E(3) rigid-motion invariance of debyeSpectrum via MolecularFieldGeometry, ZERO-ASSUMPTION CONSTRUCTIVE 3D BALL-INTEGRAL PROOF OF DEBYE POSITIVITY 0 <= debyeSpectrum R f k for all k in R, all R, and all real f (via explicit Householder alignment in O(3), Fubini slice disk areas, exact antiderivative, and derivative J'(t) = 4 pi t^2 I(t) >= 0 from monotonicity of J), and exact molecular spectral transfer uncertainty ceiling |I(R,f,k) - I(R,g,k)| <= 2 (sum Z_a) (sum eps_a). HARD BOUNDARY: empirical 10-element R3D atomic radial settlements and Waasmaier-Kirfel comparisons are prospective numerical targets for the companion benchmark EXP-LP-096"
    ],
    title := "PART 4 (MOD 96) — RADIAL-TO-DEBYE ATOMIC FORM-FACTOR LAW, `E(3)` INVARIANCE, CONSTRUCTIVE 3D DEBYE POSITIVITY & `L¹` SPECTRAL TRANSFER",
    paper := "Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean (Module 96, Part 4)" }

def node_canonical_living_covalent_bonding_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_covalent_bonding_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1, alignedCliffordCLR_SU2}, Mod92.{subcriticalDecayRate}, Mod93.{LivingSolitonEmergencePackage, K_vac, B_bag}, Mod94.{LivingMultiNucleonPackage}, Mod95.{LivingAtomicStiefelPackage, derivedNuclearDeltaH, module92_interval_closed_vs_open_clr_dichotomy, canonical_living_atomic_stiefel_substrate_bridge, canonical_living_atomic_stiefel_instantiation, hydrogen_B1_living_atomic_transfer}, Mod96.Parts1-4",
      "MODEL: strictly irreducible (2 data / 5 proof fields) covalent bridge package LivingCovalentPackage A parametrizing physical distinct-center overlap floor sMin in [0, 1), bonding fraction floor bMin <= 1, supercritical open-margin c_open_lo * (1 + sMin^2) <= 2 * sMin * bMin, and uniform Pauli severing coordination ceiling A.r_ext < 8 over ANY Rung-0..2.4 chain (S, P, N_nuc, A)",
      "SCOPE: strictly zero-piggybacking rooted bridge (every field of C strictly necessary) chaining Rung-0 SubstrateSpec S -> Rung-2.2/2.3/2.4 living vacuum & atomic error ceiling -> Rung-2.5 physical nonempty two-center covalent ignition window [sMin, 1) x [bMin, 1] with unique positive supercritical equilibrium K_* > 0 AND global asymptotic attraction (U(1) & SU(2)) -> uniform all-separation Pauli & inherited closed-shell exponential severing with positive rates gamma_pauli = S.eta*(2/r_ext - 1/4) > 0 and gamma_joint > 0 on [0, max c_closed_hi (1/2)] (covering all 4e He_2 and polarized 2e triplet states at every separation). Non-vacuity proved by canonical_living_covalent_instantiation (r_ext = 6, c_open_lo = 5/6, sMin = 3/4, bMin = 9/10, cMin = 108/125, gamma_pauli = S.eta/12), accompanied by separate B = 1 Hydrogen dimer theorem hydrogen_dimer_B1_living_covalent_bridge (exporting both U(1) and SU(2) supercritical equilibrium + global attraction) requiring no fictitious B >= 2 nuclear witness. HARD BOUNDARY (eft_interface_bridged): mapping settled multi-center densities to living corridor alignment c_AB and any reciprocal electronic-CLR coupling scale Lambda_e are external EFT hypotheses to be tested prospectively in EXP-LP-096"
    ],
    title := "PART 5 (MOD 96) — STRICTLY IRREDUCIBLE `LivingCovalentPackage` SUBSTRATE BRIDGE, `B = 1` HYDROGEN DIMER PATH & GLOBAL CLR ATTRACTION (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingCovalentBondingAndReactionPathwayGeometry.lean (Module 96, Part 5)" }

end RegisteredNodes

end
end Foundation.Rung2.LivingCovalentBondingAndReactionPathwayGeometry

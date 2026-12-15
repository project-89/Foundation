/-
Rung 2 (matter / 3D — Rung 2.4C) — FINKELSTEIN–RUBINSTEIN `ℤ₂` SPIN-STATISTICS (`Q₈ → V₄`
COMMUTATOR, FRAMED 2-SKYRMION EXCHANGE + POSITIVE CONTROL, BASED `S³` NULL-HOMOTOPY, `Γ_N`
4-CHARACTER CLASSIFICATION & OS-POSITIVE ALTERNATING SLATER / KARLIN–MCGREGOR TRANSFER),
EXACT FIXED-DISPLACEMENT KOGUT–SUSSKIND LIVING ELECTROSTATICS (EXACT NEGATIVE-STRAIN DUAL TO
`E_clr`, STRICT JOINT CONVEXITY, GLOBAL EXISTENCE/UNIQUENESS, TWO-SIDED ANALYTIC SANDWICH,
JENSEN DISJOINT-CUT ANTI-COLLAPSE, `Ω(a^{-2/3})` FILAMENT BLOWUP, FINITE BORN–INFELD POINT
CHARGE & LIVING `CliffordCLR` REPULSION/LYAPUNOV), CONDITIONAL SKYRMION SYMMETRY–COULOMB VALLEY
& NONLINEAR NUCLEAR-SENSITIVITY BOUND (`|ΔE_N| ≤ N (δ_X2C + δ_pol)`), COMPETING-BRANCH
VARIATIONAL CROSSING LAW, AND STRICTLY IRREDUCIBLE `.rooted` SUBSTRATE BRIDGE (Module 98).

Strictly aligned with:
  - Module 36: `Foundation/Rung2_Matter_3D/BellChshTsirelsonAndSpinDoubleCover.lean`
  - Module 40: `Foundation/Rung2_Matter_3D/LatticeYangMillsOSTensorBornAndKaehler.lean`
  - Module 93: `Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean`
  - Module 94: `Foundation/Rung2_Matter_3D/LivingMultiNucleonPlatonicSkyrmionsAndBindingClosure.lean`
  - Module 95: `Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean`
  - Module 97: `Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean`
  - Planned Companion Experiments: `EXP-LP-098A`, `EXP-LP-098B`, `EXP-LP-098C`.

Five load-bearing theorem parts (`0 sorry`, strictly `[propext, Classical.choice, Quot.sound]`,
`0 native_decide`, `0 set_option`, `0` custom axioms, `0` warnings, zero user-defined global instances):
  1. **Part 1 (`.mathematics`) — Finkelstein–Rubinstein `ℤ₂` Spin-Statistics & OS-Positive
     Alternating Slater / Karlin–McGregor Transfer Operator**
     (`fr_spin_statistics_framed_exchange_and_os_alternating_transfer_law`):
     - `Q₈ → V₄` quaternion double-cover commutator `qK * qI * qK⁻¹ * qI⁻¹ = -1 ∈ ker(quatToSO3)`
       with projected commutation in `SO(3)`, PLUS the adversarial scalar-character no-go
       `∀ χ : H →* ℂˣ, χ(-1) = 1` (proving the spinorial sign lives on the covering-space /
       spinor representation, not a 1D character of `Q₈`);
     - Explicit continuous framed 2-Skyrmion attractive-channel exchange path (`h_A(t) = exp(k π t / 2)`,
       `g_A(t) = exp(-j π t / 2)`, proved `Continuous pathA` with `d ≠ 0 → x₁(0) ≠ x₂(0)`) closing
       with signed-permutation holonomy `g_A = spSwap 0 1` (`frChar g_A = -1`) while preserving
       perpendicular relative orientation at every `t`, paired with the **positive control**
       (`h_B(t) = exp(i π t / 2), g_B = 1`, proved `Continuous pathB`) swapping the exact same centers
       with lifted holonomy `g_B = spMul (spFlip 0) (spSwap 0 1)` (`frChar g_B = +1`);
     - Explicit continuous based `S³` null-homotopy `H : ℝ × ℝ → unitary ℍ` contracting `spinZQuat(4π t)`
       to `1` while keeping `H(s, 0) = H(s, 1) = 1`, alongside `(spinZQuat (2π)).1 = -1 ≠ 1`;
     - Exact 4-character classification (with distinctness) of the signed-permutation group
       `Γ_N = (ℤ₂)^N ⋊ S_N` (`N ≥ 2`), intermediate reduction from 4 → 2 choices under the explicit
       FR identification (`frameFlip = swap`), uniquely forcing `χ = χ_FR` once spin-1/2
       (`frameFlip = -1`) is chosen;
     - Exact OS Gram factorization, PSD reflection positivity (including symmetric diagonal weights
       `Dᴴ T_FR D ⪰ 0`), Karlin–McGregor determinant formula `T_FR x y = (1/N!) det[K(x_a, y_b)]`,
       Pauli vanishing on coincident spin-orbital tuples, vanishing for `N > M`, and exact top
       eigenvalue `∏_{a < N} μ_a` attained by `slaterDet` (strictly `< μ_0^N` iff `N` exceeds the
       multiplicity of `μ_0`, for strictly positive weights `∀ k, 0 < μ k`).
  2. **Part 2 (`.mathematics`) — Fixed-Displacement Kogut–Susskind Dual Living Electrostatics &
     Complete Destruction of No-Go Wall #2**
     (`ks_fixed_displacement_dual_electrostatics_and_anti_collapse_law`):
     - Exact negative-strain Legendre–Fenchel dual linking `F_ks(r, s)` directly to Module 93's
       `E_clr(r, -E² / (8π u_* k))` (zero new substrate primitives!);
     - Exact perspective identity, strict joint convexity of `ksGraphEnergy r a u_* f K` on
       `{f | graphDiv f = q} × (0, ∞)^E`, and exact global **existence & uniqueness** of `(f_*, K_*)`
       via closed-domain reduction `K ≥ K_vac r`;
     - Unique zero-melting equilibrium `K_ks r s ≥ K_vac r` (`>` for `s > 0`), exact two-sided
       analytic sandwich `k max(1, s^{1/3}) ≤ K_ks r s ≤ (r/2)(1 + s^{1/3})` and
       `(2 k² / r) s / (1 + s^{1/3}) ≤ F_ks r s ≤ min(k s, (3/2) k s^{2/3})`;
     - Exact `C¹` derivative `F_ks'(s) = k² / K_ks(r, s)`, concavity in `s` + exact positive
       reference-subtracted screening shift (`ΔU_KS ≥ 0`, strictly `> 0` whenever `∃ e, 0 < w e ∧ s_tot e < s_nuc e`),
       AND simultaneous strict convexity of `x ↦ h_ks(x) = u_* F_ks(2π x² / (u_* k))` in flux `f`;
     - Ultra-clean **Jensen Disjoint-Cut Global Lower Bound** (`U_graph ≥ d A h_ks(Q / A) > 0`
       independent of `a`) AND **Simple-Filament `Ω(a^{-2/3})` Blowup (`→ +∞` as `a → 0⁺`)**,
       completely demolishing No-Go Wall #2 for this fixed-displacement constitutive model;
     - Radial point-charge field bound `|E_ks(D)| ≤ min(|D|, (8π u_* k)^{1/3} |D|^{1/3})`, exact
       integrable radial potential majorant `3 (8π u_* k |Q|)^{1/3} R^{1/3}`, certified
       `IntervalIntegrable` finite-radius KS radial self-energy on `0..R` with dominated upper bound
       and exact finite-radius rescaling `U_rad(Q; √|Q| X) = |Q|^{3/2} U_rad(1; X)` (infinite-domain
       `R → ∞` convergence and `φ_Q(0) = 3 U_point(Q)/(2Q)` are tested numerically in planned `EXP-LP-098B`),
       AND living `CliffordCLR` ODE (`dK/dt ≠ 0`) exact Lyapunov descent (`≤ 0`, `< 0` off equilibrium)
       with strictly positive repulsion drift for `0 < K < K_vac r` and opposing initial drift
       `+η R_+(k) s > 0` at `K = K_vac r`!
  3. **Part 3 (`.mathematics`) — Conditional Skyrmion Symmetry–Coulomb Valley Minimizer &
     Nonlinear KS Nuclear-Sensitivity Bound (`|ΔE_N| ≤ N (δ_X2C + δ_pol)`)**
     (`skyrmion_valley_and_nonlinear_ks_nuclear_sensitivity_law`):
     - Clean `x = B^{1/3}` polynomial reformulation `x⁶ = Z² (4 + β x²)` proving existence,
       uniqueness, `B_*(Z) > 2 Z`, strict monotonicity in `Z`, and strictly increasing neutron
       excess `B_*(Z) / (2 Z) = √(1 + β x_*² / 4)`;
     - Exact 1-Lipschitz dielectric field law `0 ≤ E_ks(D₂) - E_ks(D₁) ≤ D₂ - D₁` (proved purely
       from monotonicity of `D(E) = (K_eq/k) E`, zero `C²` calculus needed!) yielding exact
       quadrature perturbation bound `|ΔU_corr(X)| ≤ N δ_pol`, explicitly composed total-energy bound
       `|E_tot2(x₂) - E_tot1(x₁)| ≤ N (δ_X2C + δ_pol)` and neutral-plus-cation ionization bound
       `|IE₂ - IE₁| ≤ (2 N - 1) (δ_X2C + δ_pol)`, plus radial point-vs-finite KS potential bound
       `6 (8π u_* k Z)^{1/3} R_c^{1/3}`.
  4. **Part 4 (`.mathematics`) — Competing-Branch Variational Level-Crossing Criterion &
     Double-Crossing Counterexample**
     (`competing_branch_variational_crossing_and_counterexample_law`):
     - Exact crossing existence via IVT, unique crossing under uniform variational slope separation
       `∂_t H_B - ∂_t H_A ≤ -μ < 0`, AND explicit decreasing concave double-crossing counterexample
       (`E_A(t) = min(-t, 3 - 4t)`, `E_B(t) = 1 - 3t` crossing at `t = 1/2` and `t = 2`).
  5. **Part 5 (`.rooted`, `eft_interface_bridged`) — Strictly Irreducible
     `LivingFRKogutSusskindBridgePackage` Substrate Bridge & Non-Vacuous `N = 2` Witness**
     (`canonical_living_fr_ks_periodic_table_substrate_bridge`):
     - Wires Rung-0 `SubstrateSpec S`, Rung-2.2 `LivingSolitonEmergencePackage S`, and
       `LivingFRKogutSusskindBridgePackage S P` (`a_lat > 0, u_star > 0`, 4/4 own fields strictly
       load-bearing) into `5/5` top-level spine-reaching conjuncts coupling shared `(S, P, B)`
       parameters: (1) FR `Γ_N` character reduction + PSD OS-positive `T_FR` (with coincident-tuple
       Pauli vanishing) + Slater 1-RDM charge neutrality + conditional on a Poisson solution `φ`,
       unique fixed-displacement KS minimizer, opposing initial living CLR drifts
       (`K̇_direct < 0 < K̇_KS`), and KS Lyapunov `HasDerivAt ≤ 0` (`< 0` for nonzero flux);
       (2) disjoint-cut anti-collapse + simple-filament `Ω(a^{-2/3})` lower bound; (3) signed KS
       screening shift; and (4) nonlinear KS nuclear-sensitivity bound — witnessed non-vacuously at
       `N = 2, M = 3, r_lat = 6` with a genuinely nonzero alternating transfer (`T_FR (0,1) (0,1) = 1/2`,
       `T_FR *ᵥ slaterDet X = slaterDet X`) and explicit initial tangent `K_lin` (`U̇_KS(0) < 0`)!
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.BellChshTsirelsonAndSpinDoubleCover
import Foundation.Rung2_Matter_3D.LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer

namespace Foundation.Rung2.LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei

open scoped BigOperators Matrix Quaternion ComplexConjugate ComplexOrder
open Real Finset Set Matrix Filter Topology
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec canonicalSubstrate_exists)
open Foundation.Rung2.BellChshTsirelsonAndSpinDoubleCover
  (imQuat quatToSO3Mat quatToSO3 quatToSO3_kernel_and_fibers spinZQuat)
open Foundation.Rung2.LatticeYangMillsOSTensorBornAndKaehler (osKernel osForm)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
  (R_plus R_plus_deriv R_plus_bounds R_plus_deriv_and_curvature_bounds R_plus_continuousOn_Ioi
   phiPlusSlope phiPlusSlope_zero phiPlusSlope_pos_eq phiPlusSlope_continuousOn
   phiPlusSlope_strictMonoOn phiPlusSlope_gt_linear
   phiPlus phiPlus_zero phiPlus_sub phiPlus_hasDerivAt phiPlus_strictConvexOn phiPlus_coercive
   clrDriftPlus clrDriftPlus_eq_mobility_form bondFreeEnergy
   K_eq K_eq_spec K_eq_eq_of_slope K_eq_strictMonoOn K_eq_monotone K_eq_continuous
   K_vac K_vac_pos e_vac B_bag B_bag_pos E_clr E_clr_le_bondFreeEnergy
   LivingSolitonEmergencePackage canonical_living_soliton_instantiation)
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas (stiefelProj)
open Foundation.Rung2.LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer
  (Config Wave osFeatureMat osFeatureMat_conjTranspose_mul osKernelN osKernelN_apply_eq_prod
   permMat permMat_mulVec permMat_one permMat_mul permMat_conjTranspose permMat_comm_osKernelN
   permSignC permSignC_one permSignC_mul permSignC_swap
   sectorProj symProj antisymProj sectorProj_properties
   slaterDet slaterDet_antisym_pauli_and_unitary_cov slaterDet_norm_one_on_stiefel
   graphDiv graphGrad graphDiv_adjoint_and_global_neutrality thomsonEnergy
   fixed_dielectric_thomson_principle edgeStrain)

noncomputable section

/-! ##########################################################################################
    PART 1 — FINKELSTEIN–RUBINSTEIN `ℤ₂` SPIN-STATISTICS (`Q₈ → V₄`, FRAMED 2-SKYRMION
    EXCHANGE + POSITIVE CONTROL, BASED `S³` NULL-HOMOTOPY, `Γ_N` 4-CHARACTER CLASSIFICATION,
    & OS-POSITIVE ALTERNATING SLATER / KARLIN–MCGREGOR TRANSFER OPERATOR)
    ########################################################################################## -/

section FRSpinStatisticsAndOSTransfer

/-- Unit quaternion `1 ∈ unitary ℍ`. -/
def qOne : unitary ℍ := 1

/-- Unit quaternion `-1 ∈ unitary ℍ`. -/
def qNegOne : unitary ℍ :=
  ⟨(-1 : ℍ), by
    rw [Unitary.mem_iff]
    exact ⟨by simp, by simp⟩⟩

/-- Unit quaternion `i ∈ unitary ℍ`. -/
def qI : unitary ℍ :=
  ⟨⟨0, 1, 0, 0⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨0, 1, 0, 0⟩ : ℍ) = 1 := by simp [Quaternion.normSq_def']
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Unit quaternion `j ∈ unitary ℍ`. -/
def qJ : unitary ℍ :=
  ⟨⟨0, 0, 1, 0⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨0, 0, 1, 0⟩ : ℍ) = 1 := by simp [Quaternion.normSq_def']
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Unit quaternion `k ∈ unitary ℍ`. -/
def qK : unitary ℍ :=
  ⟨⟨0, 0, 0, 1⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨0, 0, 0, 1⟩ : ℍ) = 1 := by simp [Quaternion.normSq_def']
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Continuous 1-parameter `unitary ℍ` rotation `exp(i θ / 2)`. -/
def quatExpI (θ : ℝ) : unitary ℍ :=
  ⟨⟨Real.cos (θ / 2), Real.sin (θ / 2), 0, 0⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨Real.cos (θ / 2), Real.sin (θ / 2), 0, 0⟩ : ℍ) = 1 := by
      simp only [Quaternion.normSq_def']; linarith [Real.cos_sq_add_sin_sq (θ / 2)]
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Continuous 1-parameter `unitary ℍ` rotation `exp(j θ / 2)`. -/
def quatExpJ (θ : ℝ) : unitary ℍ :=
  ⟨⟨Real.cos (θ / 2), 0, Real.sin (θ / 2), 0⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨Real.cos (θ / 2), 0, Real.sin (θ / 2), 0⟩ : ℍ) = 1 := by
      simp only [Quaternion.normSq_def']; linarith [Real.cos_sq_add_sin_sq (θ / 2)]
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Continuous 1-parameter `unitary ℍ` rotation `exp(k θ / 2)`. -/
def quatExpK (θ : ℝ) : unitary ℍ :=
  ⟨⟨Real.cos (θ / 2), 0, 0, Real.sin (θ / 2)⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨Real.cos (θ / 2), 0, 0, Real.sin (θ / 2)⟩ : ℍ) = 1 := by
      simp only [Quaternion.normSq_def']; linarith [Real.cos_sq_add_sin_sq (θ / 2)]
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- **`Q₈ → V₄` Commutator & Adversarial Scalar-Character No-Go:**
1. In `unitary ℍ ≅ SU(2)`, `qK * qI * qK⁻¹ * qI⁻¹ = -1 ≠ 1` lies in `ker(quatToSO3)`;
2. Under `quatToSO3 : unitary ℍ →* SO(3)`, the projected half-turns commute (`V₄`);
3. For ANY subgroup `H ≤ unitary ℍ` containing `qI, qK` (in particular `Q₈` or all of `SU(2)`)
   and ANY 1D homomorphism `χ : H →* ℂˣ`, `χ(-1) = 1` (proving the spinorial `-1` sign belongs
   to the covering-space / spinor representation, not a 1D scalar character of `Q₈`). -/
theorem q8_commutator_and_scalar_char_no_go :
    (qK * qI * qK⁻¹ * qI⁻¹ = qNegOne) ∧
    (qNegOne ≠ 1) ∧
    (quatToSO3 qNegOne = 1) ∧
    (quatToSO3 qK * quatToSO3 qI = quatToSO3 qI * quatToSO3 qK) ∧
    (∀ (H : Subgroup (unitary ℍ)), qI ∈ H → qK ∈ H →
      ∀ (hNeg : qNegOne ∈ H) (χ : H →* ℂˣ),
      χ ⟨qNegOne, hNeg⟩ = 1) := by
  have hcomm : qK * qI * qK⁻¹ * qI⁻¹ = qNegOne := by
    apply Subtype.ext
    change qK.1 * qI.1 * star qK.1 * star qI.1 = (-1 : ℍ)
    ext <;> simp [qK, qI]
  have hne : qNegOne ≠ 1 := by
    intro h
    have hre := congrArg (fun u : unitary ℍ => u.1.re) h
    simp [qNegOne] at hre
    norm_num at hre
  have hker : quatToSO3 qNegOne = 1 :=
    (quatToSO3_kernel_and_fibers.2.1 qNegOne).2 (Or.inr rfl)
  have hproj_comm : quatToSO3 qK * quatToSO3 qI = quatToSO3 qI * quatToSO3 qK := by
    have h1 : quatToSO3 (qK * qI * qK⁻¹ * qI⁻¹) = 1 := by rw [hcomm, hker]
    simp only [map_mul, map_inv] at h1
    calc quatToSO3 qK * quatToSO3 qI
        = (quatToSO3 qK * quatToSO3 qI * (quatToSO3 qK)⁻¹ * (quatToSO3 qI)⁻¹) *
            (quatToSO3 qI * quatToSO3 qK) := by group
      _ = 1 * (quatToSO3 qI * quatToSO3 qK) := by rw [h1]
      _ = quatToSO3 qI * quatToSO3 qK := one_mul _
  refine ⟨hcomm, hne, hker, hproj_comm, ?_⟩
  intro H hI hK hNeg χ
  let uI : H := ⟨qI, hI⟩
  let uK : H := ⟨qK, hK⟩
  let uNeg : H := ⟨qNegOne, hNeg⟩
  have hsub : uK * uI * uK⁻¹ * uI⁻¹ = uNeg := by
    apply Subtype.ext
    exact hcomm
  calc χ uNeg = χ (uK * uI * uK⁻¹ * uI⁻¹) := by rw [hsub]
    _ = χ uK * χ uI * (χ uK)⁻¹ * (χ uI)⁻¹ := by simp [map_mul, map_inv]
    _ = (χ uK * (χ uK)⁻¹) * (χ uI * (χ uI)⁻¹) := by
        rw [mul_assoc (χ uK), mul_comm (χ uI), ← mul_assoc (χ uK), mul_assoc]
    _ = 1 := by simp

/-- Simultaneous spatial-rotation (`h`) and isorotation (`g`) action on a framed Skyrmion
`(x, q) ↦ (R(h) x, g q h⁻¹)` (Gillard–Harland–Kirk–Maybee–Speight convention). -/
def framedAction (g h : unitary ℍ) (x : Fin 3 → ℝ) (q : unitary ℍ) :
    (Fin 3 → ℝ) × unitary ℍ :=
  ((quatToSO3 h).1 *ᵥ x, g * q * h⁻¹)

/-- **Explicit Continuous Framed 2-Skyrmion Exchange Path & Positive Control:**
Starting from two attractive-channel `B = 1` hedgehogs at `x₁(0) = (0, d, 0), q₁(0) = 1` and
`x₂(0) = (0, -d, 0), q₂(0) = i` (relative twist `i` perpendicular to separation `e_y`):
- **Path A (`h_A(t) = exp(k π t / 2), g_A(t) = exp(-j π t / 2)`):** continuous in `t`, keeps the
  relative internal orientation `q₁(t)⁻¹ q₂(t)` purely imaginary and orthogonal to `x₁(t) - x₂(t)`
  at EVERY `t ∈ ℝ`, and closes at `t = 1` with `x₁(1) = x₂(0), x₂(1) = x₁(0), q₁(1) = q₂(0),
  q₂(1) = q₁(0)` (zero frame flips + odd transposition → FR sign `-1`);
- **Path B (Positive Control: `h_B(t) = exp(i π t / 2), g_B(t) = 1`):** continuous in `t`, swaps
  the EXACT same spatial centers `x₁(1) = x₂(0), x₂(1) = x₁(0)`, YET closes with lifted frames
  `q₁(1) = -q₂(0)` (`qNegOne * q₂(0)`) and `q₂(1) = q₁(0)` (one `-1` frame flip cancelling the odd
  transposition → FR sign `+1`). -/
theorem framed_two_skyrmion_exchange_and_positive_control (d : ℝ) :
    let x1_0 : Fin 3 → ℝ := ![0, d, 0]
    let x2_0 : Fin 3 → ℝ := ![0, -d, 0]
    let q1_0 : unitary ℍ := 1
    let q2_0 : unitary ℍ := qI
    let pathA := fun t : ℝ =>
      (framedAction (quatExpJ (-(Real.pi * t))) (quatExpK (Real.pi * t)) x1_0 q1_0,
       framedAction (quatExpJ (-(Real.pi * t))) (quatExpK (Real.pi * t)) x2_0 q2_0)
    let pathB := fun t : ℝ =>
      (framedAction 1 (quatExpI (Real.pi * t)) x1_0 q1_0,
       framedAction 1 (quatExpI (Real.pi * t)) x2_0 q2_0)
    -- Non-degeneracy for d ≠ 0 and full path continuity
    (d ≠ 0 → x1_0 ≠ x2_0) ∧
    Continuous pathA ∧
    Continuous pathB ∧
    -- Path A endpoints & relative perpendicular attractive-channel preservation
    (pathA 0 = ((x1_0, q1_0), (x2_0, q2_0))) ∧
    ((pathA 1).1.1 = x2_0 ∧ (pathA 1).2.1 = x1_0 ∧
     (pathA 1).1.2 = q2_0 ∧ (pathA 1).2.2 = q1_0) ∧
    (∀ t : ℝ,
      let relQ := ((pathA t).1.2⁻¹ * (pathA t).2.2).1
      let sep := fun μ : Fin 3 => (pathA t).1.1 μ - (pathA t).2.1 μ
      relQ.re = 0 ∧ relQ.imI * sep 0 + relQ.imJ * sep 1 + relQ.imK * sep 2 = 0) ∧
    -- Path B (positive control) endpoints: identical center swap, opposite lifted frame sign
    (pathB 0 = ((x1_0, q1_0), (x2_0, q2_0))) ∧
    ((pathB 1).1.1 = x2_0 ∧ (pathB 1).2.1 = x1_0 ∧
     (pathB 1).1.2 = qNegOne * q2_0 ∧ (pathB 1).2.2 = q1_0) := by
  intro x1_0 x2_0 q1_0 q2_0 pathA pathB
  have hdistinct : d ≠ 0 → x1_0 ≠ x2_0 := by
    intro hd heq
    have h1 := congrFun heq 1
    simp [x1_0, x2_0] at h1
    exact hd (by linarith)
  have hcont_expK : Continuous (fun t : ℝ => quatExpK (Real.pi * t)) := by
    refine Continuous.subtype_mk ?_ _
    have hfun : (fun t : ℝ => (⟨Real.cos (Real.pi * t / 2), 0, 0, Real.sin (Real.pi * t / 2)⟩ : ℍ)) =
        fun t : ℝ => Real.cos (Real.pi * t / 2) • (1 : ℍ) + Real.sin (Real.pi * t / 2) • qK.1 := by
      ext t <;> simp [qK]
    rw [hfun]; fun_prop
  have hcont_expJ : Continuous (fun t : ℝ => quatExpJ (-(Real.pi * t))) := by
    refine Continuous.subtype_mk ?_ _
    have hfun : (fun t : ℝ => (⟨Real.cos (-(Real.pi * t) / 2), 0, Real.sin (-(Real.pi * t) / 2), 0⟩ : ℍ)) =
        fun t : ℝ => Real.cos (-(Real.pi * t) / 2) • (1 : ℍ) + Real.sin (-(Real.pi * t) / 2) • qJ.1 := by
      ext t <;> simp [qJ]
    rw [hfun]; fun_prop
  have hcont_expI : Continuous (fun t : ℝ => quatExpI (Real.pi * t)) := by
    refine Continuous.subtype_mk ?_ _
    have hfun : (fun t : ℝ => (⟨Real.cos (Real.pi * t / 2), Real.sin (Real.pi * t / 2), 0, 0⟩ : ℍ)) =
        fun t : ℝ => Real.cos (Real.pi * t / 2) • (1 : ℍ) + Real.sin (Real.pi * t / 2) • qI.1 := by
      ext t <;> simp [qI]
    rw [hfun]; fun_prop
  have hcont_action : ∀ (g h : ℝ → unitary ℍ) (x : Fin 3 → ℝ) (q : unitary ℍ),
      Continuous g → Continuous h → Continuous (fun t => framedAction (g t) (h t) x q) := by
    intro g h x q hg hh
    unfold framedAction
    refine Continuous.prodMk ?_ ?_
    · refine continuous_pi fun μ => ?_
      have hre : Continuous (fun t => (h t).1.re) := Quaternion.continuous_re.comp (continuous_subtype_val.comp hh)
      have himI : Continuous (fun t => (h t).1.imI) := Quaternion.continuous_imI.comp (continuous_subtype_val.comp hh)
      have himJ : Continuous (fun t => (h t).1.imJ) := Quaternion.continuous_imJ.comp (continuous_subtype_val.comp hh)
      have himK : Continuous (fun t => (h t).1.imK) := Quaternion.continuous_imK.comp (continuous_subtype_val.comp hh)
      fin_cases μ <;>
        (simp only [quatToSO3, quatToSO3Mat, Matrix.mulVec, dotProduct, Fin.sum_univ_three];
         fun_prop)
    · exact (hg.mul continuous_const).mul hh.inv
  have hcontA : Continuous pathA :=
    (hcont_action _ _ x1_0 q1_0 hcont_expJ hcont_expK).prodMk
      (hcont_action _ _ x2_0 q2_0 hcont_expJ hcont_expK)
  have hcontB : Continuous pathB :=
    (hcont_action _ _ x1_0 q1_0 continuous_const hcont_expI).prodMk
      (hcont_action _ _ x2_0 q2_0 continuous_const hcont_expI)
  have hExpK0 : quatExpK 0 = 1 := by
    apply Subtype.ext; ext <;> simp [quatExpK]
  have hExpJ0 : quatExpJ 0 = 1 := by
    apply Subtype.ext; ext <;> simp [quatExpJ]
  have hExpI0 : quatExpI 0 = 1 := by
    apply Subtype.ext; ext <;> simp [quatExpI]
  have hExpKpi : quatExpK Real.pi = qK := by
    apply Subtype.ext; ext <;> simp [quatExpK, qK, Real.cos_pi_div_two, Real.sin_pi_div_two]
  have hExpJnegpi : quatExpJ (-Real.pi) = qNegOne * qJ := by
    apply Subtype.ext
    change (⟨Real.cos (-Real.pi / 2), 0, Real.sin (-Real.pi / 2), 0⟩ : ℍ) = (-1 : ℍ) * qJ.1
    rw [neg_div, Real.cos_neg, Real.sin_neg, Real.cos_pi_div_two, Real.sin_pi_div_two]
    ext <;> simp [qJ]
  have hExpIpi : quatExpI Real.pi = qI := by
    apply Subtype.ext; ext <;> simp [quatExpI, qI, Real.cos_pi_div_two, Real.sin_pi_div_two]
  have hA0 : pathA 0 = ((x1_0, q1_0), (x2_0, q2_0)) := by
    dsimp [pathA, framedAction]
    simp [hExpK0, hExpJ0]
  have hB0 : pathB 0 = ((x1_0, q1_0), (x2_0, q2_0)) := by
    dsimp [pathB, framedAction]
    simp [hExpI0]
  have hA1 : (pathA 1).1.1 = x2_0 ∧ (pathA 1).2.1 = x1_0 ∧
      (pathA 1).1.2 = q2_0 ∧ (pathA 1).2.2 = q1_0 := by
    dsimp [pathA, framedAction]
    simp only [mul_one, hExpKpi, hExpJnegpi]
    refine ⟨?_, ?_, ?_, ?_⟩
    · ext μ; fin_cases μ <;>
        simp [quatToSO3, quatToSO3Mat, qK, x1_0, x2_0, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    · ext μ; fin_cases μ <;>
        simp [quatToSO3, quatToSO3Mat, qK, x1_0, x2_0, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    · apply Subtype.ext
      change ((-1 : ℍ) * qJ.1) * (1 : ℍ) * star qK.1 = qI.1
      ext <;> simp [qI, qJ, qK]
    · apply Subtype.ext
      change ((-1 : ℍ) * qJ.1) * qI.1 * star qK.1 = (1 : ℍ)
      ext <;> simp [qI, qJ, qK]
  have hAperp : ∀ t : ℝ,
      let relQ := ((pathA t).1.2⁻¹ * (pathA t).2.2).1
      let sep := fun μ : Fin 3 => (pathA t).1.1 μ - (pathA t).2.1 μ
      relQ.re = 0 ∧ relQ.imI * sep 0 + relQ.imJ * sep 1 + relQ.imK * sep 2 = 0 := by
    intro t
    have hrel : (pathA t).1.2⁻¹ * (pathA t).2.2 =
        quatExpK (Real.pi * t) * qI * (quatExpK (Real.pi * t))⁻¹ := by
      dsimp [pathA, framedAction, q1_0, q2_0]
      group
    dsimp only
    rw [hrel]
    have hq_val : (quatExpK (Real.pi * t) * qI * (quatExpK (Real.pi * t))⁻¹).1 =
        (⟨0, Real.cos (Real.pi * t), Real.sin (Real.pi * t), 0⟩ : ℍ) := by
      change (quatExpK (Real.pi * t)).1 * qI.1 * star (quatExpK (Real.pi * t)).1 = _
      have hcos2 : Real.cos (Real.pi * t / 2) ^ 2 - Real.sin (Real.pi * t / 2) ^ 2 =
          Real.cos (Real.pi * t) := by
        have h := Real.cos_two_mul (Real.pi * t / 2)
        have hsq := Real.cos_sq_add_sin_sq (Real.pi * t / 2)
        have h2 : 2 * (Real.pi * t / 2) = Real.pi * t := by ring
        rw [h2] at h; linarith
      have hsin2 : 2 * Real.sin (Real.pi * t / 2) * Real.cos (Real.pi * t / 2) =
          Real.sin (Real.pi * t) := by
        have h := Real.sin_two_mul (Real.pi * t / 2)
        have h2 : 2 * (Real.pi * t / 2) = Real.pi * t := by ring
        rw [h2] at h; linarith
      ext <;> simp [quatExpK, qI] <;> nlinarith [hcos2, hsin2]
    rw [hq_val]
    refine ⟨rfl, ?_⟩
    have hcos2 : Real.cos (Real.pi * t / 2) ^ 2 - Real.sin (Real.pi * t / 2) ^ 2 =
        Real.cos (Real.pi * t) := by
      have h := Real.cos_two_mul (Real.pi * t / 2)
      have hsq := Real.cos_sq_add_sin_sq (Real.pi * t / 2)
      have h2 : 2 * (Real.pi * t / 2) = Real.pi * t := by ring
      rw [h2] at h; linarith
    have hsin2 : 2 * Real.sin (Real.pi * t / 2) * Real.cos (Real.pi * t / 2) =
        Real.sin (Real.pi * t) := by
      have h := Real.sin_two_mul (Real.pi * t / 2)
      have h2 : 2 * (Real.pi * t / 2) = Real.pi * t := by ring
      rw [h2] at h; linarith
    have hsq := Real.cos_sq_add_sin_sq (Real.pi * t / 2)
    have hmat01 : (quatToSO3Mat (quatExpK (Real.pi * t)).1) 0 1 = -Real.sin (Real.pi * t) := by
      simp [quatToSO3Mat, quatExpK]; linarith [hsin2]
    have hmat11 : (quatToSO3Mat (quatExpK (Real.pi * t)).1) 1 1 = Real.cos (Real.pi * t) := by
      simp [quatToSO3Mat, quatExpK]; linarith [hcos2, hsq]
    have hstep_pos : ∀ y : ℝ,
        (quatToSO3 (quatExpK (Real.pi * t))).1 *ᵥ ![0, y, 0] =
          ![-Real.sin (Real.pi * t) * y, Real.cos (Real.pi * t) * y, 0] := by
      intro y
      ext μ; fin_cases μ
      · simp [quatToSO3, Matrix.mulVec, dotProduct, Fin.sum_univ_three, hmat01]
      · simp [quatToSO3, Matrix.mulVec, dotProduct, Fin.sum_univ_three, hmat11]
      · simp [quatToSO3, quatToSO3Mat, quatExpK, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    have hx1 : (pathA t).1.1 = ![-Real.sin (Real.pi * t) * d, Real.cos (Real.pi * t) * d, 0] :=
      hstep_pos d
    have hx2 : (pathA t).2.1 = ![-Real.sin (Real.pi * t) * (-d), Real.cos (Real.pi * t) * (-d), 0] :=
      hstep_pos (-d)
    rw [hx1, hx2]
    simp
    ring
  have hB1 : (pathB 1).1.1 = x2_0 ∧ (pathB 1).2.1 = x1_0 ∧
      (pathB 1).1.2 = qNegOne * q2_0 ∧ (pathB 1).2.2 = q1_0 := by
    dsimp [pathB, framedAction]
    simp only [mul_one, hExpIpi]
    refine ⟨?_, ?_, ?_, ?_⟩
    · ext μ; fin_cases μ <;>
        simp [quatToSO3, quatToSO3Mat, qI, x1_0, x2_0, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    · ext μ; fin_cases μ <;>
        simp [quatToSO3, quatToSO3Mat, qI, x1_0, x2_0, Matrix.mulVec, dotProduct, Fin.sum_univ_three]
    · apply Subtype.ext
      change (1 : ℍ) * (1 : ℍ) * star qI.1 = (-1 : ℍ) * qI.1
      ext <;> simp [qI]
    · apply Subtype.ext
      change (1 : ℍ) * qI.1 * star qI.1 = (1 : ℍ)
      ext <;> simp [qI]
  exact ⟨hdistinct, hcontA, hcontB, hA0, hA1, hAperp, hB0, hB1⟩

/-- Auxiliary unit-quaternion family `u(s, t) = cos(π s / 2) spinZQuat(4π t) + sin(π s / 2) j`
used for the explicit continuous based `S³` null-homotopy of the `4π` spinor loop. -/
def spin4piAux (p : ℝ × ℝ) : unitary ℍ :=
  ⟨⟨Real.cos (Real.pi * p.1 / 2) * Real.cos (2 * Real.pi * p.2),
    Real.cos (Real.pi * p.1 / 2) * (-Real.sin (2 * Real.pi * p.2)),
    Real.sin (Real.pi * p.1 / 2), 0⟩, by
    rw [Unitary.mem_iff]
    have hns : Quaternion.normSq (⟨Real.cos (Real.pi * p.1 / 2) * Real.cos (2 * Real.pi * p.2),
        Real.cos (Real.pi * p.1 / 2) * (-Real.sin (2 * Real.pi * p.2)),
        Real.sin (Real.pi * p.1 / 2), 0⟩ : ℍ) = 1 := by
      simp only [Quaternion.normSq_def']
      have hc1 := Real.cos_sq_add_sin_sq (Real.pi * p.1 / 2)
      have hc2 := Real.cos_sq_add_sin_sq (2 * Real.pi * p.2)
      nlinarith
    exact ⟨by rw [Quaternion.star_mul_self, hns]; exact Quaternion.coe_one,
           by rw [Quaternion.self_mul_star, hns]; exact Quaternion.coe_one⟩⟩

/-- Explicit based `S³` null-homotopy `H(s, t) = u(s, 0)⁻¹ * u(s, t)` contracting `spinZQuat(4π t)`
to the constant loop `1` while keeping both endpoints fixed at `1`. -/
def spin4piHomotopy (p : ℝ × ℝ) : unitary ℍ :=
  (spin4piAux (p.1, 0))⁻¹ * spin4piAux p

/-- **Explicit Continuous Based `S³` Null-Homotopy of the `4π` Spinor Loop (`2π` Sign-Flip Contrast):**
`spin4piHomotopy : ℝ × ℝ → unitary ℍ` is continuous, contracts `t ↦ spinZQuat (4 * π * t)` at `s = 0`
to the constant loop `1` at `s = 1`, fixes the basepoint `H(s, 0) = H(s, 1) = 1` for all `s`,
while `(spinZQuat (2 * π)).1 = -1 ≠ 1`. -/
theorem spinZQuat_4pi_based_null_homotopy :
    Continuous spin4piHomotopy ∧
    (∀ t : ℝ, spin4piHomotopy (0, t) = spinZQuat (4 * Real.pi * t)) ∧
    (∀ t : ℝ, spin4piHomotopy (1, t) = 1) ∧
    (∀ s : ℝ, spin4piHomotopy (s, 0) = 1) ∧
    (∀ s : ℝ, spin4piHomotopy (s, 1) = 1) ∧
    ((spinZQuat (2 * Real.pi)).1 = -1 ∧ (spinZQuat (2 * Real.pi)).1 ≠ 1) := by
  have hcont_aux : Continuous spin4piAux := by
    refine Continuous.subtype_mk ?_ _
    have hform : (fun x : ℝ × ℝ =>
        (⟨Real.cos (Real.pi * x.1 / 2) * Real.cos (2 * Real.pi * x.2),
          Real.cos (Real.pi * x.1 / 2) * (-Real.sin (2 * Real.pi * x.2)),
          Real.sin (Real.pi * x.1 / 2), 0⟩ : ℍ)) = fun p =>
        (Real.cos (Real.pi * p.1 / 2) * Real.cos (2 * Real.pi * p.2)) • qOne.1 +
        (Real.cos (Real.pi * p.1 / 2) * (-Real.sin (2 * Real.pi * p.2))) • qI.1 +
        (Real.sin (Real.pi * p.1 / 2)) • qJ.1 := by
      ext p <;> simp [qOne, qI, qJ]
    rw [hform]
    fun_prop
  have hcont : Continuous spin4piHomotopy := by
    have h1 : Continuous (fun p : ℝ × ℝ => (spin4piAux (p.1, 0))⁻¹) :=
      continuous_inv.comp (hcont_aux.comp (continuous_fst.prodMk continuous_const))
    exact h1.mul hcont_aux
  have h0 : ∀ t : ℝ, spin4piHomotopy (0, t) = spinZQuat (4 * Real.pi * t) := by
    intro t
    have h00 : spin4piAux (0, 0) = 1 := by
      apply Subtype.ext; ext <;> simp [spin4piAux]
    unfold spin4piHomotopy
    rw [h00, inv_one, one_mul]
    apply Subtype.ext
    have h4 : 4 * Real.pi * t / 2 = 2 * Real.pi * t := by ring
    ext <;> simp [spin4piAux, spinZQuat, h4]
  have h1 : ∀ t : ℝ, spin4piHomotopy (1, t) = 1 := by
    intro t
    have heq : spin4piAux (1, t) = spin4piAux (1, 0) := by
      apply Subtype.ext
      ext <;> simp [spin4piAux, Real.cos_pi_div_two]
    unfold spin4piHomotopy
    rw [heq, inv_mul_cancel]
  have hb0 : ∀ s : ℝ, spin4piHomotopy (s, 0) = 1 := fun s => inv_mul_cancel _
  have hb1 : ∀ s : ℝ, spin4piHomotopy (s, 1) = 1 := by
    intro s
    have heq : spin4piAux (s, 1) = spin4piAux (s, 0) := by
      apply Subtype.ext
      ext <;> simp [spin4piAux, Real.cos_two_pi, Real.sin_two_pi]
    unfold spin4piHomotopy
    rw [heq, inv_mul_cancel]
  have h2pi : (spinZQuat (2 * Real.pi)).1 = -1 := by
    have h2 : 2 * Real.pi / 2 = Real.pi := by ring
    ext <;> simp [spinZQuat, h2, Real.cos_pi, Real.sin_pi]
  have h2pi_ne : (spinZQuat (2 * Real.pi)).1 ≠ 1 := by
    rw [h2pi]; intro h
    have hre := congrArg QuaternionAlgebra.re h
    simp at hre; norm_num at hre
  exact ⟨hcont, h0, h1, hb0, hb1, h2pi, h2pi_ne⟩

/-- Signed-permutation group element `g = (ε, σ) ∈ Γ_N = (ℤ₂)^N ⋊ S_N` (zero global instances):
`flips a = true` represents a `2π` frame flip (`-1`) on particle `a`, and `perm` is the particle
permutation `σ ∈ S_N`. -/
@[ext]
structure SignedPerm (N : ℕ) where
  flips : Fin N → Bool
  perm : Equiv.Perm (Fin N)

/-- Identity element `(false, 1) ∈ Γ_N`. -/
def spOne (N : ℕ) : SignedPerm N := ⟨fun _ => false, 1⟩

/-- Semidirect-product multiplication `(ε, σ) * (η, τ) = (a ↦ xor (ε a) (η (σ⁻¹ a)), σ * τ)`. -/
def spMul {N : ℕ} (g h : SignedPerm N) : SignedPerm N :=
  ⟨fun a => xor (g.flips a) (h.flips (g.perm⁻¹ a)), g.perm * h.perm⟩

/-- Semidirect-product inverse `(ε, σ)⁻¹ = (a ↦ ε (σ a), σ⁻¹)`. -/
def spInv {N : ℕ} (g : SignedPerm N) : SignedPerm N :=
  ⟨fun a => g.flips (g.perm a), g.perm⁻¹⟩

/-- Single-particle `2π` frame flip on particle `a`. -/
def spFlip {N : ℕ} [DecidableEq (Fin N)] (a : Fin N) : SignedPerm N :=
  ⟨fun b => decide (b = a), 1⟩

/-- Pure particle permutation `(false, σ) ∈ Γ_N`. -/
def spPure {N : ℕ} (σ : Equiv.Perm (Fin N)) : SignedPerm N :=
  ⟨fun _ => false, σ⟩

/-- Pure transposition swapping particles `a` and `b` with zero frame flips. -/
def spSwap {N : ℕ} (a b : Fin N) : SignedPerm N :=
  spPure (Equiv.swap a b)

/-- Sign `±1 ∈ ℂ` of a boolean flip (`false ↦ 1`, `true ↦ -1`). -/
def boolSignC (b : Bool) : ℂ := if b then (-1 : ℂ) else 1

private lemma boolSignC_xor (b₁ b₂ : Bool) :
    boolSignC (xor b₁ b₂) = boolSignC b₁ * boolSignC b₂ := by
  cases b₁ <;> cases b₂ <;> simp [boolSignC]

/-- The four explicit 1D complex characters of `Γ_N = (ℤ₂)^N ⋊ S_N`, indexed by independent
frame-flip parity `b_flip` and exchange parity `b_swap`. -/
def signedPermChar {N : ℕ} (b_flip b_swap : Bool) (g : SignedPerm N) : ℂ :=
  (if b_flip then ∏ a : Fin N, boolSignC (g.flips a) else 1) *
  (if b_swap then permSignC g.perm else 1)

/-- The Finkelstein–Rubinstein spin-1/2 fermionic character `χ_FR(ε, σ) = sgn(σ) ∏_a ε_a`. -/
abbrev frChar {N : ℕ} : SignedPerm N → ℂ := signedPermChar true true

private lemma spMul_assoc {N : ℕ} (g h k : SignedPerm N) :
    spMul (spMul g h) k = spMul g (spMul h k) := by
  ext a
  · simp [spMul]
  · simp [spMul, mul_assoc]

private lemma spMul_one {N : ℕ} (g : SignedPerm N) : spMul g (spOne N) = g := by
  ext a <;> simp [spMul, spOne]

private lemma spOne_mul {N : ℕ} (g : SignedPerm N) : spMul (spOne N) g = g := by
  ext a <;> simp [spMul, spOne]

private lemma spMul_inv {N : ℕ} (g : SignedPerm N) : spMul g (spInv g) = spOne N := by
  ext a <;> simp [spMul, spInv, spOne]

private lemma spInv_mul {N : ℕ} (g : SignedPerm N) : spMul (spInv g) g = spOne N := by
  ext a <;> simp [spMul, spInv, spOne]

private lemma signedPermChar_mul {N : ℕ} (b_flip b_swap : Bool) (g h : SignedPerm N) :
    signedPermChar b_flip b_swap (spMul g h) =
      signedPermChar b_flip b_swap g * signedPermChar b_flip b_swap h := by
  unfold signedPermChar spMul
  have hprod : (∏ a : Fin N, boolSignC (xor (g.flips a) (h.flips (g.perm⁻¹ a)))) =
      (∏ a : Fin N, boolSignC (g.flips a)) * (∏ a : Fin N, boolSignC (h.flips a)) := by
    simp_rw [boolSignC_xor]
    rw [Finset.prod_mul_distrib]
    congr 1
    exact Fintype.prod_equiv g.perm⁻¹ _ _ fun _ => rfl
  cases b_flip <;> cases b_swap
  · simp
  · simp [permSignC_mul]
  · simp only [↓reduceIte, Bool.false_eq_true, mul_one]; exact hprod
  · simp only [↓reduceIte, permSignC_mul]; rw [hprod]; ring

private lemma signedPermChar_one {N : ℕ} (b_flip b_swap : Bool) :
    signedPermChar b_flip b_swap (spOne N) = 1 := by
  cases b_flip <;> cases b_swap <;> simp [signedPermChar, spOne, boolSignC, permSignC_one]

/-- **Exact 4-Character Classification of `Γ_N = (ℤ₂)^N ⋊ S_N` (`N ≥ 2`) & FR Reduction (4 → 2 → 1):**
1. All 4 characters `signedPermChar b_flip b_swap` are multiplicative on `Γ_N` and pairwise distinct;
2. Every multiplicative scalar character `χ : SignedPerm N → ℂ` (`χ 1 = 1`, `χ(g h) = χ(g) χ(h)`)
   equals `signedPermChar b_flip b_swap` for a unique `(b_flip, b_swap) : Bool × Bool`;
3. Imposing the explicit Finkelstein–Rubinstein topological identification
   `χ (spFlip ⟨0, _⟩) = χ (spSwap ⟨0, _⟩ ⟨1, _⟩)` eliminates 2 of the 4 characters, leaving ONLY
   the Bosonic character `signedPermChar false false ≡ 1` and the Fermionic character `frChar`;
4. Adding the spin-1/2 double-cover condition `χ (spFlip ⟨0, _⟩) = -1` UNIQUELY forces `χ = frChar`! -/
theorem signedPerm_four_char_classification_and_fr_reduction {N : ℕ} (hN : 2 ≤ N) :
    let i0 : Fin N := ⟨0, by omega⟩
    let i1 : Fin N := ⟨1, by omega⟩
    (∀ b₁ b₂, signedPermChar (N := N) b₁ b₂ (spOne N) = 1 ∧
      ∀ g h : SignedPerm N, signedPermChar b₁ b₂ (spMul g h) =
        signedPermChar b₁ b₂ g * signedPermChar b₁ b₂ h) ∧
    (∀ b₁ b₂ b₁' b₂', (∀ g : SignedPerm N, signedPermChar b₁ b₂ g = signedPermChar b₁' b₂' g) →
      b₁ = b₁' ∧ b₂ = b₂') ∧
    (∀ χ : SignedPerm N → ℂ, χ (spOne N) = 1 →
      (∀ g h, χ (spMul g h) = χ g * χ h) →
      ∃ b_flip b_swap : Bool, ∀ g : SignedPerm N, χ g = signedPermChar b_flip b_swap g) ∧
    (∀ χ : SignedPerm N → ℂ, χ (spOne N) = 1 →
      (∀ g h, χ (spMul g h) = χ g * χ h) →
      χ (spFlip i0) = χ (spSwap i0 i1) →
      (∀ g, χ g = signedPermChar false false g) ∨ (∀ g, χ g = frChar g)) ∧
    (∀ χ : SignedPerm N → ℂ, χ (spOne N) = 1 →
      (∀ g h, χ (spMul g h) = χ g * χ h) →
      χ (spFlip i0) = χ (spSwap i0 i1) →
      χ (spFlip i0) = -1 →
      ∀ g : SignedPerm N, χ g = frChar g) := by
  let i0 : Fin N := ⟨0, by omega⟩
  let i1 : Fin N := ⟨1, by omega⟩
  have h01 : i0 ≠ i1 := by
    intro h; have := congrArg Fin.val h; simp [i0, i1] at this
  have hflip_eval : ∀ (b₁ b₂ : Bool),
      signedPermChar b₁ b₂ (spFlip i0) = if b₁ then (-1 : ℂ) else 1 := by
    intro b₁ b₂
    have hprod : (∏ a : Fin N, boolSignC (decide (a = i0))) = -1 := by
      rw [Finset.prod_eq_single i0]
      · simp [boolSignC]
      · intro a _ ha; simp [boolSignC, ha]
      · intro h; exact absurd (Finset.mem_univ i0) h
    cases b₁ <;> cases b₂ <;> simp [signedPermChar, spFlip, hprod, permSignC_one]
  have hswap_eval : ∀ (b₁ b₂ : Bool),
      signedPermChar b₁ b₂ (spSwap i0 i1) = if b₂ then (-1 : ℂ) else 1 := by
    intro b₁ b₂
    cases b₁ <;> cases b₂ <;>
      simp [signedPermChar, spSwap, spPure, boolSignC, permSignC_swap h01]
  have hdist : ∀ b₁ b₂ b₁' b₂',
      (∀ g : SignedPerm N, signedPermChar b₁ b₂ g = signedPermChar b₁' b₂' g) →
      b₁ = b₁' ∧ b₂ = b₂' := by
    intro b₁ b₂ b₁' b₂' hall
    have hf := hall (spFlip i0)
    have hs := hall (spSwap i0 i1)
    rw [hflip_eval, hflip_eval] at hf
    rw [hswap_eval, hswap_eval] at hs
    constructor
    · cases b₁ <;> cases b₁' <;> simp at hf ⊢; norm_num at hf; norm_num at hf
    · cases b₂ <;> cases b₂' <;> simp at hs ⊢; norm_num at hs; norm_num at hs
  have hclass : ∀ χ : SignedPerm N → ℂ, χ (spOne N) = 1 →
      (∀ g h, χ (spMul g h) = χ g * χ h) →
      ∃ b_flip b_swap : Bool, ∀ g : SignedPerm N, χ g = signedPermChar b_flip b_swap g := by
    intro χ h1 hmul
    -- Step 1: χ(spFlip i0)² = 1, so χ(spFlip i0) ∈ {1, -1}
    have hfl_sq : χ (spFlip i0) * χ (spFlip i0) = 1 := by
      rw [← hmul]
      have hsq : spMul (spFlip i0) (spFlip i0) = spOne N := by
        ext a <;> simp [spMul, spFlip, spOne]
      rw [hsq, h1]
    have hfl_pm : χ (spFlip i0) = 1 ∨ χ (spFlip i0) = -1 := by
      have h0 : (χ (spFlip i0) - 1) * (χ (spFlip i0) + 1) = 0 := by linear_combination hfl_sq
      rcases mul_eq_zero.mp h0 with h | h
      · left; linear_combination h
      · right; linear_combination h
    -- Step 2: All single flips are conjugate in Γ_N, so χ(spFlip a) = χ(spFlip i0)
    have hfl_all : ∀ a : Fin N, χ (spFlip a) = χ (spFlip i0) := by
      intro a
      let s : SignedPerm N := spPure (Equiv.swap a i0)
      have hconj : spMul (spMul s (spFlip i0)) s = spFlip a := by
        ext b
        · simp only [s, spMul, spPure, spFlip, Equiv.swap_inv, mul_one, Bool.false_xor,
            Bool.xor_false]
          by_cases hba : b = a
          · subst hba; simp
          · have hne : Equiv.swap a i0 b ≠ i0 := by
              intro heq
              have := congrArg (Equiv.swap a i0) heq
              simp [Equiv.swap_apply_right] at this
              exact hba this
            simp [hba, hne]
        · simp [s, spMul, spPure, spFlip]
      have hs2 : χ s * χ s = 1 := by
        rw [← hmul]
        have hss : spMul s s = spOne N := by ext b <;> simp [s, spMul, spPure, spOne]
        rw [hss, h1]
      calc χ (spFlip a) = χ (spMul (spMul s (spFlip i0)) s) := by rw [hconj]
        _ = (χ s * χ s) * χ (spFlip i0) := by rw [hmul, hmul]; ring
        _ = χ (spFlip i0) := by rw [hs2, one_mul]
    -- Step 3: Pure-permutation restriction χ ∘ spPure is a 1D character of S_N
    have hsw_sq : χ (spSwap i0 i1) * χ (spSwap i0 i1) = 1 := by
      rw [← hmul]
      have hsq : spMul (spSwap i0 i1) (spSwap i0 i1) = spOne N := by
        ext b <;> simp [spMul, spSwap, spPure, spOne]
      rw [hsq, h1]
    have hsw_pm : χ (spSwap i0 i1) = 1 ∨ χ (spSwap i0 i1) = -1 := by
      have h0 : (χ (spSwap i0 i1) - 1) * (χ (spSwap i0 i1) + 1) = 0 := by linear_combination hsw_sq
      rcases mul_eq_zero.mp h0 with h | h
      · left; linear_combination h
      · right; linear_combination h
    have hsw_all : ∀ a b : Fin N, a ≠ b → χ (spSwap a b) = χ (spSwap i0 i1) := by
      intro a b hab
      obtain ⟨τ, hτ⟩ := isConj_iff.mp (Equiv.Perm.isConj_swap hab h01)
      have hconj : spMul (spMul (spPure τ) (spSwap a b)) (spInv (spPure τ)) = spSwap i0 i1 := by
        apply SignedPerm.ext
        · funext x; simp [spMul, spPure, spSwap, spInv]
        · exact hτ
      have hτinv : χ (spPure τ) * χ (spInv (spPure τ)) = 1 := by
        rw [← hmul, spMul_inv, h1]
      calc χ (spSwap a b) = (χ (spPure τ) * χ (spInv (spPure τ))) * χ (spSwap a b) := by
              rw [hτinv, one_mul]
        _ = χ (spMul (spMul (spPure τ) (spSwap a b)) (spInv (spPure τ))) := by
              rw [hmul, hmul]; ring
        _ = χ (spSwap i0 i1) := by rw [hconj]
    -- Choose (b_flip, b_swap)
    let b_flip : Bool := decide (χ (spFlip i0) = -1)
    let b_swap : Bool := decide (χ (spSwap i0 i1) = -1)
    have hfl_val : χ (spFlip i0) = if b_flip then (-1 : ℂ) else 1 := by
      rcases hfl_pm with h | h
      · have hne : (1 : ℂ) ≠ -1 := by norm_num
        simp [b_flip, h, hne]
      · simp [b_flip, h]
    have hsw_val : χ (spSwap i0 i1) = if b_swap then (-1 : ℂ) else 1 := by
      rcases hsw_pm with h | h
      · have hne : (1 : ℂ) ≠ -1 := by norm_num
        simp [b_swap, h, hne]
      · simp [b_swap, h]
    -- Step 4: Pure permutations match signedPermChar b_flip b_swap
    have hpure : ∀ σ : Equiv.Perm (Fin N),
        χ (spPure σ) = if b_swap then permSignC σ else 1 := by
      intro σ
      induction σ using Equiv.Perm.swap_induction_on' with
      | one =>
        have hsp1 : spPure (1 : Equiv.Perm (Fin N)) = spOne N := rfl
        rw [hsp1, h1]; cases b_swap <;> simp [permSignC_one]
      | mul_swap τ a b hab ih =>
        have hfact : spPure (τ * Equiv.swap a b) = spMul (spPure τ) (spSwap a b) := by
          ext x <;> simp [spMul, spSwap, spPure]
        rw [hfact, hmul, ih, hsw_all a b hab, hsw_val]
        cases b_swap <;> simp [permSignC_mul, permSignC_swap hab]
    -- Step 5: Pure flip vector matches ∏_a boolSignC (ε a)
    have hfl_vec : ∀ (S : Finset (Fin N)),
        χ ⟨fun a => decide (a ∈ S), 1⟩ =
          if b_flip then ∏ a : Fin N, boolSignC (decide (a ∈ S)) else 1 := by
      intro S
      induction S using Finset.induction_on with
      | empty =>
        have hem : (⟨fun a : Fin N => decide (a ∈ (∅ : Finset (Fin N))), 1⟩ : SignedPerm N) =
            spOne N := by ext a <;> simp [spOne]
        rw [hem, h1]
        cases b_flip <;> simp [boolSignC]
      | @insert a₀ T ha₀ ih =>
        have hstep : (⟨fun a : Fin N => decide (a ∈ insert a₀ T), 1⟩ : SignedPerm N) =
            spMul (spFlip a₀) ⟨fun a => decide (a ∈ T), 1⟩ := by
          ext a
          · simp only [spMul, spFlip, inv_one, Equiv.Perm.coe_one, id_eq]
            by_cases ha : a = a₀
            · subst ha; simp [ha₀]
            · simp [ha]
          · simp [spMul, spFlip]
        rw [hstep, hmul, hfl_all a₀, hfl_val, ih]
        have hprod_step : (∏ a : Fin N, boolSignC (decide (a ∈ insert a₀ T))) =
            (-1 : ℂ) * (∏ a : Fin N, boolSignC (decide (a ∈ T))) := by
          have h1s : (∏ a : Fin N, boolSignC (decide (a ∈ insert a₀ T))) =
              boolSignC (decide (a₀ ∈ insert a₀ T)) *
                ∏ a ∈ Finset.univ.erase a₀, boolSignC (decide (a ∈ insert a₀ T)) :=
            (Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ a₀)).symm
          have h2s : (∏ a : Fin N, boolSignC (decide (a ∈ T))) =
              boolSignC (decide (a₀ ∈ T)) *
                ∏ a ∈ Finset.univ.erase a₀, boolSignC (decide (a ∈ T)) :=
            (Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ a₀)).symm
          rw [h1s, h2s]
          have hrest : (∏ a ∈ Finset.univ.erase a₀, boolSignC (decide (a ∈ insert a₀ T))) =
              ∏ a ∈ Finset.univ.erase a₀, boolSignC (decide (a ∈ T)) := by
            refine Finset.prod_congr rfl fun a ha => ?_
            have hne : a ≠ a₀ := (Finset.mem_erase.mp ha).1
            simp [hne]
          rw [hrest]
          simp [boolSignC, ha₀]
        cases b_flip
        · simp
        · simp only [↓reduceIte]; rw [hprod_step]
    -- Step 6: Factor any g = (ε, σ) = (ε, 1) * (false, σ)
    refine ⟨b_flip, b_swap, fun g => ?_⟩
    let S : Finset (Fin N) := Finset.univ.filter (fun a => g.flips a = true)
    have hS : ∀ a : Fin N, decide (a ∈ S) = g.flips a := by
      intro a; simp [S]
    have hg_fact : g = spMul ⟨fun a => decide (a ∈ S), 1⟩ (spPure g.perm) := by
      ext a
      · simp [spMul, spPure, hS]
      · simp [spMul, spPure]
    conv_lhs => rw [hg_fact]
    rw [hmul, hfl_vec S, hpure g.perm]
    unfold signedPermChar
    simp_rw [hS]
  refine ⟨fun b₁ b₂ => ⟨signedPermChar_one b₁ b₂, signedPermChar_mul b₁ b₂⟩, hdist, hclass, ?_, ?_⟩
  · intro χ h1 hmul hfr
    obtain ⟨b₁, b₂, hχ⟩ := hclass χ h1 hmul
    have hfl := hχ (spFlip i0)
    have hsw := hχ (spSwap i0 i1)
    rw [hflip_eval] at hfl
    rw [hswap_eval] at hsw
    have heq_b : b₁ = b₂ := by
      cases b₁ <;> cases b₂
      · rfl
      · exfalso; rw [hfr, hsw] at hfl; norm_num at hfl
      · exfalso; rw [hfr, hsw] at hfl; norm_num at hfl
      · rfl
    subst heq_b
    cases b₁
    · left; exact hχ
    · right; exact hχ
  · intro χ h1 hmul hfr hneg
    obtain ⟨b₁, b₂, hχ⟩ := hclass χ h1 hmul
    have hfl := hχ (spFlip i0)
    have hsw := hχ (spSwap i0 i1)
    rw [hflip_eval] at hfl
    rw [hswap_eval] at hsw
    have hb1 : b₁ = true := by
      cases b₁
      · exfalso; rw [hneg] at hfl; norm_num at hfl
      · rfl
    have hb2 : b₂ = true := by
      cases b₂
      · exfalso; rw [← hfr, hneg] at hsw; norm_num at hsw
      · rfl
    subst hb1; subst hb2
    exact hχ

/-- `χ_FR`-twisted (alternating / Karlin–McGregor) `N`-particle OS transfer matrix
`T_FR = P_alt * Z_N * P_alt` built from single-particle OS kernel `osKernel lam f`. -/
def frTwistedOSTransfer (N : ℕ) {Ω κ : Type*} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
    (lam : κ → ℝ) (f : κ → Ω → ℂ) : Matrix (Config N Ω) (Config N Ω) ℂ :=
  antisymProj N Ω * osKernelN N lam f * antisymProj N Ω

/-- Standard first-`N` orthonormal basis frame `X₀ ∈ St(N, M)` (`N ≤ M`). -/
def stdStiefelFrame (M N : ℕ) : Matrix (Fin M) (Fin N) ℂ :=
  Matrix.of fun i a => if i.1 = a.1 then 1 else 0

/-- **Exact OS Reflection Positivity, Karlin–McGregor Determinant, Pauli Exclusion &
Degeneracy-Sharp Ground-State Law of the `χ_FR`-Twisted Transfer Operator `T_FR`:**
For any single-particle OS kernel `K = osKernel lam f` (`lam ≥ 0`):
1. **Exact OS Gram Factorization & PSD:** `T_FR = (A_N * P_alt)ᴴ * (A_N * P_alt)` is PSD, AND
   every symmetric-weight interacting sandwich `Dᴴ * T_FR * D` (`D = diagonal w`) is PSD;
2. **Exact Karlin–McGregor / Slater Determinant Entry Formula:**
   `T_FR x y = (N!)⁻¹ * det [K (x a) (y b)]`;
3. **Exact Pauli Vanishing on Coincident Tuples:** if `∃ a ≠ b, x a = x b` (or `y a = y b`),
   `T_FR x y = 0`;
4. **Exact Top Eigenvalue & Degeneracy-Sharp Bosonic Separation:** for a diagonal single-particle
   kernel `K = diag(μ_0, ..., μ_{M-1})` with `Antitone μ` and `μ ≥ 0`:
   - If `M < N`, `T_FR = 0`;
   - If `N ≤ M`, `stdStiefelFrame M N` is Stiefel-orthonormal (`X₀ᴴ X₀ = 1`),
     `T_FR *ᵥ slaterDet X₀ = (∏ a, μ a) • slaterDet X₀`, EVERY state `ψ` obeys the exact Rayleigh
     upper bound `(dotProduct (star ψ) (T_FR *ᵥ ψ)).re ≤ (∏ a, μ a) * (dotProduct (star ψ) ψ).re`,
     and whenever `μ 0 > 0` (with `μ > 0`), `∏ a, μ a < (μ 0)^N ↔ ∃ a : Fin N, μ ⟨a.1, _⟩ < μ 0`! -/
theorem fr_twisted_os_transfer_and_pauli_ground_state_law :
    (∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
      (lam : κ → ℝ), (∀ α, 0 ≤ lam α) → ∀ (f : κ → Ω → ℂ),
      let A_N := osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
        (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p))
      frTwistedOSTransfer N lam f = (A_N * antisymProj N Ω)ᴴ * (A_N * antisymProj N Ω) ∧
      (frTwistedOSTransfer N lam f).PosSemidef ∧
      (∀ w : Config N Ω → ℂ,
        ((Matrix.diagonal w)ᴴ * frTwistedOSTransfer N lam f * Matrix.diagonal w).PosSemidef)) ∧
    (∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
      (lam : κ → ℝ) (f : κ → Ω → ℂ) (x y : Config N Ω),
      frTwistedOSTransfer N lam f x y =
        ((N.factorial : ℝ) : ℂ)⁻¹ * (Matrix.of fun a b : Fin N => osKernel lam f (x a) (y b)).det) ∧
    (∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
      (lam : κ → ℝ) (f : κ → Ω → ℂ) (x y : Config N Ω),
      ((∃ a b : Fin N, a ≠ b ∧ x a = x b) ∨ (∃ a b : Fin N, a ≠ b ∧ y a = y b)) →
      frTwistedOSTransfer N lam f x y = 0) ∧
    (∀ (M N : ℕ) (μ : Fin M → ℝ),
      let eDiag : Fin M → Fin M → ℂ := fun k j => if j = k then 1 else 0
      (M < N → frTwistedOSTransfer N μ eDiag = 0) ∧
      (∀ (hNM : N ≤ M), (∀ k, 0 ≤ μ k) → Antitone μ →
        let X₀ := stdStiefelFrame M N
        let lamTop : ℝ := ∏ a : Fin N, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩
        X₀ᴴ * X₀ = 1 ∧
        frTwistedOSTransfer N μ eDiag *ᵥ slaterDet X₀ = (lamTop : ℂ) • slaterDet X₀ ∧
        (∀ ψ : Wave N (Fin M),
          (dotProduct (star ψ) (frTwistedOSTransfer N μ eDiag *ᵥ ψ)).re ≤
            lamTop * (dotProduct (star ψ) ψ).re) ∧
        (∀ (hM0 : 0 < M), (∀ k, 0 < μ k) →
          (lamTop < (μ ⟨0, hM0⟩) ^ N ↔
            ∃ a : Fin N, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ < μ ⟨0, hM0⟩)))) := by
  -- Part 1: Gram factorization & PosSemidef
  have hgram : ∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
      (lam : κ → ℝ), (∀ α, 0 ≤ lam α) → ∀ (f : κ → Ω → ℂ),
      let A_N := osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
        (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p))
      frTwistedOSTransfer N lam f = (A_N * antisymProj N Ω)ᴴ * (A_N * antisymProj N Ω) ∧
      (frTwistedOSTransfer N lam f).PosSemidef ∧
      (∀ w : Config N Ω → ℂ,
        ((Matrix.diagonal w)ᴴ * frTwistedOSTransfer N lam f * Matrix.diagonal w).PosSemidef) := by
    intro N Ω κ _ _ _ lam hlam f
    dsimp only
    have hprod_nn : ∀ α : Fin N → κ, 0 ≤ ∏ p : Fin N, lam (α p) :=
      fun α => Finset.prod_nonneg fun p _ => hlam (α p)
    have hA : (osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
        (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p)))ᴴ *
        osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
          (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p)) = osKernelN N lam f :=
      osFeatureMat_conjTranspose_mul _ hprod_nn _
    have hPherm : (antisymProj N Ω)ᴴ = antisymProj N Ω := sectorProj_properties.1 true
    have hfact : frTwistedOSTransfer N lam f =
        (osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
          (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p)) * antisymProj N Ω)ᴴ *
        (osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
          (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p)) * antisymProj N Ω) := by
      unfold frTwistedOSTransfer
      rw [Matrix.conjTranspose_mul, hPherm]
      calc antisymProj N Ω * osKernelN N lam f * antisymProj N Ω
          = antisymProj N Ω * ((osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
              (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p)))ᴴ *
              osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
              (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p))) * antisymProj N Ω := by
            rw [hA]
        _ = _ := by simp only [Matrix.mul_assoc]
    have hpsd : (frTwistedOSTransfer N lam f).PosSemidef := by
      rw [hfact]
      exact Matrix.posSemidef_conjTranspose_mul_self _
    refine ⟨hfact, hpsd, fun w => hpsd.conjTranspose_mul_mul_same (Matrix.diagonal w)⟩
  -- Part 2: Karlin-McGregor determinant entry formula
  have hdet : ∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
      (lam : κ → ℝ) (f : κ → Ω → ℂ) (x y : Config N Ω),
      frTwistedOSTransfer N lam f x y =
        ((N.factorial : ℝ) : ℂ)⁻¹ *
          (Matrix.of fun a b : Fin N => osKernel lam f (x a) (y b)).det := by
    intro N Ω κ _ _ _ lam f x y
    have hcomm : antisymProj N Ω * osKernelN N lam f = osKernelN N lam f * antisymProj N Ω :=
      sectorProj_properties.2.2.2.1 true (osKernelN N lam f) (permMat_comm_osKernelN N lam f)
    have hidem : antisymProj N Ω * antisymProj N Ω = antisymProj N Ω :=
      sectorProj_properties.2.1 true
    have hsimp : frTwistedOSTransfer N lam f = antisymProj N Ω * osKernelN N lam f := by
      unfold frTwistedOSTransfer
      rw [hcomm, Matrix.mul_assoc, hidem, ← hcomm]
    rw [hsimp]
    unfold antisymProj sectorProj
    simp only [↓reduceIte, Matrix.smul_mul, Finset.sum_mul, Matrix.smul_apply, Matrix.sum_apply,
      smul_eq_mul]
    congr 1
    rw [Matrix.det_apply']
    refine Finset.sum_congr rfl fun σ _ => ?_
    have hperm_mul : (permMat N Ω σ * osKernelN N lam f) x y =
        osKernelN N lam f (fun a => x (σ a)) y := by
      simp only [Matrix.mul_apply, permMat, Matrix.of_apply, ite_mul, one_mul, zero_mul,
        Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
    rw [hperm_mul, osKernelN_apply_eq_prod]
    have hsign : (Equiv.Perm.sign σ : ℂ) = permSignC σ := rfl
    rw [hsign]
    congr 1
  -- Part 3: Pauli vanishing on coincident tuples
  have hpauli : ∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
      (lam : κ → ℝ) (f : κ → Ω → ℂ) (x y : Config N Ω),
      ((∃ a b : Fin N, a ≠ b ∧ x a = x b) ∨ (∃ a b : Fin N, a ≠ b ∧ y a = y b)) →
      frTwistedOSTransfer N lam f x y = 0 := by
    intro N Ω κ _ _ _ lam f x y hdup
    rw [hdet N lam f x y]
    suffices h0 : (Matrix.of fun a b : Fin N => osKernel lam f (x a) (y b)).det = 0 by
      rw [h0, mul_zero]
    rcases hdup with ⟨a, b, hab, hx⟩ | ⟨a, b, hab, hy⟩
    · exact Matrix.det_zero_of_row_eq hab (funext fun c => by simp [hx])
    · exact Matrix.det_zero_of_column_eq hab (fun c => by simp [hy])
  -- Part 4: Diagonal spectrum, top eigenvalue & degeneracy-sharp Bosonic separation
  have hdiag : ∀ (M N : ℕ) (μ : Fin M → ℝ),
      let eDiag : Fin M → Fin M → ℂ := fun k j => if j = k then 1 else 0
      (M < N → frTwistedOSTransfer N μ eDiag = 0) ∧
      (∀ (hNM : N ≤ M), (∀ k, 0 ≤ μ k) → Antitone μ →
        let X₀ := stdStiefelFrame M N
        let lamTop : ℝ := ∏ a : Fin N, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩
        X₀ᴴ * X₀ = 1 ∧
        frTwistedOSTransfer N μ eDiag *ᵥ slaterDet X₀ = (lamTop : ℂ) • slaterDet X₀ ∧
        (∀ ψ : Wave N (Fin M),
          (dotProduct (star ψ) (frTwistedOSTransfer N μ eDiag *ᵥ ψ)).re ≤
            lamTop * (dotProduct (star ψ) ψ).re) ∧
        (∀ (hM0 : 0 < M), (∀ k, 0 < μ k) →
          (lamTop < (μ ⟨0, hM0⟩) ^ N ↔
            ∃ a : Fin N, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ < μ ⟨0, hM0⟩))) := by
    intro M N μ eDiag
    have hK_diag : ∀ i j : Fin M, osKernel μ eDiag i j = if i = j then (μ i : ℂ) else 0 := by
      intro i j
      unfold osKernel
      simp only [Matrix.of_apply, eDiag]
      by_cases hij : i = j
      · subst hij
        rw [if_pos rfl, Finset.sum_eq_single i]
        · simp
        · intro k _ hki; simp [Ne.symm hki]
        · intro h; exact absurd (Finset.mem_univ i) h
      · rw [if_neg hij]
        refine Finset.sum_eq_zero fun k _ => ?_
        by_cases hki : i = k
        · subst hki; simp [Ne.symm hij]
        · simp [hki]
    have hKN_diag : ∀ x y : Config N (Fin M),
        osKernelN N μ eDiag x y = if x = y then ∏ a : Fin N, (μ (x a) : ℂ) else 0 := by
      intro x y
      rw [osKernelN_apply_eq_prod]
      by_cases hxy : x = y
      · subst hxy
        rw [if_pos rfl]
        refine Finset.prod_congr rfl fun a _ => by rw [hK_diag, if_pos rfl]
      · rw [if_neg hxy]
        have hex : ∃ a : Fin N, x a ≠ y a := by
          by_contra hall; push Not at hall; exact hxy (funext hall)
        obtain ⟨a₀, ha₀⟩ := hex
        exact Finset.prod_eq_zero (Finset.mem_univ a₀) (by rw [hK_diag, if_neg ha₀])
    constructor
    · -- M < N ⇒ T_FR = 0 by pigeonhole
      intro hMN
      ext x y
      have hnotinj : ¬ Function.Injective x := by
        intro hinj
        have hle := Fintype.card_le_of_injective x hinj
        simp [Fintype.card_fin] at hle
        omega
      unfold Function.Injective at hnotinj
      push Not at hnotinj
      obtain ⟨a, b, hxe, hab⟩ := hnotinj
      exact hpauli N μ eDiag x y (Or.inl ⟨a, b, hab, hxe⟩)
    · -- N ≤ M
      intro hNM hμ_nn hμ_anti X₀ lamTop
      have hX0_orth : X₀ᴴ * X₀ = 1 := by
        ext a b
        simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, X₀, stdStiefelFrame,
          Matrix.of_apply, Matrix.one_apply]
        let ia : Fin M := ⟨a.1, lt_of_lt_of_le a.2 hNM⟩
        rw [Finset.sum_eq_single ia]
        · by_cases hab : a = b
          · subst hab; simp [ia]
          · have hne : a.1 ≠ b.1 := fun h => hab (Fin.ext h)
            simp [ia, hne, hab]
        · intro k _ hka
          have hne : k.1 ≠ a.1 := fun h => hka (Fin.ext h)
          simp [hne]
        · intro h; exact absurd (Finset.mem_univ ia) h
      -- For any injective tuple x : Fin N → Fin M, ∏ a, μ (x a) ≤ lamTop
      have hprod_le : ∀ x : Config N (Fin M), Function.Injective x →
          (∏ a : Fin N, μ (x a)) ≤ lamTop := by
        intro x hxin
        -- Sort the N distinct values of x in Fin M in strictly increasing order via Finset.orderEmbOfFin
        let S : Finset (Fin M) := Finset.univ.image x
        have hScard : S.card = N := by
          rw [Finset.card_image_of_injective _ hxin, Finset.card_univ, Fintype.card_fin]
        let e : Fin N ↪o Fin M := S.orderEmbOfFin hScard
        have hle_emb : ∀ a : Fin N, (⟨a.1, lt_of_lt_of_le a.2 hNM⟩ : Fin M) ≤ e a := by
          have hval : ∀ (k : ℕ) (hk : k < N), k ≤ (e ⟨k, hk⟩).1 := by
            intro k
            induction k with
            | zero => intro _; exact Nat.zero_le _
            | succ k ih =>
              intro hk
              have hk' : k < N := Nat.lt_of_succ_lt hk
              have hlt : (e ⟨k, hk'⟩).1 < (e ⟨k + 1, hk⟩).1 :=
                e.strictMono (show (⟨k, hk'⟩ : Fin N) < ⟨k + 1, hk⟩ from Nat.lt_succ_self k)
              have := ih hk'
              omega
          intro a
          exact hval a.1 a.2
        have hprod_S : ∏ a : Fin N, μ (x a) = ∏ a : Fin N, μ (e a) := by
          have h1 : ∏ a : Fin N, μ (x a) = ∏ m ∈ S, μ m :=
            (Finset.prod_image (fun a _ b _ h => hxin h)).symm
          have h2 : ∏ a : Fin N, μ (e a) = ∏ m ∈ S, μ m := by
            rw [← Finset.prod_image (fun a _ b _ h => e.injective h)]
            congr 1
            ext m
            simp only [Finset.mem_image, Finset.mem_univ, true_and]
            constructor
            · rintro ⟨a, rfl⟩; exact Finset.orderEmbOfFin_mem S hScard a
            · intro hm
              have hrange := Finset.range_orderEmbOfFin S hScard
              have hm' : m ∈ Set.range e := by rw [hrange]; exact hm
              exact hm'
          rw [h1, h2]
        rw [hprod_S]
        exact Finset.prod_le_prod (fun a _ => hμ_nn (e a)) (fun a _ => hμ_anti (hle_emb a))
      -- Eigenvalue equation for slaterDet X₀
      have heig : frTwistedOSTransfer N μ eDiag *ᵥ slaterDet X₀ = (lamTop : ℂ) • slaterDet X₀ := by
        have hcomm : antisymProj N (Fin M) * osKernelN N μ eDiag =
            osKernelN N μ eDiag * antisymProj N (Fin M) :=
          sectorProj_properties.2.2.2.1 true _ (permMat_comm_osKernelN N μ eDiag)
        have hidem : antisymProj N (Fin M) * antisymProj N (Fin M) = antisymProj N (Fin M) :=
          sectorProj_properties.2.1 true
        -- First show P_alt *ᵥ slaterDet X₀ = slaterDet X₀
        have hPsl : antisymProj N (Fin M) *ᵥ slaterDet X₀ = slaterDet X₀ :=
          (slaterDet_antisym_pauli_and_unitary_cov X₀).2.1
        -- Next show osKernelN *ᵥ slaterDet X₀ = lamTop • slaterDet X₀
        have hKNsl : osKernelN N μ eDiag *ᵥ slaterDet X₀ = (lamTop : ℂ) • slaterDet X₀ := by
          ext x
          simp only [Matrix.mulVec, dotProduct, hKN_diag, ite_mul, zero_mul, Finset.sum_ite_eq,
            Finset.mem_univ, ↓reduceIte, Pi.smul_apply, smul_eq_mul]
          by_cases hrange : ∀ a : Fin N, (x a).1 < N
          · by_cases hxin : Function.Injective x
            · -- x is a bijection Fin N → {0..N-1}, so ∏ a, μ (x a) = lamTop
              let τ : Fin N → Fin N := fun a => ⟨(x a).1, hrange a⟩
              have hτinj : Function.Injective τ := by
                intro a b hab
                have hval : (x a).1 = (x b).1 := by simpa [τ] using congrArg Fin.val hab
                exact hxin (Fin.ext hval)
              let eτ : Equiv.Perm (Fin N) := Equiv.ofBijective τ (Finite.injective_iff_bijective.mp hτinj)
              have hprod_eq : (∏ a : Fin N, (μ (x a) : ℂ)) = (lamTop : ℂ) := by
                dsimp [lamTop]
                rw [Complex.ofReal_prod]
                refine Fintype.prod_equiv eτ _ _ fun a => ?_
                have hval : (⟨(eτ a).1, lt_of_lt_of_le (eτ a).2 hNM⟩ : Fin M) = x a := by
                  apply Fin.ext; rfl
                rw [hval]
              rw [hprod_eq]
            · -- duplicate entries ⇒ slaterDet X₀ x = 0
              unfold Function.Injective at hxin; push Not at hxin
              obtain ⟨a, b, hxe, hab⟩ := hxin
              have h0 : slaterDet X₀ x = 0 := by
                unfold slaterDet
                have hdet0 : (X₀.submatrix x id).det = 0 :=
                  Matrix.det_zero_of_row_eq hab (funext fun c => by simp [Matrix.submatrix_apply, hxe])
                rw [hdet0, mul_zero]
              rw [h0, mul_zero, mul_zero]
          · -- some x a₀ has (x a₀).1 ≥ N ⇒ row a₀ of submatrix is all 0 ⇒ slaterDet X₀ x = 0
            push Not at hrange
            obtain ⟨a₀, ha₀⟩ := hrange
            have h0 : slaterDet X₀ x = 0 := by
              unfold slaterDet
              suffices hdet0 : (X₀.submatrix x id).det = 0 by
                rw [hdet0, mul_zero]
              refine Matrix.det_eq_zero_of_row_eq_zero a₀ fun b => ?_
              simp only [Matrix.submatrix_apply, id_eq, X₀, stdStiefelFrame, Matrix.of_apply]
              have hne : (x a₀).1 ≠ b.1 := by omega
              simp [hne]
            rw [h0, mul_zero, mul_zero]
        unfold frTwistedOSTransfer
        rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, hPsl, hKNsl, Matrix.mulVec_smul, hPsl]
      -- Rayleigh upper bound for arbitrary ψ
      have hray : ∀ ψ : Wave N (Fin M),
          (dotProduct (star ψ) (frTwistedOSTransfer N μ eDiag *ᵥ ψ)).re ≤
            lamTop * (dotProduct (star ψ) ψ).re := by
        intro ψ
        set φ : Wave N (Fin M) := antisymProj N (Fin M) *ᵥ ψ
        have hPherm : (antisymProj N (Fin M))ᴴ = antisymProj N (Fin M) := sectorProj_properties.1 true
        have hidem : antisymProj N (Fin M) * antisymProj N (Fin M) = antisymProj N (Fin M) :=
          sectorProj_properties.2.1 true
        -- Step A: ⟨ψ, T_FR ψ⟩ = ⟨φ, osKernelN φ⟩
        have hlhs : dotProduct (star ψ) (frTwistedOSTransfer N μ eDiag *ᵥ ψ) =
            dotProduct (star φ) (osKernelN N μ eDiag *ᵥ φ) := by
          unfold frTwistedOSTransfer
          rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec]
          change dotProduct (star ψ) (antisymProj N (Fin M) *ᵥ (osKernelN N μ eDiag *ᵥ φ)) = _
          rw [Matrix.dotProduct_mulVec]
          congr 1
          ext x
          simp only [Matrix.vecMul, dotProduct, Pi.star_apply, φ, Matrix.mulVec]
          rw [star_sum]
          refine Finset.sum_congr rfl fun y _ => ?_
          have hsym : star (antisymProj N (Fin M) x y) = antisymProj N (Fin M) y x := by
            have := congrFun (congrFun hPherm y) x
            simpa [Matrix.conjTranspose_apply] using this
          rw [star_mul, hsym, mul_comm]
        -- Step B: φ vanishes on non-injective tuples (antisymmetry of P_alt *ᵥ ψ)
        have hφ_zero : ∀ x : Config N (Fin M), ¬ Function.Injective x → φ x = 0 := by
          intro x hni
          unfold Function.Injective at hni; push Not at hni
          obtain ⟨a, b, hxe, hab⟩ := hni
          let s : Equiv.Perm (Fin N) := Equiv.swap a b
          have hP_swap : permMat N (Fin M) s * antisymProj N (Fin M) = -antisymProj N (Fin M) := by
            unfold antisymProj sectorProj
            simp only [↓reduceIte, Matrix.mul_smul, Finset.mul_sum, permMat_mul]
            rw [← smul_neg]
            congr 1
            rw [← Finset.sum_neg_distrib]
            refine Fintype.sum_equiv (Equiv.mulLeft s) _ _ fun σ => ?_
            simp only [Equiv.coe_mulLeft, permSignC_mul]
            have hs_sgn : permSignC s = -1 := permSignC_swap hab
            rw [hs_sgn, neg_one_mul, neg_smul, neg_neg]
          have hneg : (permMat N (Fin M) s *ᵥ φ) x = -φ x := by
            dsimp [φ]
            rw [Matrix.mulVec_mulVec, hP_swap, Matrix.neg_mulVec, Pi.neg_apply]
          have hsame : (permMat N (Fin M) s *ᵥ φ) x = φ x := by
            rw [permMat_mulVec]
            congr 1
            funext p
            by_cases hpa : p = a
            · subst hpa; simp [s, hxe]
            · by_cases hpb : p = b
              · subst hpb; simp [s, hxe]
              · simp [s, Equiv.swap_apply_of_ne_of_ne hpa hpb]
          have h2 : (2 : ℂ) * φ x = 0 := by linear_combination hneg - hsame
          exact (mul_eq_zero.mp h2).resolve_left (by norm_num)
        -- Step C: ⟨φ, osKernelN φ⟩.re ≤ lamTop * ⟨φ, φ⟩.re
        have hstepC : (dotProduct (star φ) (osKernelN N μ eDiag *ᵥ φ)).re ≤
            lamTop * (dotProduct (star φ) φ).re := by
          have hre_lhs : (dotProduct (star φ) (osKernelN N μ eDiag *ᵥ φ)).re =
              ∑ x : Config N (Fin M), (∏ a : Fin N, μ (x a)) * Complex.normSq (φ x) := by
            simp only [dotProduct, Matrix.mulVec, hKN_diag, ite_mul, zero_mul, Finset.sum_ite_eq,
              Finset.mem_univ, ↓reduceIte, Complex.re_sum, Pi.star_apply]
            refine Finset.sum_congr rfl fun x _ => ?_
            rw [← Complex.ofReal_prod]
            calc (star (φ x) * (((∏ a : Fin N, μ (x a) : ℝ) : ℂ) * φ x)).re
                = (((∏ a : Fin N, μ (x a) : ℝ) : ℂ) * (star (φ x) * φ x)).re := by
                    congr 1; ring
              _ = (∏ a : Fin N, μ (x a)) * Complex.normSq (φ x) := by
                    rw [Complex.star_def, mul_comm ((starRingEnd ℂ) (φ x)) (φ x),
                      Complex.mul_conj, ← Complex.ofReal_mul, Complex.ofReal_re]
          have hre_norm : (dotProduct (star φ) φ).re = ∑ x : Config N (Fin M), Complex.normSq (φ x) := by
            simp only [dotProduct, Complex.re_sum, Pi.star_apply, Complex.star_def]
            refine Finset.sum_congr rfl fun x _ => ?_
            rw [mul_comm, Complex.mul_conj, Complex.ofReal_re]
          rw [hre_lhs, hre_norm, Finset.mul_sum]
          refine Finset.sum_le_sum fun x _ => ?_
          by_cases hxin : Function.Injective x
          · exact mul_le_mul_of_nonneg_right (hprod_le x hxin) (Complex.normSq_nonneg _)
          · rw [hφ_zero x hxin, map_zero, mul_zero, mul_zero]
        -- Step D: ⟨φ, φ⟩.re ≤ ⟨ψ, ψ⟩.re (orthogonal projection contraction)
        have hproj_norm : (dotProduct (star φ) φ).re ≤ (dotProduct (star ψ) ψ).re := by
          have hdiff : (dotProduct (star (ψ - φ)) (ψ - φ)).re =
              (dotProduct (star ψ) ψ).re - (dotProduct (star φ) φ).re := by
            have horth : dotProduct (star φ) (ψ - φ) = 0 := by
              have h1 : dotProduct (star φ) ψ = dotProduct (star φ) φ := by
                have hPφ : antisymProj N (Fin M) *ᵥ φ = φ := by
                  dsimp [φ]; rw [Matrix.mulVec_mulVec, hidem]
                calc dotProduct (star φ) ψ
                    = dotProduct (star (antisymProj N (Fin M) *ᵥ φ)) ψ := by rw [hPφ]
                  _ = dotProduct (star φ) (antisymProj N (Fin M) *ᵥ ψ) := by
                      rw [Matrix.dotProduct_mulVec]
                      congr 1; ext y
                      simp only [Matrix.vecMul, dotProduct, Pi.star_apply, Matrix.mulVec]
                      rw [star_sum]
                      refine Finset.sum_congr rfl fun z _ => ?_
                      have hsym : star (antisymProj N (Fin M) y z) = antisymProj N (Fin M) z y := by
                        have := congrFun (congrFun hPherm z) y
                        simpa [Matrix.conjTranspose_apply] using this
                      rw [star_mul, hsym, mul_comm]
                  _ = dotProduct (star φ) φ := rfl
              simp only [dotProduct, Pi.sub_apply, mul_sub, Finset.sum_sub_distrib]
              exact sub_eq_zero.mpr h1
            have horth2 : dotProduct (star (ψ - φ)) φ = 0 := by
              have hconj : star (dotProduct (star φ) (ψ - φ)) = dotProduct (star (ψ - φ)) φ := by
                simp only [dotProduct, star_sum, star_mul, Pi.star_apply, star_star]
              rw [← hconj, horth, star_zero]
            have hexp : dotProduct (star (ψ - φ)) (ψ - φ) =
                dotProduct (star ψ) ψ - dotProduct (star φ) φ := by
              have hstar : star (ψ - φ) = star ψ - star φ := by ext x; simp
              rw [hstar, sub_dotProduct, dotProduct_sub, dotProduct_sub]
              have hsub1 : dotProduct (star φ) ψ - dotProduct (star φ) φ = 0 := by
                simpa [dotProduct_sub] using horth
              have hsub2 : dotProduct (star ψ) φ - dotProduct (star φ) φ = 0 := by
                simpa [sub_dotProduct, hstar] using horth2
              linear_combination -hsub2 - hsub1
            rw [hexp, Complex.sub_re]
          have hnn : 0 ≤ (dotProduct (star (ψ - φ)) (ψ - φ)).re := by
            simp only [dotProduct, Complex.re_sum, Pi.star_apply, Complex.star_def]
            exact Finset.sum_nonneg fun x _ => by
              rw [mul_comm, Complex.mul_conj, Complex.ofReal_re]
              exact Complex.normSq_nonneg _
          linarith
        have hlamTop_nn : 0 ≤ lamTop := Finset.prod_nonneg fun a _ => hμ_nn _
        rw [hlhs]
        exact le_trans hstepC (mul_le_mul_of_nonneg_left hproj_norm hlamTop_nn)
      -- Degeneracy-sharp Bosonic separation
      have hsep : ∀ (hM0 : 0 < M), (∀ k, 0 < μ k) →
          (lamTop < (μ ⟨0, hM0⟩) ^ N ↔
            ∃ a : Fin N, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ < μ ⟨0, hM0⟩) := by
        intro hM0 hμ_pos
        have hpow : (μ ⟨0, hM0⟩) ^ N = ∏ _a : Fin N, μ ⟨0, hM0⟩ := by
          simp
        rw [hpow]
        constructor
        · intro hlt
          by_contra hall
          push Not at hall
          have hge : ∏ _a : Fin N, μ ⟨0, hM0⟩ ≤ lamTop :=
            Finset.prod_le_prod (fun _ _ => (hμ_pos _).le) (fun a _ => hall a)
          linarith
        · rintro ⟨a₀, ha₀⟩
          dsimp [lamTop]
          rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ a₀),
              ← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ a₀)]
          have hrest : ∏ a ∈ Finset.univ.erase a₀, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ ≤
              ∏ _a ∈ Finset.univ.erase a₀, μ ⟨0, hM0⟩ :=
            Finset.prod_le_prod (fun a _ => (hμ_pos _).le)
              (fun a _ => hμ_anti (show (⟨0, hM0⟩ : Fin M) ≤ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ from Nat.zero_le a.1))
          have hrest_pos : 0 < ∏ a ∈ Finset.univ.erase a₀, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ :=
            Finset.prod_pos fun a _ => hμ_pos _
          calc μ ⟨a₀.1, lt_of_lt_of_le a₀.2 hNM⟩ * ∏ a ∈ Finset.univ.erase a₀, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩
              < μ ⟨0, hM0⟩ * ∏ a ∈ Finset.univ.erase a₀, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ :=
                mul_lt_mul_of_pos_right ha₀ hrest_pos
            _ ≤ μ ⟨0, hM0⟩ * ∏ _a ∈ Finset.univ.erase a₀, μ ⟨0, hM0⟩ :=
                mul_le_mul_of_nonneg_left hrest (hμ_pos _).le
      exact ⟨hX0_orth, heig, hray, hsep⟩
  exact ⟨hgram, hdet, hpauli, hdiag⟩

/-- **HEADLINE PART 1 (`.mathematics`) — FINKELSTEIN–RUBINSTEIN `ℤ₂` SPIN-STATISTICS,
FRAMED 2-SKYRMION EXCHANGE + POSITIVE CONTROL, BASED `S³` NULL-HOMOTOPY, `Γ_N` 4-CHARACTER
CLASSIFICATION & OS-POSITIVE ALTERNATING SLATER / KARLIN–MCGREGOR TRANSFER OPERATOR:**
consolidates all five Part 1 theorems into one registered headline declaration. -/
theorem fr_spin_statistics_framed_exchange_and_os_alternating_transfer_law :
    ((qK * qI * qK⁻¹ * qI⁻¹ = qNegOne) ∧
      (qNegOne ≠ 1) ∧
      (quatToSO3 qNegOne = 1) ∧
      (quatToSO3 qK * quatToSO3 qI = quatToSO3 qI * quatToSO3 qK) ∧
      (∀ (H : Subgroup (unitary ℍ)), qI ∈ H → qK ∈ H →
        ∀ (hNeg : qNegOne ∈ H) (χ : H →* ℂˣ), χ ⟨qNegOne, hNeg⟩ = 1)) ∧
    (∀ d : ℝ,
      let x1_0 : Fin 3 → ℝ := ![0, d, 0]
      let x2_0 : Fin 3 → ℝ := ![0, -d, 0]
      let q1_0 : unitary ℍ := 1
      let q2_0 : unitary ℍ := qI
      let pathA := fun t : ℝ =>
        (framedAction (quatExpJ (-(Real.pi * t))) (quatExpK (Real.pi * t)) x1_0 q1_0,
         framedAction (quatExpJ (-(Real.pi * t))) (quatExpK (Real.pi * t)) x2_0 q2_0)
      let pathB := fun t : ℝ =>
        (framedAction 1 (quatExpI (Real.pi * t)) x1_0 q1_0,
         framedAction 1 (quatExpI (Real.pi * t)) x2_0 q2_0)
      (d ≠ 0 → x1_0 ≠ x2_0) ∧
      Continuous pathA ∧
      Continuous pathB ∧
      (pathA 0 = ((x1_0, q1_0), (x2_0, q2_0))) ∧
      ((pathA 1).1.1 = x2_0 ∧ (pathA 1).2.1 = x1_0 ∧
       (pathA 1).1.2 = q2_0 ∧ (pathA 1).2.2 = q1_0) ∧
      (∀ t : ℝ,
        let relQ := ((pathA t).1.2⁻¹ * (pathA t).2.2).1
        let sep := fun μ : Fin 3 => (pathA t).1.1 μ - (pathA t).2.1 μ
        relQ.re = 0 ∧ relQ.imI * sep 0 + relQ.imJ * sep 1 + relQ.imK * sep 2 = 0) ∧
      (pathB 0 = ((x1_0, q1_0), (x2_0, q2_0))) ∧
      ((pathB 1).1.1 = x2_0 ∧ (pathB 1).2.1 = x1_0 ∧
       (pathB 1).1.2 = qNegOne * q2_0 ∧ (pathB 1).2.2 = q1_0) ∧
      frChar (spSwap (0 : Fin 2) 1) = -1 ∧
      frChar (spMul (spFlip (0 : Fin 2)) (spSwap (0 : Fin 2) 1)) = 1) ∧
    (Continuous spin4piHomotopy ∧
      (∀ t : ℝ, spin4piHomotopy (0, t) = spinZQuat (4 * Real.pi * t)) ∧
      (∀ t : ℝ, spin4piHomotopy (1, t) = 1) ∧
      (∀ s : ℝ, spin4piHomotopy (s, 0) = 1) ∧
      (∀ s : ℝ, spin4piHomotopy (s, 1) = 1) ∧
      ((spinZQuat (2 * Real.pi)).1 = -1 ∧ (spinZQuat (2 * Real.pi)).1 ≠ 1)) ∧
    (∀ {N : ℕ} (hN : 2 ≤ N),
      let i0 : Fin N := ⟨0, by omega⟩
      let i1 : Fin N := ⟨1, by omega⟩
      (∀ b₁ b₂ b₁' b₂',
        (∀ g : SignedPerm N, signedPermChar b₁ b₂ g = signedPermChar b₁' b₂' g) →
        b₁ = b₁' ∧ b₂ = b₂') ∧
      (∀ χ : SignedPerm N → ℂ, χ (spOne N) = 1 →
        (∀ g h, χ (spMul g h) = χ g * χ h) →
        ∃ b_flip b_swap : Bool, ∀ g : SignedPerm N, χ g = signedPermChar b_flip b_swap g) ∧
      (∀ χ : SignedPerm N → ℂ, χ (spOne N) = 1 →
        (∀ g h, χ (spMul g h) = χ g * χ h) →
        χ (spFlip i0) = χ (spSwap i0 i1) →
        (∀ g, χ g = signedPermChar false false g) ∨ (∀ g, χ g = frChar g)) ∧
      (∀ χ : SignedPerm N → ℂ, χ (spOne N) = 1 →
        (∀ g h, χ (spMul g h) = χ g * χ h) →
        χ (spFlip i0) = χ (spSwap i0 i1) →
        χ (spFlip i0) = -1 →
        ∀ g : SignedPerm N, χ g = frChar g)) ∧
    ((∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
        (lam : κ → ℝ), (∀ α, 0 ≤ lam α) → ∀ (f : κ → Ω → ℂ),
        let A_N := osFeatureMat (fun α : Fin N → κ => ∏ p : Fin N, lam (α p))
          (fun α (x : Config N Ω) => ∏ p : Fin N, f (α p) (x p))
        frTwistedOSTransfer N lam f = (A_N * antisymProj N Ω)ᴴ * (A_N * antisymProj N Ω) ∧
        (frTwistedOSTransfer N lam f).PosSemidef ∧
        (∀ w : Config N Ω → ℂ,
          ((Matrix.diagonal w)ᴴ * frTwistedOSTransfer N lam f * Matrix.diagonal w).PosSemidef)) ∧
      (∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
        (lam : κ → ℝ) (f : κ → Ω → ℂ) (x y : Config N Ω),
        frTwistedOSTransfer N lam f x y =
          ((N.factorial : ℝ) : ℂ)⁻¹ *
            (Matrix.of fun a b : Fin N => osKernel lam f (x a) (y b)).det) ∧
      (∀ (N : ℕ) {Ω κ : Type} [Fintype Ω] [DecidableEq Ω] [Fintype κ]
        (lam : κ → ℝ) (f : κ → Ω → ℂ) (x y : Config N Ω),
        ((∃ a b : Fin N, a ≠ b ∧ x a = x b) ∨ (∃ a b : Fin N, a ≠ b ∧ y a = y b)) →
        frTwistedOSTransfer N lam f x y = 0) ∧
      (∀ (M N : ℕ) (μ : Fin M → ℝ),
        let eDiag : Fin M → Fin M → ℂ := fun k j => if j = k then 1 else 0
        (M < N → frTwistedOSTransfer N μ eDiag = 0) ∧
        (∀ (hNM : N ≤ M), (∀ k, 0 ≤ μ k) → Antitone μ →
          let X₀ := stdStiefelFrame M N
          let lamTop : ℝ := ∏ a : Fin N, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩
          X₀ᴴ * X₀ = 1 ∧
          frTwistedOSTransfer N μ eDiag *ᵥ slaterDet X₀ = (lamTop : ℂ) • slaterDet X₀ ∧
          (∀ ψ : Wave N (Fin M),
            (dotProduct (star ψ) (frTwistedOSTransfer N μ eDiag *ᵥ ψ)).re ≤
              lamTop * (dotProduct (star ψ) ψ).re) ∧
          (∀ (hM0 : 0 < M), (∀ k, 0 < μ k) →
            (lamTop < (μ ⟨0, hM0⟩) ^ N ↔
              ∃ a : Fin N, μ ⟨a.1, lt_of_lt_of_le a.2 hNM⟩ < μ ⟨0, hM0⟩))))) := by
  have hholA : frChar (spSwap (0 : Fin 2) 1) = -1 := by
    have h01 : (0 : Fin 2) ≠ 1 := by decide
    simp [frChar, signedPermChar, spSwap, spPure, boolSignC, permSignC_swap h01]
  have hholB : frChar (spMul (spFlip (0 : Fin 2)) (spSwap (0 : Fin 2) 1)) = 1 := by
    have hfl : frChar (spFlip (0 : Fin 2)) = -1 := by
      simp [frChar, signedPermChar, spFlip, boolSignC, permSignC_one]
    rw [frChar, signedPermChar_mul true true]
    change frChar (spFlip (0 : Fin 2)) * frChar (spSwap (0 : Fin 2) 1) = 1
    rw [hfl, hholA]; norm_num
  refine ⟨q8_commutator_and_scalar_char_no_go,
    fun d => let h := framed_two_skyrmion_exchange_and_positive_control d
      ⟨h.1, h.2.1, h.2.2.1, h.2.2.2.1, h.2.2.2.2.1, h.2.2.2.2.2.1, h.2.2.2.2.2.2.1,
       h.2.2.2.2.2.2.2, hholA, hholB⟩,
    spinZQuat_4pi_based_null_homotopy,
    fun hN => let h := signedPerm_four_char_classification_and_fr_reduction hN
      ⟨h.2.1, h.2.2.1, h.2.2.2.1, h.2.2.2.2⟩,
    fr_twisted_os_transfer_and_pauli_ground_state_law⟩

end FRSpinStatisticsAndOSTransfer

/-! ##########################################################################################
    PART 2 — FIXED-DISPLACEMENT KOGUT–SUSSKIND DUAL LIVING ELECTROSTATICS & COMPLETE
    DESTRUCTION OF NO-GO WALL #2
    ########################################################################################## -/

section FixedDisplacementKogutSusskindElectrostatics

/-- Vacuum-subtracted living coupling restoration cost `g_vac r K := Φ_⊕(r, K) - K - e_vac r ≥ 0`. -/
def g_vac (r K : ℝ) : ℝ := bondFreeEnergy r 1 K - e_vac r

/-- Fixed-displacement Kogut–Susskind living bond free energy
`ψ_KS(r, s, K) := (K_vac r)² s / K + g_vac r K` for `K > 0, s ≥ 0`. -/
def ksBondFreeEnergy (r s K : ℝ) : ℝ :=
  (K_vac r) ^ 2 * s / K + g_vac r K

/-- Stationary derivative `∂_K ψ_KS = Φ'_⊕(r, K) - 1 - (K_vac r)² s / K²`. -/
def ksStatFunc (r s K : ℝ) : ℝ :=
  phiPlusSlope r K - 1 - (K_vac r) ^ 2 * s / K ^ 2

private lemma R_plus_strictMonoOn_Ioi : StrictMonoOn R_plus (Ioi 0) := by
  refine strictMonoOn_of_deriv_pos (convex_Ioi 0) R_plus_continuousOn_Ioi ?_
  intro K hK
  have hKpos : 0 < K := by simpa [interior_Ioi] using hK
  have hd := R_plus_deriv_and_curvature_bounds hKpos
  rw [hd.1.deriv]
  exact hd.2.1

/-- Sharp two-sided slope bracket on `[K_vac r, ∞)`: `2 K / r < Φ'_⊕(r, K) ≤ K / K_vac r`. -/
lemma phiPlusSlope_sandwich_ge_Kvac {r K : ℝ} (hr : 4 < r) (hK : K_vac r ≤ K) :
    2 * K / r < phiPlusSlope r K ∧ phiPlusSlope r K ≤ K / K_vac r := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hKpos : 0 < K := lt_of_lt_of_le hk hK
  have hgt : 2 * K / r < phiPlusSlope r K := phiPlusSlope_gt_linear hr0 hKpos
  have hslope_k : phiPlusSlope r (K_vac r) = 1 :=
    (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.1
  have hRk_pos : 0 < R_plus (K_vac r) := (R_plus_bounds hk).1
  have hRK_pos : 0 < R_plus K := (R_plus_bounds hKpos).1
  have hRmono : R_plus (K_vac r) ≤ R_plus K :=
    R_plus_strictMonoOn_Ioi.monotoneOn hk hKpos hK
  have h2r : 2 / r = R_plus (K_vac r) / K_vac r := by
    rw [phiPlusSlope_pos_eq r hk] at hslope_k
    have h1 : 2 * K_vac r = r * R_plus (K_vac r) := by
      have hne : r * R_plus (K_vac r) ≠ 0 := (mul_pos hr0 hRk_pos).ne'
      exact (div_eq_one_iff_eq hne).mp hslope_k
    field_simp [hr0.ne', hk.ne']
    linarith
  have hle : phiPlusSlope r K ≤ K / K_vac r := by
    rw [phiPlusSlope_pos_eq r hKpos]
    have heq : 2 * K / (r * R_plus K) = (K / K_vac r) * (R_plus (K_vac r) / R_plus K) := by
      have h1 : 2 * K_vac r = r * R_plus (K_vac r) := by
        have hne : r * R_plus (K_vac r) ≠ 0 := (mul_pos hr0 hRk_pos).ne'
        rw [phiPlusSlope_pos_eq r hk] at hslope_k
        exact (div_eq_one_iff_eq hne).mp hslope_k
      field_simp [hr0.ne', hk.ne', hRK_pos.ne']
      linarith
    rw [heq]
    have hrat : R_plus (K_vac r) / R_plus K ≤ 1 := (div_le_one hRK_pos).mpr hRmono
    nlinarith [div_pos hKpos hk]
  exact ⟨hgt, hle⟩

lemma g_vac_nonneg {r K : ℝ} (hr : 4 < r) (hK : 0 ≤ K) : 0 ≤ g_vac r K := by
  have hr0 : 0 < r := by linarith
  have h := (E_clr_le_bondFreeEnergy hr0 0 hK).1
  simpa [g_vac, E_clr, e_vac, K_vac] using h

lemma g_vac_Kvac (r : ℝ) : g_vac r (K_vac r) = 0 := by
  simp [g_vac, e_vac, K_vac]

lemma g_vac_pos_of_ne {r K : ℝ} (hr : 4 < r) (hK : 0 ≤ K) (hne : K ≠ K_vac r) :
    0 < g_vac r K := by
  have hr0 : 0 < r := by linarith
  have h1 : 4 / r < (1 : ℝ) := by rw [div_lt_one hr0]; exact hr
  have hlt := (K_eq_spec hr0 h1).2.2.2.2.1 K hK hne
  unfold g_vac e_vac K_vac
  linarith

lemma g_vac_upper_quad {r K : ℝ} (hr : 4 < r) (hK : K_vac r ≤ K) :
    g_vac r K ≤ (K - K_vac r) ^ 2 / (2 * K_vac r) := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hK0 : 0 ≤ K := le_trans hk.le hK
  have hsub : g_vac r K = ∫ t in K_vac r..K, (phiPlusSlope r t - 1) := by
    unfold g_vac e_vac bondFreeEnergy
    have hphi := phiPlus_sub hr0 hk.le hK0
    have h1 : ∫ t in K_vac r..K, (phiPlusSlope r t - 1) =
        (∫ t in K_vac r..K, phiPlusSlope r t) - ∫ _t in K_vac r..K, (1 : ℝ) := by
      refine intervalIntegral.integral_sub ?_ intervalIntegrable_const
      exact (phiPlusSlope_continuousOn hr0).mono
        (fun x hx => le_trans hk.le (by rw [Set.uIcc_of_le hK] at hx; exact hx.1))
        |>.intervalIntegrable
    rw [h1, ← hphi, intervalIntegral.integral_const, smul_eq_mul, mul_one]
    ring
  rw [hsub]
  have hrhs : (K - K_vac r) ^ 2 / (2 * K_vac r) = ∫ t in K_vac r..K, (t / K_vac r - 1) := by
    have hF : ∀ t ∈ Set.uIcc (K_vac r) K,
        HasDerivAt (fun x => (x - K_vac r) ^ 2 / (2 * K_vac r)) (t / K_vac r - 1) t := by
      intro t _
      have hd1 : HasDerivAt (fun x => (x - K_vac r) ^ 2) (2 * (t - K_vac r)) t := by
        have h := ((hasDerivAt_id' t).sub_const (K_vac r)).pow 2
        convert h using 1; ring
      have hd2 := hd1.div_const (2 * K_vac r)
      convert hd2 using 1
      field_simp [hk.ne']
    have hint : IntervalIntegrable (fun t => t / K_vac r - 1) MeasureTheory.volume (K_vac r) K :=
      ((continuous_id.div_const (K_vac r)).sub continuous_const).intervalIntegrable _ _
    rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hF hint]
    simp
  rw [hrhs]
  refine intervalIntegral.integral_mono_on hK ?_ ?_ ?_
  · exact ((phiPlusSlope_continuousOn hr0).mono
      (fun x hx => le_trans hk.le (by rw [Set.uIcc_of_le hK] at hx; exact hx.1))
      |>.sub continuousOn_const).intervalIntegrable
  · exact ((continuous_id.div_const (K_vac r)).sub continuous_const).intervalIntegrable _ _
  · intro t ht
    linarith [(phiPlusSlope_sandwich_ge_Kvac hr ht.1).2]

/-- Existence and uniqueness of the fixed-displacement equilibrium `K_ks(r, s) ≥ K_vac r` for
every `r > 4` and `s ≥ 0`. -/
theorem ks_equil_existsUnique {r s : ℝ} (hr : 4 < r) (hs : 0 ≤ s) :
    ∃! K : ℝ, 0 < K ∧ ksStatFunc r s K = 0 := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hslope_k : phiPlusSlope r (K_vac r) = 1 :=
    (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.1
  have hstrict : StrictMonoOn (ksStatFunc r s) (Ioi 0) := by
    intro a ha b hb hab
    have ha0 : 0 < a := mem_Ioi.mp ha
    have hb0 : 0 < b := mem_Ioi.mp hb
    have h1 : phiPlusSlope r a < phiPlusSlope r b :=
      phiPlusSlope_strictMonoOn hr0 ha0.le hb0.le hab
    have h2 : (K_vac r) ^ 2 * s / b ^ 2 ≤ (K_vac r) ^ 2 * s / a ^ 2 := by
      have ha2 : 0 < a ^ 2 := sq_pos_of_pos ha0
      have hab2 : a ^ 2 < b ^ 2 := sq_lt_sq' (by linarith) hab
      exact div_le_div_of_nonneg_left (by positivity) ha2 hab2.le
    unfold ksStatFunc; linarith
  rcases hs.eq_or_lt with rfl | hs_pos
  · refine ⟨K_vac r, ⟨hk, by simp [ksStatFunc, hslope_k]⟩, ?_⟩
    intro K ⟨hKpos, hstat⟩
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have hlt' := hstrict hKpos hk hlt; simp [ksStatFunc, hslope_k] at hlt' hstat; linarith
    · have hgt' := hstrict hk hKpos hgt; simp [ksStatFunc, hslope_k] at hgt' hstat; linarith
  · set K_hi : ℝ := (r / 2) * (1 + s ^ (1 / 3 : ℝ))
    have hs13 : 0 < s ^ (1 / 3 : ℝ) := Real.rpow_pos_of_pos hs_pos _
    have hk_lt_r2 : K_vac r < r / 2 := by
      have h := (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.2.1
      simpa [K_vac] using h
    have hKhi_gt : K_vac r < K_hi := by
      dsimp [K_hi]; nlinarith
    have hlo_neg : ksStatFunc r s (K_vac r) < 0 := by
      unfold ksStatFunc
      rw [hslope_k]
      have hdiv : (K_vac r) ^ 2 * s / (K_vac r) ^ 2 = s := by
        field_simp [hk.ne']
      linarith
    have hhi_pos : 0 < ksStatFunc r s K_hi := by
      have hKhi_pos : 0 < K_hi := lt_trans hk hKhi_gt
      have hgt : 2 * K_hi / r < phiPlusSlope r K_hi := phiPlusSlope_gt_linear hr0 hKhi_pos
      have h2K : 2 * K_hi / r = 1 + s ^ (1 / 3 : ℝ) := by
        dsimp [K_hi]; field_simp [hr0.ne']
      have hsq_bound : (K_vac r) ^ 2 * s / K_hi ^ 2 < s ^ (1 / 3 : ℝ) := by
        have hrat : K_vac r / K_hi < 1 / s ^ (1 / 3 : ℝ) := by
          rw [div_lt_div_iff₀ hKhi_pos hs13, one_mul]
          dsimp [K_hi]
          nlinarith
        have hrat_sq : (K_vac r / K_hi) ^ 2 < (1 / s ^ (1 / 3 : ℝ)) ^ 2 :=
          sq_lt_sq' (by linarith [div_pos hk hKhi_pos, div_pos one_pos hs13]) hrat
        have hpow : (s ^ (1 / 3 : ℝ)) ^ 2 * s ^ (1 / 3 : ℝ) = s := by
          have h1 : (s ^ (1 / 3 : ℝ)) ^ 2 * s ^ (1 / 3 : ℝ) = (s ^ (1 / 3 : ℝ)) ^ (3 : ℕ) := by
            ring
          rw [h1, ← Real.rpow_natCast, ← Real.rpow_mul hs_pos.le]
          norm_num
        have hlhs : (K_vac r) ^ 2 * s / K_hi ^ 2 = (K_vac r / K_hi) ^ 2 * s := by
          rw [div_pow]; ring
        rw [hlhs]
        calc (K_vac r / K_hi) ^ 2 * s
            < (1 / s ^ (1 / 3 : ℝ)) ^ 2 * s := mul_lt_mul_of_pos_right hrat_sq hs_pos
          _ = s ^ (1 / 3 : ℝ) := by
              have hne : s ^ (1 / 3 : ℝ) ≠ 0 := hs13.ne'
              field_simp [hne]; linarith
      unfold ksStatFunc; linarith
    have hcont : ContinuousOn (ksStatFunc r s) (Icc (K_vac r) K_hi) := by
      unfold ksStatFunc
      refine ((phiPlusSlope_continuousOn hr0).mono (fun x hx => le_trans hk.le hx.1)).sub
        continuousOn_const |>.sub ?_
      refine continuousOn_const.div (continuousOn_pow 2) fun x hx => ?_
      exact (sq_pos_of_pos (lt_of_lt_of_le hk hx.1)).ne'
    have h0mem : (0 : ℝ) ∈ Icc (ksStatFunc r s (K_vac r)) (ksStatFunc r s K_hi) :=
      ⟨hlo_neg.le, hhi_pos.le⟩
    obtain ⟨K₀, hK₀mem, hK₀eq⟩ := intermediate_value_Icc hKhi_gt.le hcont h0mem
    have hK₀pos : 0 < K₀ := lt_of_lt_of_le hk hK₀mem.1
    refine ⟨K₀, ⟨hK₀pos, hK₀eq⟩, ?_⟩
    intro K ⟨hKpos, hstat⟩
    by_contra hne
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · have := hstrict hKpos hK₀pos hlt; linarith
    · have := hstrict hK₀pos hKpos hgt; linarith

/-- Fixed-displacement living equilibrium coupling `K_ks r s ≥ K_vac r` (`r > 4, s ≥ 0`). -/
def K_ks (r s : ℝ) : ℝ :=
  if h : 4 < r ∧ 0 ≤ s then
    Classical.choose (ks_equil_existsUnique h.1 h.2).exists
  else K_vac r

/-- Fixed-displacement Kogut–Susskind equilibrium living energy envelope
`F_ks r s := ksBondFreeEnergy r s (K_ks r s)`. -/
def F_ks (r s : ℝ) : ℝ := ksBondFreeEnergy r s (K_ks r s)

/-- Fixed-displacement dielectric softening excess `G_ks r s := K_vac r * s - F_ks r s ≥ 0`. -/
def ksSofteningExcess (r s : ℝ) : ℝ := K_vac r * s - F_ks r s

/-- Reduced flux-density energy `h_ks r uStar x := uStar * F_ks r (2π x² / (uStar K_vac r))`. -/
def h_ks (r uStar x : ℝ) : ℝ :=
  uStar * F_ks r (2 * Real.pi * x ^ 2 / (uStar * K_vac r))

/-- Graph fixed-displacement Kogut–Susskind living electric energy
`E_KS(r, a, u_*, f, K) = ∑_e [2π K_vac(r) f_e² / (a K_e) + a³ u_* g_vac(r, K_e)]`. -/
def ksGraphEnergy {E : Type*} [Fintype E] (r a uStar : ℝ) (f K : E → ℝ) : ℝ :=
  ∑ e : E, (2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e) + a ^ 3 * uStar * g_vac r (K e))

/-- Living `CliffordCLR` generalized driving drift for fixed-displacement electrostatics:
`K̇_e = η [(1 + (K_vac r)² s / K²) R_⊕(K) - 2 K / r]`. -/
def ksClrDrift (η r s K : ℝ) : ℝ :=
  η * ((1 + (K_vac r) ^ 2 * s / K ^ 2) * R_plus K - 2 * K / r)

lemma ksBondFreeEnergy_eq_edge {r a uStar f_e K_e : ℝ} (ha : 0 < a) (hu : 0 < uStar)
    (hk : 0 < K_vac r) :
    a ^ 3 * uStar * ksBondFreeEnergy r (edgeStrain a uStar (K_vac r) f_e) K_e =
      2 * Real.pi * K_vac r * f_e ^ 2 / (a * K_e) + a ^ 3 * uStar * g_vac r K_e := by
  unfold ksBondFreeEnergy edgeStrain
  have ha' : a ≠ 0 := ha.ne'
  have hu' : uStar ≠ 0 := hu.ne'
  have hk' : K_vac r ≠ 0 := hk.ne'
  by_cases hK : K_e = 0
  · subst hK; simp
  · field_simp [ha', hu', hk', hK]

/-- **Core Specification & Two-Sided Analytic Sandwich of `K_ks` and `F_ks`:**
for every `r > 4` and `s ≥ 0`:
1. `K_ks r s > 0`, `ksStatFunc r s (K_ks r s) = 0`, `K_ks r 0 = K_vac r`, `K_vac r ≤ K_ks r s`
   (strictly `<` for `s > 0`), and `K_ks r s` is the unique global minimizer of
   `K ↦ ksBondFreeEnergy r s K` on `(0, ∞)`;
2. Exact two-sided analytic sandwich (zero Bessel asymptotics!):
   - `K_vac r * max 1 (s ^ (1 / 3 : ℝ)) ≤ K_ks r s ≤ (r / 2) * (1 + s ^ (1 / 3 : ℝ))`,
   - `(2 * (K_vac r) ^ 2 / r) * (s / (1 + s ^ (1 / 3 : ℝ))) ≤ F_ks r s ≤ min (K_vac r * s) ((3 / 2) * K_vac r * s ^ (2 / 3 : ℝ))`;
3. `K_ks r` is strictly increasing on `[0, ∞)`. -/
theorem K_ks_and_F_ks_spec_and_sandwich {r : ℝ} (hr : 4 < r) :
    (∀ s : ℝ, 0 ≤ s →
      0 < K_ks r s ∧
      ksStatFunc r s (K_ks r s) = 0 ∧
      K_vac r ≤ K_ks r s ∧
      (0 < s → K_vac r < K_ks r s) ∧
      (∀ K : ℝ, 0 < K → K ≠ K_ks r s → F_ks r s < ksBondFreeEnergy r s K) ∧
      K_vac r * max 1 (s ^ (1 / 3 : ℝ)) ≤ K_ks r s ∧
      K_ks r s ≤ (r / 2) * (1 + s ^ (1 / 3 : ℝ)) ∧
      (2 * (K_vac r) ^ 2 / r) * (s / (1 + s ^ (1 / 3 : ℝ))) ≤ F_ks r s ∧
      F_ks r s ≤ K_vac r * s ∧
      F_ks r s ≤ (3 / 2 : ℝ) * K_vac r * s ^ (2 / 3 : ℝ)) ∧
    K_ks r 0 = K_vac r ∧
    F_ks r 0 = 0 ∧
    StrictMonoOn (K_ks r) (Ici 0) := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hslope_k : phiPlusSlope r (K_vac r) = 1 :=
    (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.1
  have hspec0 : ∀ s : ℝ, 0 ≤ s → 0 < K_ks r s ∧ ksStatFunc r s (K_ks r s) = 0 := by
    intro s hs
    unfold K_ks
    rw [dif_pos ⟨hr, hs⟩]
    exact Classical.choose_spec (ks_equil_existsUnique hr hs).exists
  have huniq : ∀ s K : ℝ, 0 ≤ s → 0 < K → ksStatFunc r s K = 0 → K = K_ks r s := by
    intro s K hs hK hst
    exact (ks_equil_existsUnique hr hs).unique ⟨hK, hst⟩ (hspec0 s hs)
  have hK0 : K_ks r 0 = K_vac r :=
    (huniq 0 (K_vac r) le_rfl hk (by simp [ksStatFunc, hslope_k])).symm
  have hF0 : F_ks r 0 = 0 := by
    unfold F_ks ksBondFreeEnergy; rw [hK0, g_vac_Kvac]; simp
  have hK_ge : ∀ s : ℝ, 0 ≤ s → K_vac r ≤ K_ks r s := by
    intro s hs
    obtain ⟨hKpos, hst⟩ := hspec0 s hs
    by_contra hlt; push Not at hlt
    have hsl : phiPlusSlope r (K_ks r s) < 1 := by
      rw [← hslope_k]
      exact phiPlusSlope_strictMonoOn hr0 hKpos.le hk.le hlt
    have hnn : 0 ≤ (K_vac r) ^ 2 * s / (K_ks r s) ^ 2 := by positivity
    unfold ksStatFunc at hst; linarith
  have hK_gt : ∀ s : ℝ, 0 < s → K_vac r < K_ks r s := by
    intro s hs
    obtain ⟨hKpos, hst⟩ := hspec0 s hs.le
    rcases (hK_ge s hs.le).eq_or_lt with heq | hlt
    · exfalso
      rw [← heq] at hst
      unfold ksStatFunc at hst
      rw [hslope_k] at hst
      have hpos : 0 < (K_vac r) ^ 2 * s / (K_vac r) ^ 2 := by positivity
      linarith
    · exact hlt
  have hstrict_min : ∀ s K : ℝ, 0 ≤ s → 0 < K → K ≠ K_ks r s →
      F_ks r s < ksBondFreeEnergy r s K := by
    intro s K hs hK hne
    obtain ⟨hKstar_pos, hst⟩ := hspec0 s hs
    -- Exact derivative of ψ_KS(r, s, ·) on (0, ∞) is ksStatFunc r s
    have hderiv : ∀ x : ℝ, 0 < x →
        HasDerivAt (ksBondFreeEnergy r s) (ksStatFunc r s x) x := by
      intro x hx
      have h1 : HasDerivAt (fun y => (K_vac r) ^ 2 * s / y) (-((K_vac r) ^ 2 * s / x ^ 2)) x := by
        have hdiv := (hasDerivAt_const x ((K_vac r) ^ 2 * s)).div (hasDerivAt_id' x) hx.ne'
        convert hdiv using 1; ring
      have h2 : HasDerivAt (g_vac r) (phiPlusSlope r x - 1) x := by
        unfold g_vac bondFreeEnergy
        have hp := phiPlus_hasDerivAt hr0 hx
        have hl := (hasDerivAt_id' x).const_mul (1 : ℝ)
        simpa using (hp.sub hl).sub_const (e_vac r)
      have hsum := h1.add h2
      convert hsum using 1
      unfold ksStatFunc; ring
    have hst_mono : StrictMonoOn (ksStatFunc r s) (Ioi 0) := by
      intro a ha b hb hab
      have ha0 : 0 < a := mem_Ioi.mp ha
      have hb0 : 0 < b := mem_Ioi.mp hb
      have h1 := phiPlusSlope_strictMonoOn hr0 ha0.le hb0.le hab
      have h2 : (K_vac r) ^ 2 * s / b ^ 2 ≤ (K_vac r) ^ 2 * s / a ^ 2 :=
        div_le_div_of_nonneg_left (by positivity) (sq_pos_of_pos ha0)
          (sq_lt_sq' (by linarith) hab).le
      unfold ksStatFunc; linarith
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · -- On [K, K_ks], derivative is strictly negative on (K, K_ks), so MVT gives F_ks < ψ(K)
      obtain ⟨c, hc, hmvt⟩ := exists_hasDerivAt_eq_slope (ksBondFreeEnergy r s) (ksStatFunc r s) hlt
        (fun x hx => (hderiv x (lt_of_lt_of_le hK hx.1)).continuousAt.continuousWithinAt)
        (fun x hx => hderiv x (lt_trans hK hx.1))
      have hc_neg : ksStatFunc r s c < 0 := by
        rw [← hst]; exact hst_mono (lt_trans hK hc.1) hKstar_pos hc.2
      have hdiff : F_ks r s - ksBondFreeEnergy r s K = ksStatFunc r s c * (K_ks r s - K) := by
        unfold F_ks
        have hne' : K_ks r s - K ≠ 0 := by linarith
        field_simp [hne'] at hmvt
        linarith
      nlinarith
    · obtain ⟨c, hc, hmvt⟩ := exists_hasDerivAt_eq_slope (ksBondFreeEnergy r s) (ksStatFunc r s) hgt
        (fun x hx => (hderiv x (lt_of_lt_of_le hKstar_pos hx.1)).continuousAt.continuousWithinAt)
        (fun x hx => hderiv x (lt_trans hKstar_pos hx.1))
      have hc_pos : 0 < ksStatFunc r s c := by
        rw [← hst]; exact hst_mono hKstar_pos (lt_trans hKstar_pos hc.1) hc.1
      have hdiff : ksBondFreeEnergy r s K - F_ks r s = ksStatFunc r s c * (K - K_ks r s) := by
        unfold F_ks
        have hne' : K - K_ks r s ≠ 0 := by linarith
        field_simp [hne'] at hmvt
        linarith
      nlinarith
  have hK_lo : ∀ s : ℝ, 0 ≤ s → K_vac r * max 1 (s ^ (1 / 3 : ℝ)) ≤ K_ks r s := by
    intro s hs
    rw [mul_max_of_nonneg _ _ hk.le, mul_one]
    refine max_le (hK_ge s hs) ?_
    by_cases hs1 : s ≤ 1
    · have hs13 : s ^ (1 / 3 : ℝ) ≤ 1 := Real.rpow_le_one hs hs1 (by norm_num)
      calc K_vac r * s ^ (1 / 3 : ℝ) ≤ K_vac r * 1 := mul_le_mul_of_nonneg_left hs13 hk.le
        _ = K_vac r := mul_one _
        _ ≤ K_ks r s := hK_ge s hs
    · push Not at hs1
      have hs_pos : 0 < s := by linarith
      have hs13 : 1 < s ^ (1 / 3 : ℝ) := Real.one_lt_rpow hs1 (by norm_num)
      set K_lo := K_vac r * s ^ (1 / 3 : ℝ)
      have hKlo_ge : K_vac r ≤ K_lo := by dsimp [K_lo]; nlinarith
      have hKlo_pos : 0 < K_lo := lt_of_lt_of_le hk hKlo_ge
      have hpow : (s ^ (1 / 3 : ℝ)) ^ 2 * s ^ (1 / 3 : ℝ) = s := by
        have h1 : (s ^ (1 / 3 : ℝ)) ^ 2 * s ^ (1 / 3 : ℝ) = (s ^ (1 / 3 : ℝ)) ^ (3 : ℕ) := by ring
        rw [h1, ← Real.rpow_natCast, ← Real.rpow_mul hs_pos.le]; norm_num
      have hstat_lo : ksStatFunc r s K_lo < 0 := by
        have hup := (phiPlusSlope_sandwich_ge_Kvac hr hKlo_ge).2
        have hKlo_div : K_lo / K_vac r = s ^ (1 / 3 : ℝ) := by
          dsimp [K_lo]; field_simp [hk.ne']
        have hterm : (K_vac r) ^ 2 * s / K_lo ^ 2 = s ^ (1 / 3 : ℝ) := by
          dsimp [K_lo]
          have hne : s ^ (1 / 3 : ℝ) ≠ 0 := by linarith
          field_simp [hk.ne', hne]; linarith
        unfold ksStatFunc; linarith
      obtain ⟨hKstar_pos, hst⟩ := hspec0 s hs
      by_contra hlt; push Not at hlt
      have hst_mono : ksStatFunc r s (K_ks r s) < ksStatFunc r s K_lo := by
        have h1 := phiPlusSlope_strictMonoOn hr0 hKstar_pos.le hKlo_pos.le hlt
        have h2 : (K_vac r) ^ 2 * s / K_lo ^ 2 ≤ (K_vac r) ^ 2 * s / (K_ks r s) ^ 2 :=
          div_le_div_of_nonneg_left (by positivity) (sq_pos_of_pos hKstar_pos)
            (sq_lt_sq' (by linarith) hlt).le
        unfold ksStatFunc; linarith
      linarith
  have hK_hi : ∀ s : ℝ, 0 ≤ s → K_ks r s ≤ (r / 2) * (1 + s ^ (1 / 3 : ℝ)) := by
    intro s hs
    have hk_lt_r2 : K_vac r < r / 2 := by
      have h := (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.2.1
      simpa [K_vac] using h
    rcases hs.eq_or_lt with rfl | hs_pos
    · rw [hK0, Real.zero_rpow (by norm_num)]; linarith
    · set K_hi := (r / 2) * (1 + s ^ (1 / 3 : ℝ))
      have hs13 : 0 < s ^ (1 / 3 : ℝ) := Real.rpow_pos_of_pos hs_pos _
      have hKhi_pos : 0 < K_hi := by dsimp [K_hi]; positivity
      have hgt : 2 * K_hi / r < phiPlusSlope r K_hi := phiPlusSlope_gt_linear hr0 hKhi_pos
      have h2K : 2 * K_hi / r = 1 + s ^ (1 / 3 : ℝ) := by
        dsimp [K_hi]; field_simp [hr0.ne']
      have hsq_bound : (K_vac r) ^ 2 * s / K_hi ^ 2 < s ^ (1 / 3 : ℝ) := by
        have hrat : K_vac r / K_hi < 1 / s ^ (1 / 3 : ℝ) := by
          rw [div_lt_div_iff₀ hKhi_pos hs13, one_mul]; dsimp [K_hi]; nlinarith
        have hrat_sq : (K_vac r / K_hi) ^ 2 < (1 / s ^ (1 / 3 : ℝ)) ^ 2 :=
          sq_lt_sq' (by linarith [div_pos hk hKhi_pos, div_pos one_pos hs13]) hrat
        have hpow : (s ^ (1 / 3 : ℝ)) ^ 2 * s ^ (1 / 3 : ℝ) = s := by
          have h1 : (s ^ (1 / 3 : ℝ)) ^ 2 * s ^ (1 / 3 : ℝ) = (s ^ (1 / 3 : ℝ)) ^ (3 : ℕ) := by ring
          rw [h1, ← Real.rpow_natCast, ← Real.rpow_mul hs_pos.le]; norm_num
        have hlhs : (K_vac r) ^ 2 * s / K_hi ^ 2 = (K_vac r / K_hi) ^ 2 * s := by
          rw [div_pow]; ring
        rw [hlhs]
        calc (K_vac r / K_hi) ^ 2 * s
            < (1 / s ^ (1 / 3 : ℝ)) ^ 2 * s := mul_lt_mul_of_pos_right hrat_sq hs_pos
          _ = s ^ (1 / 3 : ℝ) := by
              have hne : s ^ (1 / 3 : ℝ) ≠ 0 := hs13.ne'
              field_simp [hne]; linarith
      have hstat_hi : 0 < ksStatFunc r s K_hi := by unfold ksStatFunc; linarith
      obtain ⟨hKstar_pos, hst⟩ := hspec0 s hs
      by_contra hgt'; push Not at hgt'
      have hst_mono : ksStatFunc r s K_hi < ksStatFunc r s (K_ks r s) := by
        have h1 := phiPlusSlope_strictMonoOn hr0 hKhi_pos.le hKstar_pos.le hgt'
        have h2 : (K_vac r) ^ 2 * s / (K_ks r s) ^ 2 ≤ (K_vac r) ^ 2 * s / K_hi ^ 2 :=
          div_le_div_of_nonneg_left (by positivity) (sq_pos_of_pos hKhi_pos)
            (sq_lt_sq' (by linarith) hgt').le
        unfold ksStatFunc; linarith
      linarith
  have hF_bounds : ∀ s : ℝ, 0 ≤ s →
      (2 * (K_vac r) ^ 2 / r) * (s / (1 + s ^ (1 / 3 : ℝ))) ≤ F_ks r s ∧
      F_ks r s ≤ K_vac r * s ∧
      F_ks r s ≤ (3 / 2 : ℝ) * K_vac r * s ^ (2 / 3 : ℝ) := by
    intro s hs
    obtain ⟨hKstar_pos, _⟩ := hspec0 s hs
    have hlow : (2 * (K_vac r) ^ 2 / r) * (s / (1 + s ^ (1 / 3 : ℝ))) ≤ F_ks r s := by
      have hg : 0 ≤ g_vac r (K_ks r s) := g_vac_nonneg hr hKstar_pos.le
      have hKhi := hK_hi s hs
      have hden : 0 < (r / 2) * (1 + s ^ (1 / 3 : ℝ)) := by
        have : 0 ≤ s ^ (1 / 3 : ℝ) := Real.rpow_nonneg hs _
        positivity
      have hdiv : (K_vac r) ^ 2 * s / ((r / 2) * (1 + s ^ (1 / 3 : ℝ))) ≤
          (K_vac r) ^ 2 * s / K_ks r s :=
        div_le_div_of_nonneg_left (by positivity) hKstar_pos hKhi
      have hrew : (2 * (K_vac r) ^ 2 / r) * (s / (1 + s ^ (1 / 3 : ℝ))) =
          (K_vac r) ^ 2 * s / ((r / 2) * (1 + s ^ (1 / 3 : ℝ))) := by
        have h1p : 1 + s ^ (1 / 3 : ℝ) ≠ 0 := by
          have : 0 ≤ s ^ (1 / 3 : ℝ) := Real.rpow_nonneg hs _; linarith
        field_simp [hr0.ne', h1p]
      unfold F_ks ksBondFreeEnergy
      linarith
    have hup1 : F_ks r s ≤ K_vac r * s := by
      have hle : F_ks r s ≤ ksBondFreeEnergy r s (K_vac r) := by
        by_cases heq : K_vac r = K_ks r s
        · rw [heq]; rfl
        · exact (hstrict_min s (K_vac r) hs hk heq).le
      have heval : ksBondFreeEnergy r s (K_vac r) = K_vac r * s := by
        unfold ksBondFreeEnergy; rw [g_vac_Kvac, add_zero]; field_simp [hk.ne']
      linarith
    have hup2 : F_ks r s ≤ (3 / 2 : ℝ) * K_vac r * s ^ (2 / 3 : ℝ) := by
      rcases hs.eq_or_lt with rfl | hs_pos
      · rw [hF0, Real.zero_rpow (by norm_num)]; norm_num
      · set K_tr := K_vac r * (1 + s ^ (1 / 3 : ℝ))
        have hs13 : 0 < s ^ (1 / 3 : ℝ) := Real.rpow_pos_of_pos hs_pos _
        have hKtr_ge : K_vac r ≤ K_tr := by dsimp [K_tr]; nlinarith
        have hKtr_pos : 0 < K_tr := lt_of_lt_of_le hk hKtr_ge
        have hle : F_ks r s ≤ ksBondFreeEnergy r s K_tr := by
          by_cases heq : K_tr = K_ks r s
          · rw [heq]; rfl
          · exact (hstrict_min s K_tr hs hKtr_pos heq).le
        have hg_up := g_vac_upper_quad hr hKtr_ge
        have hs23 : (s ^ (1 / 3 : ℝ)) ^ 2 = s ^ (2 / 3 : ℝ) := by
          rw [← Real.rpow_natCast, ← Real.rpow_mul hs_pos.le]; norm_num
        have hg_eval : (K_tr - K_vac r) ^ 2 / (2 * K_vac r) = (1 / 2 : ℝ) * K_vac r * s ^ (2 / 3 : ℝ) := by
          dsimp [K_tr]
          have hdiff : K_vac r * (1 + s ^ (1 / 3 : ℝ)) - K_vac r = K_vac r * s ^ (1 / 3 : ℝ) := by ring
          rw [hdiff, mul_pow, hs23]
          field_simp [hk.ne']
        have hpow3 : s ^ (2 / 3 : ℝ) * s ^ (1 / 3 : ℝ) = s := by
          rw [← Real.rpow_add hs_pos]; norm_num
        have hterm1 : (K_vac r) ^ 2 * s / K_tr ≤ K_vac r * s ^ (2 / 3 : ℝ) := by
          dsimp [K_tr]
          have h1 : (K_vac r) ^ 2 * s / (K_vac r * (1 + s ^ (1 / 3 : ℝ))) =
              K_vac r * (s / (1 + s ^ (1 / 3 : ℝ))) := by field_simp [hk.ne']
          rw [h1]
          refine mul_le_mul_of_nonneg_left ?_ hk.le
          rw [div_le_iff₀ (by linarith)]
          nlinarith [Real.rpow_pos_of_pos hs_pos (2 / 3 : ℝ)]
        unfold ksBondFreeEnergy at hle
        linarith
    exact ⟨hlow, hup1, hup2⟩
  have hK_mono : StrictMonoOn (K_ks r) (Ici 0) := by
    intro s₁ hs₁ s₂ hs₂ hlt
    obtain ⟨hK1, hst1⟩ := hspec0 s₁ hs₁
    obtain ⟨hK2, hst2⟩ := hspec0 s₂ hs₂
    by_contra hge; push Not at hge
    have hphi : phiPlusSlope r (K_ks r s₂) ≤ phiPlusSlope r (K_ks r s₁) :=
      (phiPlusSlope_strictMonoOn hr0).monotoneOn hK2.le hK1.le hge
    have hdiv : (K_vac r) ^ 2 * s₁ / (K_ks r s₁) ^ 2 < (K_vac r) ^ 2 * s₂ / (K_ks r s₂) ^ 2 := by
      calc (K_vac r) ^ 2 * s₁ / (K_ks r s₁) ^ 2
          < (K_vac r) ^ 2 * s₂ / (K_ks r s₁) ^ 2 :=
            div_lt_div_of_pos_right (mul_lt_mul_of_pos_left hlt (sq_pos_of_pos hk)) (sq_pos_of_pos hK1)
        _ ≤ (K_vac r) ^ 2 * s₂ / (K_ks r s₂) ^ 2 :=
            div_le_div_of_nonneg_left (by positivity [mem_Ici.mp hs₂]) (sq_pos_of_pos hK2)
              (sq_le_sq' (by linarith) hge)
    unfold ksStatFunc at hst1 hst2; linarith
  refine ⟨fun s hs => ?_, hK0, hF0, hK_mono⟩
  obtain ⟨hKpos, hst⟩ := hspec0 s hs
  obtain ⟨hfl, hfu1, hfu2⟩ := hF_bounds s hs
  exact ⟨hKpos, hst, hK_ge s hs, hK_gt s, fun K hK hne => hstrict_min s K hs hK hne,
    hK_lo s hs, hK_hi s hs, hfl, hfu1, hfu2⟩

/-- **Exact Negative-Strain Legendre–Fenchel Dual Linking `F_ks` Directly to Module 93's `E_clr`:**
for every `r > 4`, `u_* > 0`, and displacement field `D : ℝ` (with `s_D = D² / (8π u_* K_vac r)`):
1. For EVERY `E : ℝ`, `D E / (4π) + u_* E_clr r (-(E² / (8π u_* K_vac r))) ≤ u_* F_ks r s_D`;
2. Equality holds at `E_* = K_vac r * D / K_ks r s_D`, where
   `K_eq r (1 + E_*² / (8π u_* K_vac r)) = K_ks r s_D`! -/
theorem ks_exact_negative_strain_dual {r uStar : ℝ} (hr : 4 < r) (hu : 0 < uStar) (D : ℝ) :
    let k := K_vac r
    let sD := D ^ 2 / (8 * Real.pi * uStar * k)
    let Kstar := K_ks r sD
    let Estar := k * D / Kstar
    (∀ E : ℝ,
      D * E / (4 * Real.pi) + uStar * E_clr r (-(E ^ 2 / (8 * Real.pi * uStar * k))) ≤
        uStar * F_ks r sD) ∧
    (K_eq r (1 + Estar ^ 2 / (8 * Real.pi * uStar * k)) = Kstar ∧
     D * Estar / (4 * Real.pi) + uStar * E_clr r (-(Estar ^ 2 / (8 * Real.pi * uStar * k))) =
        uStar * F_ks r sD) := by
  intro k sD Kstar Estar
  have hr0 : 0 < r := by linarith
  have hk : 0 < k := K_vac_pos hr
  have hsD : 0 ≤ sD := by dsimp [sD]; positivity [Real.pi_pos]
  have hspec := (K_ks_and_F_ks_spec_and_sandwich hr).1 sD hsD
  have hKstar : 0 < Kstar := hspec.1
  have hst : ksStatFunc r sD Kstar = 0 := hspec.2.1
  have hle : ∀ E : ℝ,
      D * E / (4 * Real.pi) + uStar * E_clr r (-(E ^ 2 / (8 * Real.pi * uStar * k))) ≤
        uStar * F_ks r sD := by
    intro E
    set sE := E ^ 2 / (8 * Real.pi * uStar * k)
    have hEclr := (E_clr_le_bondFreeEnergy hr0 (-sE) hKstar.le).1
    have hbf : bondFreeEnergy r (1 - (-sE)) Kstar - e_vac r = g_vac r Kstar - sE * Kstar := by
      unfold g_vac bondFreeEnergy; ring
    rw [hbf] at hEclr
    have h1 : D * E / (4 * Real.pi) + uStar * E_clr r (-sE) ≤
        uStar * g_vac r Kstar + (D * E / (4 * Real.pi) - uStar * sE * Kstar) := by
      nlinarith
    have hsq : uStar * (k ^ 2 * sD / Kstar) - (D * E / (4 * Real.pi) - uStar * sE * Kstar) =
        (Kstar / (8 * Real.pi * k)) * (E - Estar) ^ 2 := by
      dsimp [sD, sE, Estar]
      have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
      field_simp [hpi, hu.ne', hk.ne', hKstar.ne']
      ring
    have hsq_nn : 0 ≤ (Kstar / (8 * Real.pi * k)) * (E - Estar) ^ 2 := by
      positivity [Real.pi_pos]
    have hF : uStar * F_ks r sD = uStar * g_vac r Kstar + uStar * (k ^ 2 * sD / Kstar) := by
      unfold F_ks ksBondFreeEnergy; ring
    linarith
  have hKeq : K_eq r (1 + Estar ^ 2 / (8 * Real.pi * uStar * k)) = Kstar := by
    refine K_eq_eq_of_slope hr0 hKstar ?_
    have hrew : Estar ^ 2 / (8 * Real.pi * uStar * k) = k ^ 2 * sD / Kstar ^ 2 := by
      dsimp [Estar, sD]
      have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
      field_simp [hpi, hu.ne', hk.ne', hKstar.ne']
    rw [hrew]
    unfold ksStatFunc at hst
    linarith
  have heq : D * Estar / (4 * Real.pi) + uStar * E_clr r (-(Estar ^ 2 / (8 * Real.pi * uStar * k))) =
      uStar * F_ks r sD := by
    set sE := Estar ^ 2 / (8 * Real.pi * uStar * k)
    have hEclr_eq : E_clr r (-sE) = g_vac r Kstar - sE * Kstar := by
      unfold E_clr g_vac bondFreeEnergy
      have h1 : 1 - (-sE) = 1 + sE := by ring
      rw [h1, hKeq]; ring
    rw [hEclr_eq]
    have hF_eq : F_ks r sD = ksBondFreeEnergy r sD Kstar := rfl
    rw [hF_eq]
    unfold ksBondFreeEnergy
    dsimp [sE, Estar, sD, k]
    have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
    field_simp [hpi, hu.ne', hk.ne', hKstar.ne']
    ring
  exact ⟨hle, hKeq, heq⟩

/-- Exact elementary perspective convexity identity for `(f, K) ↦ f² / K` on `ℝ × (0, ∞)`. -/
lemma perspective_sq_div_identity {f₁ f₂ K₁ K₂ t : ℝ} (hK₁ : 0 < K₁) (hK₂ : 0 < K₂)
    (ht0 : 0 ≤ t) (ht1 : t ≤ 1) :
    (1 - t) * (f₁ ^ 2 / K₁) + t * (f₂ ^ 2 / K₂) -
        ((1 - t) * f₁ + t * f₂) ^ 2 / ((1 - t) * K₁ + t * K₂) =
      t * (1 - t) * (f₁ * K₂ - f₂ * K₁) ^ 2 /
        (K₁ * K₂ * ((1 - t) * K₁ + t * K₂)) := by
  have hKm : 0 < (1 - t) * K₁ + t * K₂ := by
    rcases ht0.eq_or_lt with rfl | ht_pos <;> nlinarith
  field_simp [hK₁.ne', hK₂.ne', hKm.ne']
  ring

/-- **Strict Joint Convexity of `ksGraphEnergy` on `ℝ^E × (0, ∞)^E`.** -/
theorem ks_graph_strict_joint_convexity {E : Type*} [Fintype E]
    {r a uStar : ℝ} (hr : 4 < r) (ha : 0 < a) (hu : 0 < uStar)
    (f₁ f₂ K₁ K₂ : E → ℝ) (t : ℝ)
    (hK₁ : ∀ e, 0 < K₁ e) (hK₂ : ∀ e, 0 < K₂ e) (ht0 : 0 < t) (ht1 : t < 1)
    (hne : f₁ ≠ f₂ ∨ K₁ ≠ K₂) :
    ksGraphEnergy r a uStar (fun e => (1 - t) * f₁ e + t * f₂ e)
      (fun e => (1 - t) * K₁ e + t * K₂ e) <
    (1 - t) * ksGraphEnergy r a uStar f₁ K₁ + t * ksGraphEnergy r a uStar f₂ K₂ := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hphi_sc := phiPlus_strictConvexOn hr0
  have ht1_pos : 0 < 1 - t := sub_pos.mpr ht1
  have hterm_le : ∀ e : E,
      (2 * Real.pi * K_vac r * ((1 - t) * f₁ e + t * f₂ e) ^ 2 /
          (a * ((1 - t) * K₁ e + t * K₂ e)) +
        a ^ 3 * uStar * g_vac r ((1 - t) * K₁ e + t * K₂ e)) ≤
      (1 - t) * (2 * Real.pi * K_vac r * (f₁ e) ^ 2 / (a * K₁ e) +
          a ^ 3 * uStar * g_vac r (K₁ e)) +
      t * (2 * Real.pi * K_vac r * (f₂ e) ^ 2 / (a * K₂ e) +
          a ^ 3 * uStar * g_vac r (K₂ e)) := by
    intro e
    have hpers := perspective_sq_div_identity (f₁ := f₁ e) (f₂ := f₂ e) (hK₁ e) (hK₂ e) ht0.le ht1.le
    have hKm : 0 < (1 - t) * K₁ e + t * K₂ e := by nlinarith [hK₁ e, hK₂ e]
    have hpers_nn : 0 ≤ (1 - t) * ((f₁ e) ^ 2 / K₁ e) + t * ((f₂ e) ^ 2 / K₂ e) -
        ((1 - t) * f₁ e + t * f₂ e) ^ 2 / ((1 - t) * K₁ e + t * K₂ e) := by
      rw [hpers]; positivity [hK₁ e, hK₂ e]
    have hpart1 : 2 * Real.pi * K_vac r * ((1 - t) * f₁ e + t * f₂ e) ^ 2 /
          (a * ((1 - t) * K₁ e + t * K₂ e)) ≤
        (1 - t) * (2 * Real.pi * K_vac r * (f₁ e) ^ 2 / (a * K₁ e)) +
        t * (2 * Real.pi * K_vac r * (f₂ e) ^ 2 / (a * K₂ e)) := by
      have hc : 0 < 2 * Real.pi * K_vac r / a := by positivity [Real.pi_pos]
      have h1 : 2 * Real.pi * K_vac r * ((1 - t) * f₁ e + t * f₂ e) ^ 2 /
            (a * ((1 - t) * K₁ e + t * K₂ e)) =
          (2 * Real.pi * K_vac r / a) *
            (((1 - t) * f₁ e + t * f₂ e) ^ 2 / ((1 - t) * K₁ e + t * K₂ e)) := by
        field_simp [ha.ne', hKm.ne']
      have h2 : (1 - t) * (2 * Real.pi * K_vac r * (f₁ e) ^ 2 / (a * K₁ e)) +
            t * (2 * Real.pi * K_vac r * (f₂ e) ^ 2 / (a * K₂ e)) =
          (2 * Real.pi * K_vac r / a) *
            ((1 - t) * ((f₁ e) ^ 2 / K₁ e) + t * ((f₂ e) ^ 2 / K₂ e)) := by
        field_simp [ha.ne', (hK₁ e).ne', (hK₂ e).ne']
      rw [h1, h2]; nlinarith
    have hpart2 : g_vac r ((1 - t) * K₁ e + t * K₂ e) ≤
        (1 - t) * g_vac r (K₁ e) + t * g_vac r (K₂ e) := by
      have hph : phiPlus r ((1 - t) * K₁ e + t * K₂ e) ≤
          (1 - t) * phiPlus r (K₁ e) + t * phiPlus r (K₂ e) := by
        have := hphi_sc.convexOn.2 (mem_Ici.mpr (hK₁ e).le) (mem_Ici.mpr (hK₂ e).le)
          ht1_pos.le ht0.le (by ring)
        simpa [smul_eq_mul] using this
      unfold g_vac bondFreeEnergy; linarith
    have ha3u : 0 < a ^ 3 * uStar := by positivity
    nlinarith
  have hex_strict : ∃ e₀ : E,
      (2 * Real.pi * K_vac r * ((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 /
          (a * ((1 - t) * K₁ e₀ + t * K₂ e₀)) +
        a ^ 3 * uStar * g_vac r ((1 - t) * K₁ e₀ + t * K₂ e₀)) <
      (1 - t) * (2 * Real.pi * K_vac r * (f₁ e₀) ^ 2 / (a * K₁ e₀) +
          a ^ 3 * uStar * g_vac r (K₁ e₀)) +
      t * (2 * Real.pi * K_vac r * (f₂ e₀) ^ 2 / (a * K₂ e₀) +
          a ^ 3 * uStar * g_vac r (K₂ e₀)) := by
    by_cases hKeq : K₁ = K₂
    · subst hKeq
      have hfne : f₁ ≠ f₂ := hne.resolve_right (fun h => h rfl)
      have hex : ∃ e₀ : E, f₁ e₀ ≠ f₂ e₀ := by
        by_contra hall; push Not at hall; exact hfne (funext hall)
      obtain ⟨e₀, he₀⟩ := hex
      refine ⟨e₀, ?_⟩
      have hpers := perspective_sq_div_identity (f₁ := f₁ e₀) (f₂ := f₂ e₀) (hK₁ e₀) (hK₁ e₀) ht0.le ht1.le
      have hdiff_ne : f₁ e₀ * K₁ e₀ - f₂ e₀ * K₁ e₀ ≠ 0 := by
        intro h
        have : (f₁ e₀ - f₂ e₀) * K₁ e₀ = 0 := by linarith
        exact he₀ (sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_right (hK₁ e₀).ne'))
      have hKm : 0 < (1 - t) * K₁ e₀ + t * K₁ e₀ := by nlinarith [hK₁ e₀]
      have hpers_pos : 0 < (1 - t) * ((f₁ e₀) ^ 2 / K₁ e₀) + t * ((f₂ e₀) ^ 2 / K₁ e₀) -
          ((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 / ((1 - t) * K₁ e₀ + t * K₁ e₀) := by
        rw [hpers]
        have hsq : 0 < (f₁ e₀ * K₁ e₀ - f₂ e₀ * K₁ e₀) ^ 2 := sq_pos_of_ne_zero hdiff_ne
        positivity [hK₁ e₀]
      have h1 : (1 - t) * K₁ e₀ + t * K₁ e₀ = K₁ e₀ := by ring
      have hc : 0 < 2 * Real.pi * K_vac r / a := by positivity [Real.pi_pos]
      have heq1 : 2 * Real.pi * K_vac r * ((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 /
            (a * ((1 - t) * K₁ e₀ + t * K₁ e₀)) =
          (2 * Real.pi * K_vac r / a) *
            (((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 / ((1 - t) * K₁ e₀ + t * K₁ e₀)) := by ring
      have heq2 : (1 - t) * (2 * Real.pi * K_vac r * (f₁ e₀) ^ 2 / (a * K₁ e₀)) +
            t * (2 * Real.pi * K_vac r * (f₂ e₀) ^ 2 / (a * K₁ e₀)) =
          (2 * Real.pi * K_vac r / a) *
            ((1 - t) * ((f₁ e₀) ^ 2 / K₁ e₀) + t * ((f₂ e₀) ^ 2 / K₁ e₀)) := by ring
      have hpart1 : 2 * Real.pi * K_vac r * ((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 /
            (a * ((1 - t) * K₁ e₀ + t * K₁ e₀)) <
          (1 - t) * (2 * Real.pi * K_vac r * (f₁ e₀) ^ 2 / (a * K₁ e₀)) +
          t * (2 * Real.pi * K_vac r * (f₂ e₀) ^ 2 / (a * K₁ e₀)) := by
        rw [heq1, heq2]; nlinarith
      have hpart2_eq : a ^ 3 * uStar * g_vac r ((1 - t) * K₁ e₀ + t * K₁ e₀) =
          (1 - t) * (a ^ 3 * uStar * g_vac r (K₁ e₀)) +
          t * (a ^ 3 * uStar * g_vac r (K₁ e₀)) := by rw [h1]; ring
      linarith
    · have hex : ∃ e₀ : E, K₁ e₀ ≠ K₂ e₀ := by
        by_contra hall; push Not at hall; exact hKeq (funext hall)
      obtain ⟨e₀, he₀⟩ := hex
      refine ⟨e₀, ?_⟩
      have hpers := perspective_sq_div_identity (f₁ := f₁ e₀) (f₂ := f₂ e₀) (hK₁ e₀) (hK₂ e₀) ht0.le ht1.le
      have hKm : 0 < (1 - t) * K₁ e₀ + t * K₂ e₀ := by nlinarith [hK₁ e₀, hK₂ e₀]
      have hpers_nn : 0 ≤ (1 - t) * ((f₁ e₀) ^ 2 / K₁ e₀) + t * ((f₂ e₀) ^ 2 / K₂ e₀) -
          ((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 / ((1 - t) * K₁ e₀ + t * K₂ e₀) := by
        rw [hpers]; positivity [hK₁ e₀, hK₂ e₀]
      have hpart1 : 2 * Real.pi * K_vac r * ((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 /
            (a * ((1 - t) * K₁ e₀ + t * K₂ e₀)) ≤
          (1 - t) * (2 * Real.pi * K_vac r * (f₁ e₀) ^ 2 / (a * K₁ e₀)) +
          t * (2 * Real.pi * K_vac r * (f₂ e₀) ^ 2 / (a * K₂ e₀)) := by
        have hc : 0 < 2 * Real.pi * K_vac r / a := by positivity [Real.pi_pos]
        have h1 : 2 * Real.pi * K_vac r * ((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 /
              (a * ((1 - t) * K₁ e₀ + t * K₂ e₀)) =
            (2 * Real.pi * K_vac r / a) *
              (((1 - t) * f₁ e₀ + t * f₂ e₀) ^ 2 / ((1 - t) * K₁ e₀ + t * K₂ e₀)) := by
          field_simp [ha.ne', hKm.ne']
        have h2 : (1 - t) * (2 * Real.pi * K_vac r * (f₁ e₀) ^ 2 / (a * K₁ e₀)) +
              t * (2 * Real.pi * K_vac r * (f₂ e₀) ^ 2 / (a * K₂ e₀)) =
            (2 * Real.pi * K_vac r / a) *
              ((1 - t) * ((f₁ e₀) ^ 2 / K₁ e₀) + t * ((f₂ e₀) ^ 2 / K₂ e₀)) := by
          field_simp [ha.ne', (hK₁ e₀).ne', (hK₂ e₀).ne']
        rw [h1, h2]; nlinarith
      have hph : phiPlus r ((1 - t) * K₁ e₀ + t * K₂ e₀) <
          (1 - t) * phiPlus r (K₁ e₀) + t * phiPlus r (K₂ e₀) := by
        have := hphi_sc.2 (mem_Ici.mpr (hK₁ e₀).le) (mem_Ici.mpr (hK₂ e₀).le) he₀
          ht1_pos ht0 (by ring)
        simpa [smul_eq_mul] using this
      have hpart2 : g_vac r ((1 - t) * K₁ e₀ + t * K₂ e₀) <
          (1 - t) * g_vac r (K₁ e₀) + t * g_vac r (K₂ e₀) := by
        unfold g_vac bondFreeEnergy; linarith
      have ha3u : 0 < a ^ 3 * uStar := by positivity
      nlinarith
  unfold ksGraphEnergy
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  exact Finset.sum_lt_sum (fun e _ => hterm_le e)
    (let ⟨e₀, hlt⟩ := hex_strict; ⟨e₀, Finset.mem_univ e₀, hlt⟩)

/-- **Global Existence & Uniqueness of `(f_*, K_*)` on `{graphDiv f = q} × (0, ∞)^E`.** -/
theorem ks_graph_unique_global_min {V E : Type*} [Fintype E] [DecidableEq V]
    (src dst : E → V) {r a uStar : ℝ} (hr : 4 < r) (ha : 0 < a) (hu : 0 < uStar)
    (q : V → ℝ) (hq : ∃ f₀ : E → ℝ, ∀ x, graphDiv src dst f₀ x = q x) :
    ∃! p : (E → ℝ) × (E → ℝ),
      (∀ x, graphDiv src dst p.1 x = q x) ∧
      (∀ e, 0 < p.2 e) ∧
      (∀ f K : E → ℝ, (∀ x, graphDiv src dst f x = q x) → (∀ e, 0 < K e) →
        ksGraphEnergy r a uStar p.1 p.2 ≤ ksGraphEnergy r a uStar f K) ∧
      (∀ e, K_vac r ≤ p.2 e ∧ p.2 e = K_ks r (edgeStrain a uStar (K_vac r) (p.1 e))) := by
  classical
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  obtain ⟨f₀, hf₀⟩ := hq
  let E0 : ℝ := ksGraphEnergy r a uStar f₀ (fun _ => K_vac r)
  have hE0_nn : 0 ≤ E0 := by
    dsimp [E0]; unfold ksGraphEnergy
    exact Finset.sum_nonneg fun e _ => add_nonneg (by positivity [Real.pi_pos])
      (mul_nonneg (by positivity) (g_vac_nonneg hr hk.le))
  let K_max : ℝ := max (2 * r) (Real.sqrt (2 * r * E0 / (a ^ 3 * uStar)) + K_vac r + 1)
  have hKmax_ge_k : K_vac r ≤ K_max := by
    have : 0 ≤ Real.sqrt (2 * r * E0 / (a ^ 3 * uStar)) := Real.sqrt_nonneg _
    exact le_trans (by linarith) (le_max_right _ _)
  let F_max : ℝ := Real.sqrt (a * K_max * E0 / (2 * Real.pi * K_vac r)) + 1
  let S_box : Set ((E → ℝ) × (E → ℝ)) :=
    {p | (∀ x, graphDiv src dst p.1 x = q x) ∧
         (∀ e, p.1 e ∈ Icc (-F_max) F_max) ∧
         (∀ e, p.2 e ∈ Icc (K_vac r) K_max)}
  have hmem0 : (f₀, fun _ => K_vac r) ∈ S_box := by
    refine ⟨hf₀, fun e => ?_, fun _ => ⟨le_rfl, hKmax_ge_k⟩⟩
    have hterm : 2 * Real.pi * K_vac r * (f₀ e) ^ 2 / (a * K_vac r) ≤ E0 := by
      have h1 : 2 * Real.pi * K_vac r * (f₀ e) ^ 2 / (a * K_vac r) =
          2 * Real.pi * K_vac r * (f₀ e) ^ 2 / (a * K_vac r) + a ^ 3 * uStar * g_vac r (K_vac r) := by
        rw [g_vac_Kvac, mul_zero, add_zero]
      rw [h1]
      exact Finset.single_le_sum (f := fun e' : E =>
          2 * Real.pi * K_vac r * (f₀ e') ^ 2 / (a * K_vac r) + a ^ 3 * uStar * g_vac r (K_vac r))
        (fun e' _ => add_nonneg (by positivity [Real.pi_pos])
          (mul_nonneg (by positivity) (g_vac_nonneg hr hk.le))) (Finset.mem_univ e)
    have hsq : (f₀ e) ^ 2 ≤ a * K_max * E0 / (2 * Real.pi * K_vac r) := by
      have h1 : 2 * Real.pi * K_vac r * (f₀ e) ^ 2 ≤ a * K_vac r * E0 := by
        have := (div_le_iff₀ (mul_pos ha hk)).mp hterm; linarith
      have h2 : a * K_vac r * E0 ≤ a * K_max * E0 :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hKmax_ge_k ha.le) hE0_nn
      exact (le_div_iff₀ (by positivity [Real.pi_pos])).mpr (by linarith)
    have habs : |f₀ e| ≤ F_max := by
      calc |f₀ e| = Real.sqrt ((f₀ e) ^ 2) := (Real.sqrt_sq_eq_abs _).symm
        _ ≤ Real.sqrt (a * K_max * E0 / (2 * Real.pi * K_vac r)) := Real.sqrt_le_sqrt hsq
        _ ≤ F_max := by dsimp [F_max]; linarith
    exact abs_le.mp habs
  have hcomp : IsCompact S_box := by
    let B_set : Set ((E → ℝ) × (E → ℝ)) :=
      (Set.univ.pi fun _ : E => Icc (-F_max) F_max) ×ˢ
      (Set.univ.pi fun _ : E => Icc (K_vac r) K_max)
    have hB_comp : IsCompact B_set :=
      (isCompact_univ_pi fun _ => isCompact_Icc).prod (isCompact_univ_pi fun _ => isCompact_Icc)
    have hclosed : IsClosed {p : (E → ℝ) × (E → ℝ) | ∀ x, graphDiv src dst p.1 x = q x} := by
      have heq : {p : (E → ℝ) × (E → ℝ) | ∀ x, graphDiv src dst p.1 x = q x} =
          ⋂ x : V, {p : (E → ℝ) × (E → ℝ) | graphDiv src dst p.1 x = q x} := by
        ext p; simp
      rw [heq]
      refine isClosed_iInter fun x => isClosed_eq ?_ continuous_const
      unfold graphDiv
      refine (continuous_finsetSum _ fun e _ => ?_).sub (continuous_finsetSum _ fun e _ => ?_)
      · by_cases h : src e = x
        · simp only [h, ↓reduceIte]; exact (continuous_apply e).comp continuous_fst
        · simp only [h, ↓reduceIte]; exact continuous_const
      · by_cases h : dst e = x
        · simp only [h, ↓reduceIte]; exact (continuous_apply e).comp continuous_fst
        · simp only [h, ↓reduceIte]; exact continuous_const
    have hS_eq : S_box = B_set ∩ {p | ∀ x, graphDiv src dst p.1 x = q x} := by
      ext p
      constructor
      · rintro ⟨h1, h2, h3⟩
        exact ⟨⟨fun e _ => h2 e, fun e _ => h3 e⟩, h1⟩
      · rintro ⟨⟨h2, h3⟩, h1⟩
        exact ⟨h1, fun e => h2 e (Set.mem_univ e), fun e => h3 e (Set.mem_univ e)⟩
    rw [hS_eq]
    exact hB_comp.inter_right hclosed
  have hcont_E : ContinuousOn (fun p : (E → ℝ) × (E → ℝ) => ksGraphEnergy r a uStar p.1 p.2) S_box := by
    unfold ksGraphEnergy
    refine continuousOn_finsetSum _ fun e _ => ContinuousOn.add ?_ ?_
    · refine (continuousOn_const.mul (((continuous_apply e).comp continuous_fst).continuousOn.pow 2)).div
        (continuousOn_const.mul ((continuous_apply e).comp continuous_snd).continuousOn) ?_
      intro p hp
      exact (mul_pos ha (lt_of_lt_of_le hk (hp.2.2 e).1)).ne'
    · refine continuousOn_const.mul ?_
      have hphi_cont : ContinuousOn (phiPlus r) (Ici (K_vac r)) := fun x hx =>
        (phiPlus_hasDerivAt hr0 (lt_of_lt_of_le hk hx)).continuousAt.continuousWithinAt
      have hg_cont : ContinuousOn (g_vac r) (Ici (K_vac r)) := by
        unfold g_vac bondFreeEnergy
        exact (hphi_cont.sub (continuousOn_const.mul continuousOn_id)).sub continuousOn_const
      exact hg_cont.comp ((continuous_apply e).comp continuous_snd).continuousOn
        (fun p hp => (hp.2.2 e).1)
  obtain ⟨p_star, hp_mem, hp_min⟩ := hcomp.exists_isMinOn ⟨_, hmem0⟩ hcont_E
  have hp_div : ∀ x, graphDiv src dst p_star.1 x = q x := hp_mem.1
  have hp_Kpos : ∀ e, 0 < p_star.2 e := fun e => lt_of_lt_of_le hk (hp_mem.2.2 e).1
  have hp_le_E0 : ksGraphEnergy r a uStar p_star.1 p_star.2 ≤ E0 := hp_min hmem0
  have hp_glob : ∀ f K : E → ℝ, (∀ x, graphDiv src dst f x = q x) → (∀ e, 0 < K e) →
      ksGraphEnergy r a uStar p_star.1 p_star.2 ≤ ksGraphEnergy r a uStar f K := by
    intro f K hf hK
    let K' : E → ℝ := fun e => max (K e) (K_vac r)
    have hclamp : ksGraphEnergy r a uStar f K' ≤ ksGraphEnergy r a uStar f K := by
      unfold ksGraphEnergy
      refine Finset.sum_le_sum fun e _ => ?_
      by_cases hle : K_vac r ≤ K e
      · have heq : K' e = K e := max_eq_left hle
        rw [heq]
      · push Not at hle
        have heq : K' e = K_vac r := max_eq_right hle.le
        rw [heq, g_vac_Kvac, mul_zero, add_zero]
        have h1 : 2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K_vac r) ≤
            2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e) :=
          div_le_div_of_nonneg_left (by positivity [Real.pi_pos]) (mul_pos ha (hK e))
            (mul_le_mul_of_nonneg_left hle.le ha.le)
        have h2 : 0 ≤ a ^ 3 * uStar * g_vac r (K e) :=
          mul_nonneg (by positivity) (g_vac_nonneg hr (hK e).le)
        linarith
    by_cases hbig : E0 < ksGraphEnergy r a uStar f K'
    · linarith
    · push Not at hbig
      have hK'_le : ∀ e, K' e ≤ K_max := by
        intro e
        by_contra hgt; push Not at hgt
        have hge2r : 2 * r ≤ K' e := le_trans (le_max_left _ _) hgt.le
        have hcoer : (K' e) ^ 2 / (2 * r) ≤ g_vac r (K' e) := by
          have hc := phiPlus_coercive hr0 (le_trans hk.le (le_max_right (K e) (K_vac r)))
          have hev : 0 < B_bag r := B_bag_pos hr
          unfold g_vac bondFreeEnergy B_bag at *
          have h1 : (K' e) ^ 2 / (2 * r) ≤ (K' e) ^ 2 / r - K' e := by
            have h2r : (0 : ℝ) < 2 * r := by linarith
            rw [div_le_iff₀ h2r]
            have : (K' e) ^ 2 / r * (2 * r) = 2 * (K' e) ^ 2 := by field_simp [hr0.ne']
            nlinarith
          linarith
        have hterm : a ^ 3 * uStar * ((K' e) ^ 2 / (2 * r)) ≤ E0 := by
          have hKe_pos : 0 < K' e := lt_of_lt_of_le hk (le_max_right (K e) (K_vac r))
          have hle_e : a ^ 3 * uStar * g_vac r (K' e) ≤ ksGraphEnergy r a uStar f K' := by
            have h1 : a ^ 3 * uStar * g_vac r (K' e) ≤
                2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K' e) + a ^ 3 * uStar * g_vac r (K' e) := by
              have : 0 ≤ 2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K' e) := by positivity [Real.pi_pos]
              linarith
            refine le_trans h1 (Finset.single_le_sum (f := fun e' : E =>
                2 * Real.pi * K_vac r * (f e') ^ 2 / (a * K' e') + a ^ 3 * uStar * g_vac r (K' e'))
              (fun e' _ => add_nonneg
                (by positivity [Real.pi_pos, lt_of_lt_of_le hk (le_max_right (K e') (K_vac r))])
                (mul_nonneg (by positivity) (g_vac_nonneg hr (le_trans hk.le (le_max_right (K e') (K_vac r))))))
              (Finset.mem_univ e))
          have ha3u : 0 < a ^ 3 * uStar := by positivity
          nlinarith
        have hsq_le : (K' e) ^ 2 ≤ 2 * r * E0 / (a ^ 3 * uStar) := by
          rw [le_div_iff₀ (by positivity)]
          have h2r : 0 < 2 * r := by linarith
          have h1 := mul_le_mul_of_nonneg_right hterm h2r.le
          have h2 : a ^ 3 * uStar * ((K' e) ^ 2 / (2 * r)) * (2 * r) =
              (K' e) ^ 2 * (a ^ 3 * uStar) := by field_simp [hr0.ne']
          linarith
        have hle_sqrt : K' e ≤ Real.sqrt (2 * r * E0 / (a ^ 3 * uStar)) := by
          dsimp only [K']
          rw [← Real.sqrt_sq (le_trans hk.le (le_max_right (K e) (K_vac r)))]
          exact Real.sqrt_le_sqrt hsq_le
        have hle_Kmax : Real.sqrt (2 * r * E0 / (a ^ 3 * uStar)) + K_vac r + 1 ≤ K_max :=
          le_max_right _ _
        linarith
      have hf_in : ∀ e, f e ∈ Icc (-F_max) F_max := by
        intro e
        have hKe_pos : 0 < K' e := lt_of_lt_of_le hk (le_max_right (K e) (K_vac r))
        have hterm : 2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K' e) ≤ E0 := by
          have h1 : 2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K' e) ≤
              2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K' e) + a ^ 3 * uStar * g_vac r (K' e) := by
            have := mul_nonneg (show 0 ≤ a ^ 3 * uStar by positivity) (g_vac_nonneg hr hKe_pos.le)
            linarith
          have hle_e : 2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K' e) ≤ ksGraphEnergy r a uStar f K' :=
            le_trans h1 (Finset.single_le_sum (f := fun e' : E =>
                2 * Real.pi * K_vac r * (f e') ^ 2 / (a * K' e') + a ^ 3 * uStar * g_vac r (K' e'))
              (fun e' _ => add_nonneg
                (by positivity [Real.pi_pos, lt_of_lt_of_le hk (le_max_right (K e') (K_vac r))])
                (mul_nonneg (by positivity) (g_vac_nonneg hr (le_trans hk.le (le_max_right (K e') (K_vac r))))))
              (Finset.mem_univ e))
          linarith
        have hsq : (f e) ^ 2 ≤ a * K_max * E0 / (2 * Real.pi * K_vac r) := by
          have h1 : 2 * Real.pi * K_vac r * (f e) ^ 2 ≤ a * K' e * E0 := by
            have := (div_le_iff₀ (mul_pos ha hKe_pos)).mp hterm; linarith
          have h2 : a * K' e * E0 ≤ a * K_max * E0 :=
            mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left (hK'_le e) ha.le) hE0_nn
          exact (le_div_iff₀ (by positivity [Real.pi_pos])).mpr (by linarith)
        have habs : |f e| ≤ F_max := by
          calc |f e| = Real.sqrt ((f e) ^ 2) := (Real.sqrt_sq_eq_abs _).symm
            _ ≤ Real.sqrt (a * K_max * E0 / (2 * Real.pi * K_vac r)) := Real.sqrt_le_sqrt hsq
            _ ≤ F_max := by dsimp [F_max]; linarith
        exact abs_le.mp habs
      have hmem' : (f, K') ∈ S_box := ⟨hf, hf_in, fun e => ⟨le_max_right _ _, hK'_le e⟩⟩
      exact le_trans (hp_min hmem') hclamp
  have hp_Keq : ∀ e, K_vac r ≤ p_star.2 e ∧ p_star.2 e = K_ks r (edgeStrain a uStar (K_vac r) (p_star.1 e)) := by
    intro e
    refine ⟨(hp_mem.2.2 e).1, ?_⟩
    set s_e := edgeStrain a uStar (K_vac r) (p_star.1 e)
    have hs_e : 0 ≤ s_e := by dsimp [s_e]; unfold edgeStrain; positivity [Real.pi_pos]
    have hKopt_pos : 0 < K_ks r s_e := ((K_ks_and_F_ks_spec_and_sandwich hr).1 s_e hs_e).1
    by_contra hne
    let K_alt : E → ℝ := fun e' => if e' = e then K_ks r s_e else p_star.2 e'
    have hKalt_pos : ∀ e', 0 < K_alt e' := fun e' => by
      dsimp [K_alt]; split_ifs; exact hKopt_pos; exact hp_Kpos e'
    have hlt_e : F_ks r s_e < ksBondFreeEnergy r s_e (p_star.2 e) :=
      ((K_ks_and_F_ks_spec_and_sandwich hr).1 s_e hs_e).2.2.2.2.1 (p_star.2 e) (hp_Kpos e) hne
    have hlt_tot : ksGraphEnergy r a uStar p_star.1 K_alt < ksGraphEnergy r a uStar p_star.1 p_star.2 := by
      unfold ksGraphEnergy
      refine Finset.sum_lt_sum (fun e' _ => ?_) ⟨e, Finset.mem_univ e, ?_⟩
      · dsimp [K_alt]; split_ifs with he'
        · subst he'
          rw [← ksBondFreeEnergy_eq_edge ha hu hk, ← ksBondFreeEnergy_eq_edge ha hu hk]
          exact mul_le_mul_of_nonneg_left hlt_e.le (by positivity)
        · exact le_rfl
      · dsimp [K_alt]; rw [if_pos rfl]
        rw [← ksBondFreeEnergy_eq_edge ha hu hk, ← ksBondFreeEnergy_eq_edge ha hu hk]
        exact mul_lt_mul_of_pos_left hlt_e (by positivity)
    linarith [hp_glob p_star.1 K_alt hp_div hKalt_pos]
  refine ⟨p_star, ⟨hp_div, hp_Kpos, hp_glob, hp_Keq⟩, ?_⟩
  intro p₂ ⟨hp2_div, hp2_Kpos, hp2_glob, _⟩
  by_contra hne
  have hne_or : p_star.1 ≠ p₂.1 ∨ p_star.2 ≠ p₂.2 := by
    by_contra h; push Not at h; exact hne (Prod.ext h.1 h.2).symm
  let f_mid : E → ℝ := fun e => (1 - (1 / 2 : ℝ)) * p_star.1 e + (1 / 2 : ℝ) * p₂.1 e
  let K_mid : E → ℝ := fun e => (1 - (1 / 2 : ℝ)) * p_star.2 e + (1 / 2 : ℝ) * p₂.2 e
  have hmid_div : ∀ x, graphDiv src dst f_mid x = q x := by
    intro x
    unfold graphDiv
    have hs1 : ∑ e : E, (if src e = x then f_mid e else 0) =
        (1 / 2 : ℝ) * (∑ e : E, if src e = x then p_star.1 e else 0) +
        (1 / 2 : ℝ) * (∑ e : E, if src e = x then p₂.1 e else 0) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => by dsimp [f_mid]; split_ifs <;> ring
    have hs2 : ∑ e : E, (if dst e = x then f_mid e else 0) =
        (1 / 2 : ℝ) * (∑ e : E, if dst e = x then p_star.1 e else 0) +
        (1 / 2 : ℝ) * (∑ e : E, if dst e = x then p₂.1 e else 0) := by
      rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun e _ => by dsimp [f_mid]; split_ifs <;> ring
    rw [hs1, hs2]
    have h1 := hp_div x; have h2 := hp2_div x
    unfold graphDiv at h1 h2; linarith
  have hmid_Kpos : ∀ e, 0 < K_mid e := fun e => by dsimp [K_mid]; linarith [hp_Kpos e, hp2_Kpos e]
  have hlt := ks_graph_strict_joint_convexity hr ha hu p_star.1 p₂.1 p_star.2 p₂.2 (1 / 2)
    hp_Kpos hp2_Kpos (by norm_num) (by norm_num) hne_or
  have heq : ksGraphEnergy r a uStar p_star.1 p_star.2 = ksGraphEnergy r a uStar p₂.1 p₂.2 :=
    le_antisymm (hp_glob p₂.1 p₂.2 hp2_div hp2_Kpos) (hp2_glob p_star.1 p_star.2 hp_div hp_Kpos)
  have hge := hp_glob f_mid K_mid hmid_div hmid_Kpos
  dsimp only [f_mid, K_mid] at hge
  linarith

/-- **Strict Joint Convexity & Global Existence/Uniqueness of `(f_*, K_*)` on Any Finite Graph.** -/
theorem ks_graph_strict_joint_convexity_and_unique_min {V E : Type*} [Fintype E] [DecidableEq V]
    (src dst : E → V) {r a uStar : ℝ} (hr : 4 < r) (ha : 0 < a) (hu : 0 < uStar) :
    (∀ (f₁ f₂ K₁ K₂ : E → ℝ) (t : ℝ),
      (∀ e, 0 < K₁ e) → (∀ e, 0 < K₂ e) → 0 < t → t < 1 → (f₁ ≠ f₂ ∨ K₁ ≠ K₂) →
      ksGraphEnergy r a uStar (fun e => (1 - t) * f₁ e + t * f₂ e)
        (fun e => (1 - t) * K₁ e + t * K₂ e) <
      (1 - t) * ksGraphEnergy r a uStar f₁ K₁ + t * ksGraphEnergy r a uStar f₂ K₂) ∧
    (∀ (q : V → ℝ), (∃ f₀ : E → ℝ, ∀ x, graphDiv src dst f₀ x = q x) →
      ∃! p : (E → ℝ) × (E → ℝ),
        (∀ x, graphDiv src dst p.1 x = q x) ∧
        (∀ e, 0 < p.2 e) ∧
        (∀ f K : E → ℝ, (∀ x, graphDiv src dst f x = q x) → (∀ e, 0 < K e) →
          ksGraphEnergy r a uStar p.1 p.2 ≤ ksGraphEnergy r a uStar f K) ∧
        (∀ e, K_vac r ≤ p.2 e ∧ p.2 e = K_ks r (edgeStrain a uStar (K_vac r) (p.1 e)))) :=
  ⟨ks_graph_strict_joint_convexity hr ha hu, ks_graph_unique_global_min src dst hr ha hu⟩

/-- Continuity of `K_ks r` on `[0, ∞)` (proved directly via strict monotonicity + `ksStatFunc`). -/
lemma K_ks_continuousOn {r : ℝ} (hr : 4 < r) : ContinuousOn (K_ks r) (Ici 0) := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  rw [Metric.continuousOn_iff]
  intro s₀ hs₀ ε hε
  have hs₀_nn : 0 ≤ s₀ := mem_Ici.mp hs₀
  have hK₀_pos : 0 < K_ks r s₀ := (hspec.1 s₀ hs₀_nn).1
  have hst₀ : ksStatFunc r s₀ (K_ks r s₀) = 0 := (hspec.1 s₀ hs₀_nn).2.1
  set K_hi := K_ks r s₀ + ε / 2
  have hKhi_def : K_hi = K_ks r s₀ + ε / 2 := rfl
  have hKhi_pos : 0 < K_hi := by linarith
  have hs_hi_gt : s₀ < (phiPlusSlope r K_hi - 1) * K_hi ^ 2 / (K_vac r) ^ 2 := by
    have h1 : phiPlusSlope r (K_ks r s₀) < phiPlusSlope r K_hi :=
      phiPlusSlope_strictMonoOn hr0 hK₀_pos.le hKhi_pos.le (by linarith)
    have h2 : (K_vac r) ^ 2 * s₀ / (K_ks r s₀) ^ 2 = phiPlusSlope r (K_ks r s₀) - 1 := by
      unfold ksStatFunc at hst₀; linarith
    have h3 : (phiPlusSlope r (K_ks r s₀) - 1) * (K_ks r s₀) ^ 2 = (K_vac r) ^ 2 * s₀ := by
      rw [← h2]; field_simp [hK₀_pos.ne']
    have h4 : 0 ≤ phiPlusSlope r (K_ks r s₀) - 1 := by
      rw [← h2]; positivity
    have h5 : (K_ks r s₀) ^ 2 < K_hi ^ 2 := sq_lt_sq' (by linarith) (by linarith)
    have h6 : (K_vac r) ^ 2 * s₀ < (phiPlusSlope r K_hi - 1) * K_hi ^ 2 := by nlinarith
    exact (lt_div_iff₀ (sq_pos_of_pos hk)).mpr (by linarith)
  set s_hi := (phiPlusSlope r K_hi - 1) * K_hi ^ 2 / (K_vac r) ^ 2
  have hK_shi : K_ks r s_hi = K_hi := by
    have hs_hi_nn : 0 ≤ s_hi := le_trans hs₀_nn hs_hi_gt.le
    have hst_hi : ksStatFunc r s_hi K_hi = 0 := by
      unfold ksStatFunc; dsimp [s_hi]; field_simp [hk.ne', hKhi_pos.ne']; ring
    exact ((ks_equil_existsUnique hr hs_hi_nn).unique ⟨hKhi_pos, hst_hi⟩
      ⟨(hspec.1 s_hi hs_hi_nn).1, (hspec.1 s_hi hs_hi_nn).2.1⟩).symm
  rcases hs₀_nn.eq_or_lt with rfl | hs₀_pos
  · refine ⟨s_hi, hs_hi_gt, fun s hs hd => ?_⟩
    rw [Real.dist_eq] at hd ⊢
    have hs_le : s ≤ s_hi := by linarith [(abs_lt.mp hd).2]
    have h1 : K_ks r 0 ≤ K_ks r s := hspec.2.2.2.monotoneOn (mem_Ici.mpr le_rfl) hs (mem_Ici.mp hs)
    have h2 : K_ks r s ≤ K_hi := by rw [← hK_shi]; exact hspec.2.2.2.monotoneOn hs (mem_Ici.mpr hs_hi_gt.le) hs_le
    rw [abs_lt]; constructor <;> linarith
  · have hK₀_gt : K_vac r < K_ks r s₀ := (hspec.1 s₀ hs₀_nn).2.2.2.1 hs₀_pos
    set dK := min (ε / 2) ((K_ks r s₀ - K_vac r) / 2)
    have hdK : 0 < dK := lt_min (by linarith) (by linarith)
    set K_lo := K_ks r s₀ - dK
    have hKlo_def : K_lo = K_ks r s₀ - dK := rfl
    have hKlo_gt : K_vac r < K_lo := by linarith [min_le_right (ε / 2) ((K_ks r s₀ - K_vac r) / 2)]
    have hKlo_pos : 0 < K_lo := lt_trans hk hKlo_gt
    set s_lo := (phiPlusSlope r K_lo - 1) * K_lo ^ 2 / (K_vac r) ^ 2
    have hslope_k : phiPlusSlope r (K_vac r) = 1 :=
      (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.1
    have hslo_pos : 0 < s_lo := by
      have h1 : 1 < phiPlusSlope r K_lo := by
        rw [← hslope_k]; exact phiPlusSlope_strictMonoOn hr0 hk.le hKlo_pos.le hKlo_gt
      dsimp [s_lo]; positivity
    have hslo_lt : s_lo < s₀ := by
      have h1 : phiPlusSlope r K_lo < phiPlusSlope r (K_ks r s₀) :=
        phiPlusSlope_strictMonoOn hr0 hKlo_pos.le hK₀_pos.le (by linarith)
      have h2 : (K_vac r) ^ 2 * s₀ / (K_ks r s₀) ^ 2 = phiPlusSlope r (K_ks r s₀) - 1 := by
        unfold ksStatFunc at hst₀; linarith
      have h3 : (phiPlusSlope r (K_ks r s₀) - 1) * (K_ks r s₀) ^ 2 = (K_vac r) ^ 2 * s₀ := by
        rw [← h2]; field_simp [hK₀_pos.ne']
      have h4 : 0 < phiPlusSlope r K_lo - 1 := by
        rw [← hslope_k]; linarith [phiPlusSlope_strictMonoOn hr0 hk.le hKlo_pos.le hKlo_gt]
      have h5 : K_lo ^ 2 < (K_ks r s₀) ^ 2 := sq_lt_sq' (by linarith) (by linarith)
      dsimp [s_lo]
      rw [div_lt_iff₀ (sq_pos_of_pos hk)]
      nlinarith
    have hK_slo : K_ks r s_lo = K_lo := by
      have hst_lo : ksStatFunc r s_lo K_lo = 0 := by
        unfold ksStatFunc; dsimp [s_lo]; field_simp [hk.ne', hKlo_pos.ne']; ring
      exact ((ks_equil_existsUnique hr hslo_pos.le).unique ⟨hKlo_pos, hst_lo⟩
        ⟨(hspec.1 s_lo hslo_pos.le).1, (hspec.1 s_lo hslo_pos.le).2.1⟩).symm
    refine ⟨min (s_hi - s₀) (s₀ - s_lo), lt_min (by linarith) (by linarith), fun s hs hd => ?_⟩
    rw [Real.dist_eq] at hd ⊢
    have h1 : s_lo ≤ s := by linarith [(abs_lt.mp hd).1, min_le_right (s_hi - s₀) (s₀ - s_lo)]
    have h2 : s ≤ s_hi := by linarith [(abs_lt.mp hd).2, min_le_left (s_hi - s₀) (s₀ - s_lo)]
    have hK1 : K_lo ≤ K_ks r s := by rw [← hK_slo]; exact hspec.2.2.2.monotoneOn (mem_Ici.mpr hslo_pos.le) hs h1
    have hK2 : K_ks r s ≤ K_hi := by rw [← hK_shi]; exact hspec.2.2.2.monotoneOn hs (mem_Ici.mpr (le_trans hs₀_nn hs_hi_gt.le)) h2
    have hdK_le : dK ≤ ε / 2 := min_le_left _ _
    rw [abs_lt]; constructor <;> linarith

/-- **Exact `C¹` Envelope Derivative, Concavity in `s`, Strict Convexity in Flux `x`, and
Reference-Subtracted Atomic Screening Sign of `F_ks`:**
for every `r > 4` and `u_* > 0`:
1. Exact secant sandwich: for all `s₁, s₂ ≥ 0`,
   `(k² / K_ks r s₂) (s₂ - s₁) ≤ F_ks r s₂ - F_ks r s₁ ≤ (k² / K_ks r s₁) (s₂ - s₁)`;
2. Exact derivative: `HasDerivWithinAt (F_ks r) ((K_vac r)² / K_ks r s) (Ici 0) s` for all `s ≥ 0`
   (and `HasDerivAt` for `s > 0`), hence `F_ks r` is strictly concave on `[0, ∞)` in `s`;
3. `ksSofteningExcess r s = k s - F_ks r s` is nonnegative, vanishes at `0`, and is strictly
   increasing on `[0, ∞)`, giving the **exact positive screening sign** (`ΔU_KS ≥ 0`, strictly
   `> 0` under pointwise strict screening `s_tot < s_nuc`) AND `< 0` under enhancement;
4. Simultaneously, `x ↦ h_ks r uStar x` is **strictly convex**, even, `h_ks r uStar 0 = 0`, and
   strictly increasing on `[0, ∞)`! -/
theorem ks_envelope_deriv_concavity_convexity_and_screening {r uStar : ℝ} (hr : 4 < r) (hu : 0 < uStar) :
    (∀ s₁ s₂ : ℝ, 0 ≤ s₁ → 0 ≤ s₂ →
      ((K_vac r) ^ 2 / K_ks r s₂) * (s₂ - s₁) ≤ F_ks r s₂ - F_ks r s₁ ∧
      F_ks r s₂ - F_ks r s₁ ≤ ((K_vac r) ^ 2 / K_ks r s₁) * (s₂ - s₁)) ∧
    (∀ s : ℝ, 0 ≤ s → HasDerivWithinAt (F_ks r) ((K_vac r) ^ 2 / K_ks r s) (Ici 0) s) ∧
    (∀ s : ℝ, 0 < s → HasDerivAt (F_ks r) ((K_vac r) ^ 2 / K_ks r s) s) ∧
    StrictConcaveOn ℝ (Ici 0) (F_ks r) ∧
    StrictMonoOn (ksSofteningExcess r) (Ici 0) ∧
    (∀ {E : Type} [Fintype E] (w s_nuc s_tot : E → ℝ),
      (∀ e, 0 ≤ w e) → (∀ e, 0 ≤ s_tot e) → (∀ e, s_tot e ≤ s_nuc e) →
      0 ≤ ∑ e : E, w e * uStar * (ksSofteningExcess r (s_nuc e) - ksSofteningExcess r (s_tot e)) ∧
      ((∃ e : E, 0 < w e ∧ s_tot e < s_nuc e) →
        0 < ∑ e : E, w e * uStar * (ksSofteningExcess r (s_nuc e) - ksSofteningExcess r (s_tot e)))) ∧
    (StrictConvexOn ℝ Set.univ (h_ks r uStar) ∧
     (∀ x, h_ks r uStar (-x) = h_ks r uStar x) ∧
     h_ks r uStar 0 = 0 ∧
     StrictMonoOn (h_ks r uStar) (Ici 0)) := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  -- 1. Exact secant sandwich directly from variational optimality of F_ks
  have hsec : ∀ s₁ s₂ : ℝ, 0 ≤ s₁ → 0 ≤ s₂ →
      ((K_vac r) ^ 2 / K_ks r s₂) * (s₂ - s₁) ≤ F_ks r s₂ - F_ks r s₁ ∧
      F_ks r s₂ - F_ks r s₁ ≤ ((K_vac r) ^ 2 / K_ks r s₁) * (s₂ - s₁) := by
    intro s₁ s₂ hs₁ hs₂
    have hK1 := (hspec.1 s₁ hs₁).1
    have hK2 := (hspec.1 s₂ hs₂).1
    have h12 : F_ks r s₂ ≤ ksBondFreeEnergy r s₂ (K_ks r s₁) := by
      by_cases heq : K_ks r s₁ = K_ks r s₂
      · rw [heq]; rfl
      · exact ((hspec.1 s₂ hs₂).2.2.2.2.1 (K_ks r s₁) hK1 heq).le
    have h21 : F_ks r s₁ ≤ ksBondFreeEnergy r s₁ (K_ks r s₂) := by
      by_cases heq : K_ks r s₂ = K_ks r s₁
      · rw [heq]; rfl
      · exact ((hspec.1 s₁ hs₁).2.2.2.2.1 (K_ks r s₂) hK2 heq).le
    have hdiff1 : ksBondFreeEnergy r s₂ (K_ks r s₁) - F_ks r s₁ =
        ((K_vac r) ^ 2 / K_ks r s₁) * (s₂ - s₁) := by
      unfold F_ks ksBondFreeEnergy; ring
    have hdiff2 : ksBondFreeEnergy r s₁ (K_ks r s₂) - F_ks r s₂ =
        ((K_vac r) ^ 2 / K_ks r s₂) * (s₁ - s₂) := by
      unfold F_ks ksBondFreeEnergy; ring
    constructor <;> linarith
  -- 2. HasDerivWithinAt on [0, ∞) and HasDerivAt on (0, ∞)
  have hderiv_wi : ∀ s : ℝ, 0 ≤ s →
      HasDerivWithinAt (F_ks r) ((K_vac r) ^ 2 / K_ks r s) (Ici 0) s := by
    intro s hs
    rw [hasDerivWithinAt_iff_tendsto_slope]
    have hcontK : ContinuousWithinAt (fun t => (K_vac r) ^ 2 / K_ks r t) (Ici 0) s :=
      continuousWithinAt_const.div (K_ks_continuousOn hr s hs) ((hspec.1 s hs).1).ne'
    have hlim : Tendsto (fun t => (K_vac r) ^ 2 / K_ks r t) (nhdsWithin s (Ici 0 \ {s}))
        (nhds ((K_vac r) ^ 2 / K_ks r s)) :=
      hcontK.tendsto.mono_left (nhdsWithin_mono s diff_subset)
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' (g := fun t => min ((K_vac r) ^ 2 / K_ks r s)
        ((K_vac r) ^ 2 / K_ks r t)) (h := fun t => max ((K_vac r) ^ 2 / K_ks r s)
        ((K_vac r) ^ 2 / K_ks r t)) ?_ ?_ ?_ ?_
    · have hmin := (tendsto_const_nhds (x := (K_vac r) ^ 2 / K_ks r s)).min hlim
      rwa [min_self] at hmin
    · have hmax := (tendsto_const_nhds (x := (K_vac r) ^ 2 / K_ks r s)).max hlim
      rwa [max_self] at hmax
    · filter_upwards [self_mem_nhdsWithin] with t ht
      rw [slope_def_field]
      have hst := hsec s t hs ht.1
      have hne : t ≠ s := ht.2
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · have h1 : (K_vac r) ^ 2 / K_ks r s ≤ (F_ks r t - F_ks r s) / (t - s) := by
          rw [le_div_iff_of_neg (by linarith)]; linarith [hst.2]
        exact le_trans (min_le_left _ _) h1
      · have h1 : (K_vac r) ^ 2 / K_ks r t ≤ (F_ks r t - F_ks r s) / (t - s) := by
          rw [le_div_iff₀ (by linarith)]; linarith [hst.1]
        exact le_trans (min_le_right _ _) h1
    · filter_upwards [self_mem_nhdsWithin] with t ht
      rw [slope_def_field]
      have hst := hsec s t hs ht.1
      have hne : t ≠ s := ht.2
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · have h1 : (F_ks r t - F_ks r s) / (t - s) ≤ (K_vac r) ^ 2 / K_ks r t := by
          rw [div_le_iff_of_neg (by linarith)]; linarith [hst.1]
        exact le_trans h1 (le_max_right _ _)
      · have h1 : (F_ks r t - F_ks r s) / (t - s) ≤ (K_vac r) ^ 2 / K_ks r s := by
          rw [div_le_iff₀ (by linarith)]; linarith [hst.2]
        exact le_trans h1 (le_max_left _ _)
  have hderiv_pos : ∀ s : ℝ, 0 < s → HasDerivAt (F_ks r) ((K_vac r) ^ 2 / K_ks r s) s := by
    intro s hs
    exact (hderiv_wi s hs.le).hasDerivAt (Ici_mem_nhds hs)
  -- 3. Strict concavity of F_ks on [0, ∞)
  have hsc : StrictConcaveOn ℝ (Ici 0) (F_ks r) := by
    refine ⟨convex_Ici 0, fun x hx y hy hxy a b ha hb hab => ?_⟩
    have hxm : 0 ≤ a * x + b * y := by nlinarith [mem_Ici.mp hx, mem_Ici.mp hy]
    set m := a * x + b * y
    have hxm_ne : m ≠ x := by
      intro h; have : b * (y - x) = 0 := by dsimp [m] at h; nlinarith [hab]
      exact hxy (sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_left hb.ne')).symm
    have hym_ne : m ≠ y := by
      intro h; have : a * (x - y) = 0 := by dsimp [m] at h; nlinarith [hab]
      exact hxy (sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_left ha.ne'))
    -- Since K_ks is strictly increasing, K_ks r m ≠ K_ks r x and K_ks r m ≠ K_ks r y
    have hKx_ne : K_ks r m ≠ K_ks r x := fun h => hxm_ne (hspec.2.2.2.injOn hxm hx h)
    have hKy_ne : K_ks r m ≠ K_ks r y := fun h => hym_ne (hspec.2.2.2.injOn hxm hy h)
    have hKm_pos : 0 < K_ks r m := (hspec.1 m hxm).1
    have hlt1 : F_ks r x < ksBondFreeEnergy r x (K_ks r m) :=
      (hspec.1 x hx).2.2.2.2.1 (K_ks r m) hKm_pos hKx_ne
    have hlt2 : F_ks r y < ksBondFreeEnergy r y (K_ks r m) :=
      (hspec.1 y hy).2.2.2.2.1 (K_ks r m) hKm_pos hKy_ne
    have hlin : a * ksBondFreeEnergy r x (K_ks r m) + b * ksBondFreeEnergy r y (K_ks r m) =
        F_ks r m := by
      unfold F_ks ksBondFreeEnergy; dsimp [m]
      have h1 : a * g_vac r (K_ks r m) + b * g_vac r (K_ks r m) = g_vac r (K_ks r m) := by
        calc a * g_vac r (K_ks r m) + b * g_vac r (K_ks r m) = (a + b) * g_vac r (K_ks r m) := by ring
          _ = g_vac r (K_ks r m) := by rw [hab, one_mul]
      calc a * ((K_vac r) ^ 2 * x / K_ks r m + g_vac r (K_ks r m)) +
            b * ((K_vac r) ^ 2 * y / K_ks r m + g_vac r (K_ks r m))
          = (K_vac r) ^ 2 * (a * x + b * y) / K_ks r m +
              (a * g_vac r (K_ks r m) + b * g_vac r (K_ks r m)) := by ring
        _ = (K_vac r) ^ 2 * (a * x + b * y) / K_ks r m + g_vac r (K_ks r m) := by rw [h1]
    simp only [smul_eq_mul]
    nlinarith
  -- 4. Strict monotonicity of ksSofteningExcess r on [0, ∞)
  have hG_mono : StrictMonoOn (ksSofteningExcess r) (Ici 0) := by
    intro s₁ hs₁ s₂ hs₂ hlt
    have hK2_gt : K_vac r < K_ks r s₂ := (hspec.1 s₂ hs₂).2.2.2.1 (lt_of_le_of_lt hs₁ hlt)
    have hK2_pos : 0 < K_ks r s₂ := lt_trans hk hK2_gt
    -- Use strict inequality F_ks r s₂ < ksBondFreeEnergy r s₂ (K_ks r s₁) if s₁ > 0, or direct slope
    have hsec12 := (hsec s₁ s₂ hs₁ hs₂).2
    rcases (mem_Ici.mp hs₁).eq_or_lt with rfl | hs₁_pos
    · have hlt2 : F_ks r s₂ < K_vac r * s₂ := by
        have hne : K_vac r ≠ K_ks r s₂ := hK2_gt.ne
        have h := (hspec.1 s₂ hs₂).2.2.2.2.1 (K_vac r) hk hne
        have hev : ksBondFreeEnergy r s₂ (K_vac r) = K_vac r * s₂ := by
          unfold ksBondFreeEnergy; rw [g_vac_Kvac, add_zero]; field_simp [hk.ne']
        linarith
      unfold ksSofteningExcess; rw [hspec.2.2.1]; linarith
    · have hK1_gt : K_vac r < K_ks r s₁ := (hspec.1 s₁ hs₁).2.2.2.1 hs₁_pos
      have hK1_pos : 0 < K_ks r s₁ := lt_trans hk hK1_gt
      have hrat : (K_vac r) ^ 2 / K_ks r s₁ < K_vac r := by
        rw [div_lt_iff₀ hK1_pos]; nlinarith
      unfold ksSofteningExcess; nlinarith
  -- 5. Screening sign (proved directly at the theorem's universe level)
  -- 6. Strict convexity, evenness, zero, and monotonicity of h_ks r uStar
  have hh_even : ∀ x, h_ks r uStar (-x) = h_ks r uStar x := fun x => by
    unfold h_ks; simp
  have hh_zero : h_ks r uStar 0 = 0 := by
    unfold h_ks; simp [hspec.2.2.1]
  have hh_mono : StrictMonoOn (h_ks r uStar) (Ici 0) := by
    intro x hx y hy hlt
    have hs1 : 0 ≤ 2 * Real.pi * x ^ 2 / (uStar * K_vac r) := by positivity [Real.pi_pos]
    have hs2 : 2 * Real.pi * x ^ 2 / (uStar * K_vac r) < 2 * Real.pi * y ^ 2 / (uStar * K_vac r) := by
      refine div_lt_div_of_pos_right ?_ (mul_pos hu hk)
      have hsq : x ^ 2 < y ^ 2 := sq_lt_sq' (by linarith [mem_Ici.mp hx]) hlt
      exact mul_lt_mul_of_pos_left hsq (by positivity [Real.pi_pos])
    have hK2 : 0 < K_ks r (2 * Real.pi * y ^ 2 / (uStar * K_vac r)) :=
      (hspec.1 _ (le_trans hs1 hs2.le)).1
    have hsec12 := (hsec _ _ hs1 (le_trans hs1 hs2.le)).1
    have hFlt : F_ks r (2 * Real.pi * x ^ 2 / (uStar * K_vac r)) <
        F_ks r (2 * Real.pi * y ^ 2 / (uStar * K_vac r)) := by
      have : 0 < ((K_vac r) ^ 2 / K_ks r (2 * Real.pi * y ^ 2 / (uStar * K_vac r))) *
          (2 * Real.pi * y ^ 2 / (uStar * K_vac r) - 2 * Real.pi * x ^ 2 / (uStar * K_vac r)) :=
        mul_pos (div_pos (sq_pos_of_pos hk) hK2) (sub_pos.mpr hs2)
      linarith
    unfold h_ks; exact mul_lt_mul_of_pos_left hFlt hu
  have hh_conv : StrictConvexOn ℝ Set.univ (h_ks r uStar) := by
    refine ⟨convex_univ, fun x _ y _ hxy a b ha hb hab => ?_⟩
    set s₁ := 2 * Real.pi * x ^ 2 / (uStar * K_vac r)
    set s₂ := 2 * Real.pi * y ^ 2 / (uStar * K_vac r)
    have hs₁ : 0 ≤ s₁ := by dsimp [s₁]; positivity [Real.pi_pos]
    have hs₂ : 0 ≤ s₂ := by dsimp [s₂]; positivity [Real.pi_pos]
    set K₁ := K_ks r s₁
    set K₂ := K_ks r s₂
    have hK₁ : 0 < K₁ := (hspec.1 s₁ hs₁).1
    have hK₂ : 0 < K₂ := (hspec.1 s₂ hs₂).1
    set xm := a * x + b * y
    set Km := a * K₁ + b * K₂
    set sm := 2 * Real.pi * xm ^ 2 / (uStar * K_vac r)
    have hsm : 0 ≤ sm := by dsimp [sm]; positivity [Real.pi_pos]
    have hKm : 0 < Km := by dsimp [Km]; positivity
    -- Bound F_ks(sm) ≤ ksBondFreeEnergy(sm, Km), then apply strict joint convexity!
    have hopt : F_ks r sm ≤ ksBondFreeEnergy r sm Km := by
      by_cases heq : Km = K_ks r sm
      · rw [heq]; rfl
      · exact ((hspec.1 sm hsm).2.2.2.2.1 Km hKm heq).le
    have hjoint : uStar * ksBondFreeEnergy r sm Km <
        a * (uStar * F_ks r s₁) + b * (uStar * F_ks r s₂) := by
      have ha1 : a = 1 - b := by linarith
      have hb0 : 0 < b := hb
      have hb1 : b < 1 := by linarith
      have h1e := ks_graph_strict_joint_convexity (E := Fin 1) hr one_pos hu
        (fun _ => x) (fun _ => y) (fun _ => K₁) (fun _ => K₂) b
        (fun _ => hK₁) (fun _ => hK₂) hb0 hb1 (Or.inl fun h => hxy (congrFun h 0))
      have hfn1 : (fun _ : Fin 1 => (1 - b) * x + b * y) = fun _ => xm := by
        ext _; dsimp [xm]; rw [ha1]
      have hfn2 : (fun _ : Fin 1 => (1 - b) * K₁ + b * K₂) = fun _ => Km := by
        ext _; dsimp [Km]; rw [ha1]
      rw [hfn1, hfn2] at h1e
      have hrew : ∀ (z K : ℝ), 0 < K →
          ksGraphEnergy r 1 uStar (fun _ : Fin 1 => z) (fun _ : Fin 1 => K) =
            uStar * ksBondFreeEnergy r (2 * Real.pi * z ^ 2 / (uStar * K_vac r)) K := by
        intro z K hK
        unfold ksGraphEnergy ksBondFreeEnergy
        simp only [Fin.sum_univ_one, one_pow, one_mul]
        field_simp [hu.ne', hk.ne', hK.ne']
      rw [hrew xm Km hKm, hrew x K₁ hK₁, hrew y K₂ hK₂] at h1e
      unfold F_ks; rw [ha1]; exact h1e
    simp only [smul_eq_mul]
    unfold h_ks
    exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left hopt hu.le) hjoint
  refine ⟨hsec, hderiv_wi, hderiv_pos, hsc, hG_mono, ?_, hh_conv, hh_even, hh_zero, hh_mono⟩
  intro E _ w s_nuc s_tot hw hst hle
  have hnn : ∀ e : E, 0 ≤ w e * uStar * (ksSofteningExcess r (s_nuc e) - ksSofteningExcess r (s_tot e)) := by
    intro e
    have hge := hG_mono.monotoneOn (hst e) (le_trans (hst e) (hle e)) (hle e)
    exact mul_nonneg (mul_nonneg (hw e) hu.le) (sub_nonneg.mpr hge)
  refine ⟨Finset.sum_nonneg fun e _ => hnn e, ?_⟩
  rintro ⟨e₀, hw₀, hlt₀⟩
  have hpos₀ : 0 < w e₀ * uStar * (ksSofteningExcess r (s_nuc e₀) - ksSofteningExcess r (s_tot e₀)) :=
    mul_pos (mul_pos hw₀ hu) (sub_pos.mpr (hG_mono (hst e₀) (le_trans (hst e₀) hlt₀.le) hlt₀))
  exact Finset.sum_pos' (fun e _ => hnn e) ⟨e₀, Finset.mem_univ e₀, hpos₀⟩

private lemma ks_single_cut_jensen_bound {E : Type*} [Fintype E] {r uStar a A Q : ℝ}
    (hr : 4 < r) (hu : 0 < uStar) (ha : 0 < a) (hA : 0 < A)
    (C : Finset E) (hC : C.Nonempty) (harea : (C.card : ℝ) * a ^ 2 ≤ A)
    (σ f : E → ℝ) (hσ : ∀ e ∈ C, |σ e| ≤ 1) (hQ : |Q| ≤ |∑ e ∈ C, σ e * f e|) :
    a * A * h_ks r uStar (Q / A) ≤ ∑ e ∈ C, a ^ 3 * h_ks r uStar (f e / a ^ 2) := by
  have henv := ks_envelope_deriv_concavity_convexity_and_screening hr hu
  have hh_conv : ConvexOn ℝ Set.univ (h_ks r uStar) := henv.2.2.2.2.2.2.1.convexOn
  have hh_even := henv.2.2.2.2.2.2.2.1
  have hh_zero := henv.2.2.2.2.2.2.2.2.1
  have hh_mono := henv.2.2.2.2.2.2.2.2.2
  have hh_scale : ∀ {t x : ℝ}, 0 ≤ t → t ≤ 1 → h_ks r uStar (t * x) ≤ t * h_ks r uStar x := by
    intro t x ht0 ht1
    have h := hh_conv.2 (Set.mem_univ 0) (Set.mem_univ x) (by linarith : 0 ≤ 1 - t) ht0 (by ring)
    simp only [smul_eq_mul, mul_zero, zero_add, hh_zero] at h
    exact h
  have hcard_pos : (0 : ℝ) < (C.card : ℝ) := Nat.cast_pos.mpr hC.card_pos
  have hna2_pos : 0 < (C.card : ℝ) * a ^ 2 := mul_pos hcard_pos (sq_pos_of_pos ha)
  have havg : |Q| / ((C.card : ℝ) * a ^ 2) ≤
      ∑ e ∈ C, ((C.card : ℝ)⁻¹) * (|f e| / a ^ 2) := by
    have h1 : |∑ e ∈ C, σ e * f e| ≤ ∑ e ∈ C, |f e| := by
      calc |∑ e ∈ C, σ e * f e|
          ≤ ∑ e ∈ C, |σ e * f e| := Finset.abs_sum_le_sum_abs _ _
        _ = ∑ e ∈ C, |σ e| * |f e| := Finset.sum_congr rfl fun e _ => abs_mul _ _
        _ ≤ ∑ e ∈ C, 1 * |f e| := Finset.sum_le_sum fun e he =>
              mul_le_mul_of_nonneg_right (hσ e he) (abs_nonneg _)
        _ = ∑ e ∈ C, |f e| := by simp
    have h2 : |Q| ≤ ∑ e ∈ C, |f e| := le_trans hQ h1
    rw [← Finset.mul_sum, ← Finset.sum_div]
    calc |Q| / ((C.card : ℝ) * a ^ 2)
        = (C.card : ℝ)⁻¹ * (|Q| / a ^ 2) := by field_simp [hcard_pos.ne', ha.ne']
      _ ≤ (C.card : ℝ)⁻¹ * ((∑ e ∈ C, |f e|) / a ^ 2) :=
          mul_le_mul_of_nonneg_left (div_le_div_of_nonneg_right h2 (sq_nonneg a))
            (inv_nonneg.mpr hcard_pos.le)
  have hjensen : h_ks r uStar (∑ e ∈ C, ((C.card : ℝ)⁻¹) * (|f e| / a ^ 2)) ≤
      ∑ e ∈ C, ((C.card : ℝ)⁻¹) * h_ks r uStar (|f e| / a ^ 2) := by
    have hw_nn : ∀ e ∈ C, (0 : ℝ) ≤ (C.card : ℝ)⁻¹ := fun _ _ => inv_nonneg.mpr hcard_pos.le
    have hw_sum : ∑ _e ∈ C, ((C.card : ℝ)⁻¹) = 1 := by
      rw [Finset.sum_const, nsmul_eq_mul, mul_inv_cancel₀ hcard_pos.ne']
    simpa [smul_eq_mul] using hh_conv.map_sum_le hw_nn hw_sum (fun _ _ => Set.mem_univ _)
  have hh_abs : ∀ x : ℝ, h_ks r uStar |x| = h_ks r uStar x := fun x => by
    rcases le_total 0 x with hx | hx
    · rw [abs_of_nonneg hx]
    · rw [abs_of_nonpos hx, hh_even]
  have hstep1 : (C.card : ℝ) * a ^ 3 * h_ks r uStar (|Q| / ((C.card : ℝ) * a ^ 2)) ≤
      ∑ e ∈ C, a ^ 3 * h_ks r uStar (f e / a ^ 2) := by
    have hmono := hh_mono.monotoneOn (div_nonneg (abs_nonneg Q) hna2_pos.le)
      (Finset.sum_nonneg fun e _ => mul_nonneg (inv_nonneg.mpr hcard_pos.le)
        (div_nonneg (abs_nonneg _) (sq_nonneg a))) havg
    have hcomb := le_trans hmono hjensen
    have hrew : ∑ e ∈ C, ((C.card : ℝ)⁻¹) * h_ks r uStar (|f e| / a ^ 2) =
        (C.card : ℝ)⁻¹ * ∑ e ∈ C, h_ks r uStar (f e / a ^ 2) := by
      rw [← Finset.mul_sum]
      congr 1; refine Finset.sum_congr rfl fun e _ => ?_
      have : |f e| / a ^ 2 = |f e / a ^ 2| := by rw [abs_div, abs_of_pos (sq_pos_of_pos ha)]
      rw [this, hh_abs]
    rw [hrew] at hcomb
    have hmul := mul_le_mul_of_nonneg_left hcomb (show 0 ≤ (C.card : ℝ) * a ^ 3 by positivity)
    rw [← Finset.mul_sum]
    calc (C.card : ℝ) * a ^ 3 * h_ks r uStar (|Q| / ((C.card : ℝ) * a ^ 2))
        ≤ (C.card : ℝ) * a ^ 3 * ((C.card : ℝ)⁻¹ * ∑ e ∈ C, h_ks r uStar (f e / a ^ 2)) := hmul
      _ = a ^ 3 * ∑ e ∈ C, h_ks r uStar (f e / a ^ 2) := by field_simp [hcard_pos.ne']
  set t := ((C.card : ℝ) * a ^ 2) / A
  have ht0 : 0 ≤ t := div_nonneg hna2_pos.le hA.le
  have ht1 : t ≤ 1 := (div_le_one hA).mpr harea
  have hQA : |Q| / A = t * (|Q| / ((C.card : ℝ) * a ^ 2)) := by
    dsimp [t]; field_simp [hA.ne', hna2_pos.ne']
  have hsc := hh_scale ht0 ht1 (x := |Q| / ((C.card : ℝ) * a ^ 2))
  rw [← hQA] at hsc
  have hstep2 : a * A * h_ks r uStar (Q / A) ≤
      (C.card : ℝ) * a ^ 3 * h_ks r uStar (|Q| / ((C.card : ℝ) * a ^ 2)) := by
    have habsQ : h_ks r uStar (Q / A) = h_ks r uStar (|Q| / A) := by
      rw [← hh_abs (Q / A), abs_div, abs_of_pos hA]
    rw [habsQ]
    calc a * A * h_ks r uStar (|Q| / A)
        ≤ a * A * (t * h_ks r uStar (|Q| / ((C.card : ℝ) * a ^ 2))) :=
          mul_le_mul_of_nonneg_left hsc (by positivity)
      _ = (C.card : ℝ) * a ^ 3 * h_ks r uStar (|Q| / ((C.card : ℝ) * a ^ 2)) := by
          dsimp [t]; field_simp [hA.ne']
  exact le_trans hstep2 hstep1

/-- **ULTRA-CLEAN JENSEN DISJOINT-CUT GLOBAL LOWER BOUND & SIMPLE-FILAMENT `Ω(a^{-2/3})` BLOWUP
(COMPLETE DESTRUCTION OF NO-GO WALL #2):**
for `r > 4, a > 0, u_* > 0`:
1. **Single-Cut Jensen Lower Bound:** for any nonempty edge cut `C : Finset E` with `n = C.card`,
   area bound `n * a² ≤ A`, and signed cut flux `|∑_{e ∈ C} σ e * f e| ≥ |Q|` (`|σ e| ≤ 1`),
   `∑_{e ∈ C} a³ * h_ks(f e / a²) ≥ a * A * h_ks(Q / A)`;
2. **Disjoint-Cut `a`-Independent Global Lower Bound:** if `C : Fin m → Finset E` are pairwise
   edge-disjoint nonempty cuts with `∀ j, (C j).card * a² ≤ A`, `|∑_{e ∈ C j} σ j e * f e| ≥ |Q|`,
   and physical thickness `m * a ≥ d > 0`, then for EVERY `K > 0`:
   `ksGraphEnergy r a uStar f K ≥ d * A * h_ks r uStar (Q / A)` (strictly `> 0` whenever `Q ≠ 0`,
   completely independent of `a`!);
3. **Simple-Filament `Ω(a^{-2/3})` Blowup:** for ANY support `S : Finset E` of distinct edges
   carrying `|f e| ≥ |Q| > 0` with physical length `S.card * a ≥ d > 0`:
   `ksGraphEnergy r a uStar f K ≥ d * (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
     (a ^ 2 + (2 * Real.pi * Q ^ 2 / (uStar * K_vac r)) ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))`,
   which **diverges to `+∞` as `a → 0⁺`** (exact `Ω(d |Q|^{4/3} a^{-2/3})` blowup, demolishing
   Module 97's `O(a²)` direct-strain filament collapse)! -/
theorem ks_jensen_disjoint_cut_lower_bound_and_filament_blowup {r uStar : ℝ}
    (hr : 4 < r) (hu : 0 < uStar) :
    (∀ {E : Type} [Fintype E] {a A Q : ℝ}, 0 < a → 0 < A →
      ∀ (C : Finset E), C.Nonempty → (C.card : ℝ) * a ^ 2 ≤ A →
      ∀ (σ f : E → ℝ), (∀ e ∈ C, |σ e| ≤ 1) → |Q| ≤ |∑ e ∈ C, σ e * f e| →
      a * A * h_ks r uStar (Q / A) ≤ ∑ e ∈ C, a ^ 3 * h_ks r uStar (f e / a ^ 2)) ∧
    (∀ {E : Type} [Fintype E] [DecidableEq E] {m : ℕ} {a A d Q : ℝ},
      0 < a → 0 < A → 0 < d →
      ∀ (C : Fin m → Finset E),
      (∀ j, (C j).Nonempty) →
      (∀ j₁ j₂, j₁ ≠ j₂ → Disjoint (C j₁) (C j₂)) →
      (∀ j, ((C j).card : ℝ) * a ^ 2 ≤ A) →
      d ≤ (m : ℝ) * a →
      ∀ (σ : Fin m → E → ℝ) (f K : E → ℝ),
      (∀ j, ∀ e ∈ C j, |σ j e| ≤ 1) →
      (∀ j, |Q| ≤ |∑ e ∈ C j, σ j e * f e|) →
      (∀ e, 0 < K e) →
      d * A * h_ks r uStar (Q / A) ≤ ksGraphEnergy r a uStar f K ∧
      (Q ≠ 0 → 0 < d * A * h_ks r uStar (Q / A))) ∧
    (∀ {E : Type} [Fintype E] {a d Q : ℝ}, 0 < a → 0 < d → Q ≠ 0 →
      ∀ (S : Finset E), d ≤ (S.card : ℝ) * a → ∀ (f K : E → ℝ),
      (∀ e ∈ S, |Q| ≤ |f e|) → (∀ e, 0 < K e) →
      d * (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
        (a ^ 2 + (2 * Real.pi * Q ^ 2 / (uStar * K_vac r)) ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)) ≤
        ksGraphEnergy r a uStar f K) ∧
    (∀ {d Q : ℝ}, 0 < d → Q ≠ 0 →
      Tendsto (fun a : ℝ =>
        d * (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + (2 * Real.pi * Q ^ 2 / (uStar * K_vac r)) ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)))
        (nhdsWithin 0 (Ioi 0)) atTop) := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  have henv := ks_envelope_deriv_concavity_convexity_and_screening hr hu
  have hh_conv : ConvexOn ℝ Set.univ (h_ks r uStar) := henv.2.2.2.2.2.2.1.convexOn
  have hh_even := henv.2.2.2.2.2.2.2.1
  have hh_zero := henv.2.2.2.2.2.2.2.2.1
  have hh_mono := henv.2.2.2.2.2.2.2.2.2
  -- Key convexity scaling lemma: for 0 < t ≤ 1 and x ≥ 0, h_ks(t x) ≤ t h_ks(x)
  have hh_scale : ∀ {t x : ℝ}, 0 ≤ t → t ≤ 1 → h_ks r uStar (t * x) ≤ t * h_ks r uStar x := by
    intro t x ht0 ht1
    have h := hh_conv.2 (Set.mem_univ 0) (Set.mem_univ x) (by linarith : 0 ≤ 1 - t) ht0 (by ring)
    simp only [smul_eq_mul, mul_zero, zero_add, hh_zero] at h
    exact h
  -- Pointwise lower bound: a^3 * h_ks(f e / a^2) ≤ edge KS energy for all K e > 0
  have hedge_le : ∀ {a f_e K_e : ℝ}, 0 < a → 0 < K_e →
      a ^ 3 * h_ks r uStar (f_e / a ^ 2) ≤
        2 * Real.pi * K_vac r * f_e ^ 2 / (a * K_e) + a ^ 3 * uStar * g_vac r K_e := by
    intro a f_e K_e ha hK
    rw [← ksBondFreeEnergy_eq_edge ha hu hk]
    have hs : 0 ≤ edgeStrain a uStar (K_vac r) f_e := by
      unfold edgeStrain; positivity [Real.pi_pos]
    have hmin : F_ks r (edgeStrain a uStar (K_vac r) f_e) ≤
        ksBondFreeEnergy r (edgeStrain a uStar (K_vac r) f_e) K_e := by
      by_cases heq : K_e = K_ks r (edgeStrain a uStar (K_vac r) f_e)
      · rw [heq]; rfl
      · exact ((hspec.1 _ hs).2.2.2.2.1 K_e hK heq).le
    have hstrain : 2 * Real.pi * (f_e / a ^ 2) ^ 2 / (uStar * K_vac r) =
        edgeStrain a uStar (K_vac r) f_e := by
      unfold edgeStrain; field_simp [ha.ne', hu.ne', hk.ne']
    have hrew : a ^ 3 * h_ks r uStar (f_e / a ^ 2) =
        a ^ 3 * uStar * F_ks r (edgeStrain a uStar (K_vac r) f_e) := by
      unfold h_ks; rw [hstrain]; ring
    rw [hrew]
    exact mul_le_mul_of_nonneg_left hmin (by positivity)
  refine ⟨fun ha hA C hC harea σ f hσ hQ =>
      ks_single_cut_jensen_bound hr hu ha hA C hC harea σ f hσ hQ, ?_, ?_, ?_⟩
  · -- 2. Disjoint-cut a-independent global lower bound
    intro E _ _ m a A d Q ha hA hd C hCne hCdisj harea hthick σ f K hσ hQ hK
    have hh_nn : 0 ≤ h_ks r uStar (Q / A) := by
      have h0 := hh_mono.monotoneOn (mem_Ici.mpr le_rfl) (mem_Ici.mpr (abs_nonneg (Q / A))) (abs_nonneg (Q / A))
      have habs : h_ks r uStar |Q / A| = h_ks r uStar (Q / A) := by
        rcases le_total 0 (Q / A) with h | h
        · rw [abs_of_nonneg h]
        · rw [abs_of_nonpos h, hh_even]
      rw [hh_zero, habs] at h0; exact h0
    have hsum_cuts : ∑ j : Fin m, (a * A * h_ks r uStar (Q / A)) ≤
        ∑ j : Fin m, ∑ e ∈ C j, a ^ 3 * h_ks r uStar (f e / a ^ 2) :=
      Finset.sum_le_sum fun j _ =>
        ks_single_cut_jensen_bound hr hu ha hA (C j) (hCne j) (harea j) (σ j) f (hσ j) (hQ j)
    have hbiunion : ∑ j : Fin m, ∑ e ∈ C j, a ^ 3 * h_ks r uStar (f e / a ^ 2) =
        ∑ e ∈ Finset.univ.biUnion C, a ^ 3 * h_ks r uStar (f e / a ^ 2) :=
      (Finset.sum_biUnion fun j₁ _ j₂ _ hne => hCdisj j₁ j₂ hne).symm
    have hle_univ : ∑ e ∈ Finset.univ.biUnion C, a ^ 3 * h_ks r uStar (f e / a ^ 2) ≤
        ksGraphEnergy r a uStar f K := by
      calc ∑ e ∈ Finset.univ.biUnion C, a ^ 3 * h_ks r uStar (f e / a ^ 2)
          ≤ ∑ e ∈ Finset.univ.biUnion C,
              (2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e) + a ^ 3 * uStar * g_vac r (K e)) :=
            Finset.sum_le_sum fun e _ => hedge_le ha (hK e)
        _ ≤ ∑ e : E, (2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e) + a ^ 3 * uStar * g_vac r (K e)) :=
            Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ _) fun e _ _ =>
              add_nonneg (by positivity [Real.pi_pos, hK e])
                (mul_nonneg (by positivity) (g_vac_nonneg hr (hK e).le))
    have hconst : ∑ _j : Fin m, (a * A * h_ks r uStar (Q / A)) =
        ((m : ℝ) * a) * A * h_ks r uStar (Q / A) := by
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]; ring
    have hbound : d * A * h_ks r uStar (Q / A) ≤ ksGraphEnergy r a uStar f K := by
      have h1 : d * A * h_ks r uStar (Q / A) ≤ ((m : ℝ) * a) * A * h_ks r uStar (Q / A) :=
        mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hthick hA.le) hh_nn
      linarith [hsum_cuts, hbiunion, hle_univ, hconst]
    refine ⟨hbound, fun hQne => ?_⟩
    have hpos : 0 < h_ks r uStar (Q / A) := by
      have hqa : 0 < |Q / A| := abs_pos.mpr (div_ne_zero hQne hA.ne')
      have h0 := hh_mono (mem_Ici.mpr le_rfl) (mem_Ici.mpr hqa.le) hqa
      have habs : h_ks r uStar |Q / A| = h_ks r uStar (Q / A) := by
        rcases le_total 0 (Q / A) with h | h
        · rw [abs_of_nonneg h]
        · rw [abs_of_nonpos h, hh_even]
      rw [hh_zero, habs] at h0; exact h0
    exact mul_pos (mul_pos hd hA) hpos
  · -- 3. Simple-filament Ω(a^{-2/3}) lower bound
    intro E _ a d Q ha hd hQ S hlen f K hfQ hK
    set cQ := 2 * Real.pi * Q ^ 2 / (uStar * K_vac r)
    have hcQ : 0 < cQ := by dsimp [cQ]; positivity [Real.pi_pos, sq_pos_of_ne_zero hQ]
    have hsQ : 0 < cQ / a ^ 4 := div_pos hcQ (pow_pos ha 4)
    have hper : ∀ e ∈ S,
        a * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))) ≤
          2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e) + a ^ 3 * uStar * g_vac r (K e) := by
      intro e he
      have hle1 := hedge_le (f_e := f e) (K_e := K e) ha (hK e)
      have hmono : h_ks r uStar (|Q| / a ^ 2) ≤ h_ks r uStar (f e / a ^ 2) := by
        have habs : h_ks r uStar (f e / a ^ 2) = h_ks r uStar (|f e| / a ^ 2) := by
          have h1 : |f e| / a ^ 2 = |f e / a ^ 2| := by rw [abs_div, abs_of_pos (sq_pos_of_pos ha)]
          rw [h1]
          rcases le_total 0 (f e / a ^ 2) with h | h
          · rw [abs_of_nonneg h]
          · rw [abs_of_nonpos h, hh_even]
        rw [habs]
        exact hh_mono.monotoneOn (div_nonneg (abs_nonneg Q) (sq_nonneg a))
          (div_nonneg (abs_nonneg (f e)) (sq_nonneg a))
          (div_le_div_of_nonneg_right (hfQ e he) (sq_nonneg a))
      have hs_eq : 2 * Real.pi * (|Q| / a ^ 2) ^ 2 / (uStar * K_vac r) = cQ / a ^ 4 := by
        dsimp [cQ]; rw [div_pow, sq_abs]; ring
      have hF_low := (hspec.1 (cQ / a ^ 4) hsQ.le).2.2.2.2.2.2.2.1
      have hpow_a : (a ^ 4) ^ (1 / 3 : ℝ) = a ^ (4 / 3 : ℝ) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul ha.le]; norm_num
      have hden_eq : a ^ 2 * (1 + (cQ / a ^ 4) ^ (1 / 3 : ℝ)) =
          a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ) := by
        rw [Real.div_rpow hcQ.le (pow_nonneg ha.le 4), hpow_a]
        have ha23 : a ^ 2 / a ^ (4 / 3 : ℝ) = a ^ (2 / 3 : ℝ) := by
          have h2 : a ^ 2 = a ^ (2 : ℝ) := (Real.rpow_natCast a 2).symm
          rw [h2, ← Real.rpow_sub ha]; norm_num
        have h1 : a ^ 2 * (cQ ^ (1 / 3 : ℝ) / a ^ (4 / 3 : ℝ)) =
            cQ ^ (1 / 3 : ℝ) * (a ^ 2 / a ^ (4 / 3 : ℝ)) := by ring
        rw [mul_add, mul_one, h1, ha23]
      have h1p_pos : 0 < 1 + (cQ / a ^ 4) ^ (1 / 3 : ℝ) := by
        have := Real.rpow_pos_of_pos hsQ (1 / 3 : ℝ); linarith
      have hrew : a ^ 3 * uStar * ((2 * (K_vac r) ^ 2 / r) * ((cQ / a ^ 4) / (1 + (cQ / a ^ 4) ^ (1 / 3 : ℝ)))) =
          a * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
            (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))) := by
        rw [← hden_eq]
        dsimp [cQ]
        field_simp [ha.ne', hu.ne', hk.ne', hr0.ne', h1p_pos.ne']
      have hstep : a * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
            (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))) ≤
          a ^ 3 * h_ks r uStar (|Q| / a ^ 2) := by
        unfold h_ks
        rw [hs_eq, ← hrew]
        have hassoc : a ^ 3 * (uStar * F_ks r (cQ / a ^ 4)) = a ^ 3 * uStar * F_ks r (cQ / a ^ 4) := by ring
        rw [hassoc]
        exact mul_le_mul_of_nonneg_left hF_low (by positivity)
      have hstep2 : a ^ 3 * h_ks r uStar (|Q| / a ^ 2) ≤ a ^ 3 * h_ks r uStar (f e / a ^ 2) :=
        mul_le_mul_of_nonneg_left hmono (by positivity)
      linarith
    have hsum_S : ∑ _e ∈ S, (a * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)))) ≤
        ksGraphEnergy r a uStar f K := by
      calc ∑ _e ∈ S, _
          ≤ ∑ e ∈ S, (2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e) + a ^ 3 * uStar * g_vac r (K e)) :=
            Finset.sum_le_sum hper
        _ ≤ ksGraphEnergy r a uStar f K :=
            Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ S) fun e _ _ =>
              add_nonneg (by positivity [Real.pi_pos, hK e])
                (mul_nonneg (by positivity) (g_vac_nonneg hr (hK e).le))
    rw [Finset.sum_const, nsmul_eq_mul] at hsum_S
    have hcoeff_nn : 0 ≤ (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
        (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)) := by
      have : 0 < cQ ^ (1 / 3 : ℝ) := Real.rpow_pos_of_pos hcQ _
      have : 0 < a ^ (2 / 3 : ℝ) := Real.rpow_pos_of_pos ha _
      positivity [Real.pi_pos]
    have hmul_len : d * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))) ≤
        ((S.card : ℝ) * a) * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))) :=
      mul_le_mul_of_nonneg_right hlen hcoeff_nn
    have hlhs_rew : d * (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)) =
        d * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))) := by ring
    have hrhs_rew : (S.card : ℝ) * (a * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)))) =
        ((S.card : ℝ) * a) * ((2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + cQ ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ))) := by ring
    linarith
  · -- 4. Divergence to +∞ as a → 0⁺
    intro d Q hd hQ
    set num := d * (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r)
    set c13 := (2 * Real.pi * Q ^ 2 / (uStar * K_vac r)) ^ (1 / 3 : ℝ)
    have hnum_pos : 0 < num := by dsimp [num]; positivity [Real.pi_pos, sq_pos_of_ne_zero hQ]
    have hc13_pos : 0 < c13 := Real.rpow_pos_of_pos
      (by positivity [Real.pi_pos, sq_pos_of_ne_zero hQ]) _
    have hden_zero : Tendsto (fun a : ℝ => a ^ 2 + c13 * a ^ (2 / 3 : ℝ))
        (nhdsWithin 0 (Ioi 0)) (nhdsWithin 0 (Ioi 0)) := by
      refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ ?_ ?_
      · have h1 : Tendsto (fun a : ℝ => a ^ 2) (nhdsWithin 0 (Ioi 0)) (nhds 0) := by
          simpa using ((continuous_pow 2 : Continuous fun a : ℝ => a ^ 2).continuousAt (x := (0 : ℝ))).tendsto.mono_left
            (nhdsWithin_le_nhds (s := Ioi (0 : ℝ)))
        have h2 : Tendsto (fun a : ℝ => c13 * a ^ (2 / 3 : ℝ)) (nhdsWithin 0 (Ioi 0)) (nhds 0) := by
          have hrp : Tendsto (fun a : ℝ => a ^ (2 / 3 : ℝ)) (nhdsWithin 0 (Ioi 0)) (nhds 0) := by
            simpa [Real.zero_rpow (show (2 / 3 : ℝ) ≠ 0 by norm_num)] using
              ((Real.continuous_rpow_const (show (0 : ℝ) ≤ 2 / 3 by norm_num)).continuousAt
                (x := (0 : ℝ))).tendsto.mono_left (nhdsWithin_le_nhds (s := Ioi (0 : ℝ)))
          simpa [mul_zero] using (tendsto_const_nhds (x := c13)).mul hrp
        simpa using h1.add h2
      · filter_upwards [self_mem_nhdsWithin] with a ha
        have ha23 : 0 < a ^ (2 / 3 : ℝ) := Real.rpow_pos_of_pos ha _
        show 0 < a ^ 2 + c13 * a ^ (2 / 3 : ℝ)
        positivity
    have hinv_top : Tendsto (fun a : ℝ => (a ^ 2 + c13 * a ^ (2 / 3 : ℝ))⁻¹)
        (nhdsWithin 0 (Ioi 0)) atTop :=
      tendsto_inv_nhdsGT_zero.comp hden_zero
    have hmul_top : Tendsto (fun a : ℝ => num * (a ^ 2 + c13 * a ^ (2 / 3 : ℝ))⁻¹)
        (nhdsWithin 0 (Ioi 0)) atTop :=
      Filter.Tendsto.const_mul_atTop hnum_pos hinv_top
    simpa [div_eq_mul_inv] using hmul_top

/-- Fixed-displacement living electric field `E_ks(r, u_*, D) := (K_vac r / K_ks(r, s_D)) * D`. -/
def E_ks_field (r uStar D : ℝ) : ℝ :=
  (K_vac r / K_ks r (D ^ 2 / (8 * Real.pi * uStar * K_vac r))) * D

/-- **Radial Point-Charge Field Bound, Integrable Potential & Finite-Radius Self-Energy Majorant,
Exact Finite-Radius `Q^{3/2}` Rescaling & Living `CliffordCLR` ODE (`dK/dt ≠ 0`) Repulsion and Lyapunov Law:**
1. **Born–Infeld-like Field Bound & Integrable Point-Charge Potential Majorant:**
   `|E_ks_field r uStar D| ≤ min |D| ((8π u_* K_vac r)^{1/3} |D|^{1/3})` for ALL `D : ℝ`,
   giving the exact finite radial potential majorant
   `∫_0^R (8π u_* k |Q|)^{1/3} ρ^{-2/3} dρ = 3 (8π u_* k |Q|)^{1/3} R^{1/3} < ∞`;
2. **Certified Finite-Radius Radial Self-Energy Integrability & Exact Finite-Radius `Q^{3/2}` Rescaling:**
   for any `Q ≠ 0` and `R > 0`, the radial KS energy density
   `ρ ↦ 4π ρ² u_* F_ks r ((Q / ρ²)² / (8π u_* k))` is provably `IntervalIntegrable` on `0..R`
   (bounded above by `C_maj ρ^{-2/3}`, so the finite-radius integral is genuinely finite and bounded
   by `3 C_maj R^{1/3}`), and under `ρ = √|Q| x` satisfies the exact finite-radius rescaling
   `U_rad(Q; √|Q| X) = |Q|^{3/2} U_rad(1; X)` for all `X ≥ 0` (infinite-domain `R → ∞` convergence
   and `φ_Q(0) = 3 U_point(Q)/(2Q)` are tested numerically in planned `EXP-LP-098B`);
3. **Living `CliffordCLR` ODE (`dK/dt ≠ 0`) Repulsion from `0` & Exact Fixed-Flux Lyapunov Descent:**
   - `ksClrDrift η r s K = -η R_+(K) ksStatFunc r s K`;
   - **Zero-Melting Repulsion:** for EVERY `0 < K < K_vac r` and EVERY `s ≥ 0`, `ksClrDrift η r s K > 0`
     (strictly pushing `K` UP toward `K_vac r`!);
   - **Opposing Initial Living Drift vs. Module 97:** at `K = K_vac r`,
     `ksClrDrift η r s (K_vac r) = +η R_+(K_vac r) s` (`> 0` whenever `s > 0`, exact opposite sign
     to Module 97's direct-strain `-η R_+(K_vac r) s < 0`!);
   - **Exact Lyapunov Descent:** for ANY differentiable coupling map `K : E → ℝ → ℝ` satisfying
     `K̇_e(t₀) = ksClrDrift η r (s_e) (K_e(t₀))` with `K_e(t₀) > 0` at `t₀`,
     `HasDerivAt (fun τ => ksGraphEnergy r a u_* f (fun e => K e τ)) (-∑_e a³ u_* η R_+(K_e(t₀)) (ksStatFunc r (s_e) (K_e(t₀)))²) t₀`,
     which is `≤ 0` unconditionally and strictly `< 0` whenever `∃ e, K_e(t₀) ≠ K_ks r (s_e)`! -/
theorem ks_point_charge_finiteness_and_living_clr_lyapunov {r uStar η : ℝ}
    (hr : 4 < r) (hu : 0 < uStar) (hη : 0 < η) :
    (∀ D : ℝ,
      |E_ks_field r uStar D| ≤ |D| ∧
      |E_ks_field r uStar D| ≤ (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * |D| ^ (1 / 3 : ℝ)) ∧
    (∀ (Q R : ℝ), 0 < R →
      ∫ ρ in (0 : ℝ)..R, (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * (|Q| / ρ ^ 2) ^ (1 / 3 : ℝ) =
        3 * (8 * Real.pi * uStar * K_vac r * |Q|) ^ (1 / 3 : ℝ) * R ^ (1 / 3 : ℝ)) ∧
    ((∀ (Q R : ℝ), 0 < R →
        let g := fun ρ : ℝ => 4 * Real.pi * ρ ^ 2 * uStar *
          F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))
        let C_maj := 6 * Real.pi * uStar * K_vac r *
          (Q ^ 2 / (8 * Real.pi * uStar * K_vac r)) ^ (2 / 3 : ℝ)
        IntervalIntegrable g MeasureTheory.volume 0 R ∧
        (∫ ρ in (0 : ℝ)..R, g ρ) ≤ 3 * C_maj * R ^ (1 / 3 : ℝ)) ∧
      (∀ (Q X : ℝ), Q ≠ 0 → 0 ≤ X →
        (∫ ρ in (0 : ℝ)..(Real.sqrt |Q| * X),
          4 * Real.pi * ρ ^ 2 * uStar *
            F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))) =
        |Q| ^ (3 / 2 : ℝ) *
          (∫ x in (0 : ℝ)..X,
            4 * Real.pi * x ^ 2 * uStar *
              F_ks r ((1 / x ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))))) ∧
    (∀ (s K : ℝ), 0 < K →
      ksClrDrift η r s K = -(η * R_plus K) * ksStatFunc r s K) ∧
    (∀ (s K : ℝ), 0 ≤ s → 0 < K → K < K_vac r → 0 < ksClrDrift η r s K) ∧
    (∀ (s : ℝ),
      ksClrDrift η r s (K_vac r) = η * R_plus (K_vac r) * s ∧
      (0 < s → 0 < ksClrDrift η r s (K_vac r))) ∧
    (∀ {E : Type} [Fintype E] {a : ℝ}, 0 < a → ∀ (f : E → ℝ) (K : E → ℝ → ℝ) (t₀ : ℝ),
      (∀ e, 0 < K e t₀) →
      (∀ e, HasDerivAt (K e) (ksClrDrift η r (edgeStrain a uStar (K_vac r) (f e)) (K e t₀)) t₀) →
      let s_e := fun e => edgeStrain a uStar (K_vac r) (f e)
      HasDerivAt (fun τ => ksGraphEnergy r a uStar f (fun e => K e τ))
        (-∑ e : E, a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2) t₀ ∧
      -∑ e : E, a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2 ≤ 0 ∧
      ((∃ e : E, K e t₀ ≠ K_ks r (s_e e)) →
        -∑ e : E, a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2 < 0)) := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  have hslope_k : phiPlusSlope r (K_vac r) = 1 :=
    (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.1
  -- 1. Pointwise field bound
  have hfield : ∀ D : ℝ,
      |E_ks_field r uStar D| ≤ |D| ∧
      |E_ks_field r uStar D| ≤ (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * |D| ^ (1 / 3 : ℝ) := by
    intro D
    set sD := D ^ 2 / (8 * Real.pi * uStar * K_vac r)
    have hsD : 0 ≤ sD := by dsimp [sD]; positivity [Real.pi_pos]
    have hK_pos : 0 < K_ks r sD := (hspec.1 sD hsD).1
    have hK_ge := (hspec.1 sD hsD).2.2.1
    have hK_lo := (hspec.1 sD hsD).2.2.2.2.2.1
    have habsE : |E_ks_field r uStar D| = (K_vac r / K_ks r sD) * |D| := by
      unfold E_ks_field
      rw [abs_mul, abs_of_pos (div_pos hk hK_pos)]
    rw [habsE]
    constructor
    · have hrat : K_vac r / K_ks r sD ≤ 1 := (div_le_one hK_pos).mpr hK_ge
      nlinarith [abs_nonneg D]
    · rcases eq_or_ne D 0 with rfl | hD
      · simp
      · have hDpos : 0 < |D| := abs_pos.mpr hD
        have hsD_pos : 0 < sD := by dsimp [sD]; positivity [Real.pi_pos, sq_pos_of_ne_zero hD]
        have hK_ge_s : K_vac r * sD ^ (1 / 3 : ℝ) ≤ K_ks r sD :=
          le_trans (mul_le_mul_of_nonneg_left (le_max_right _ _) hk.le) hK_lo
        have hKs_pos : 0 < K_vac r * sD ^ (1 / 3 : ℝ) :=
          mul_pos hk (Real.rpow_pos_of_pos hsD_pos _)
        have h1 : K_vac r / K_ks r sD ≤ 1 / sD ^ (1 / 3 : ℝ) := by
          calc K_vac r / K_ks r sD ≤ K_vac r / (K_vac r * sD ^ (1 / 3 : ℝ)) :=
                div_le_div_of_nonneg_left hk.le hKs_pos hK_ge_s
            _ = 1 / sD ^ (1 / 3 : ℝ) := by field_simp [hk.ne', (Real.rpow_pos_of_pos hsD_pos _).ne']
        have h2 : |D| / sD ^ (1 / 3 : ℝ) =
            (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * |D| ^ (1 / 3 : ℝ) := by
          dsimp [sD]
          have hden_pos : 0 < 8 * Real.pi * uStar * K_vac r := by positivity [Real.pi_pos]
          rw [← sq_abs D, Real.div_rpow (sq_nonneg |D|) hden_pos.le]
          have hsq13 : (|D| ^ 2) ^ (1 / 3 : ℝ) = |D| ^ (2 / 3 : ℝ) := by
            rw [← Real.rpow_natCast, ← Real.rpow_mul hDpos.le]; norm_num
          rw [hsq13]
          have hpow : |D| / |D| ^ (2 / 3 : ℝ) = |D| ^ (1 / 3 : ℝ) := by
            conv_lhs => arg 1; rw [(Real.rpow_one |D|).symm]
            rw [← Real.rpow_sub hDpos]; norm_num
          have hdiv : |D| / (|D| ^ (2 / 3 : ℝ) / (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ)) =
              (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * (|D| / |D| ^ (2 / 3 : ℝ)) := by
            field_simp [(Real.rpow_pos_of_pos hDpos _).ne', (Real.rpow_pos_of_pos hden_pos _).ne']
          rw [hdiv, hpow]
        calc (K_vac r / K_ks r sD) * |D|
            ≤ (1 / sD ^ (1 / 3 : ℝ)) * |D| := mul_le_mul_of_nonneg_right h1 hDpos.le
          _ = |D| / sD ^ (1 / 3 : ℝ) := by ring
          _ = (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * |D| ^ (1 / 3 : ℝ) := h2
  -- 2. Exact radial potential majorant integral
  have hint_pot : ∀ (Q R : ℝ), 0 < R →
      ∫ ρ in (0 : ℝ)..R, (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * (|Q| / ρ ^ 2) ^ (1 / 3 : ℝ) =
        3 * (8 * Real.pi * uStar * K_vac r * |Q|) ^ (1 / 3 : ℝ) * R ^ (1 / 3 : ℝ) := by
    intro Q R hR
    set C0 := (8 * Real.pi * uStar * K_vac r * |Q|) ^ (1 / 3 : ℝ)
    have hrew : ∀ ρ : ℝ, 0 < ρ →
        (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * (|Q| / ρ ^ 2) ^ (1 / 3 : ℝ) =
          C0 * ρ ^ (-(2 / 3 : ℝ)) := by
      intro ρ hρ
      have hc : 0 < 8 * Real.pi * uStar * K_vac r := by positivity [Real.pi_pos]
      rw [Real.div_rpow (abs_nonneg Q) (sq_nonneg ρ)]
      have hρ23 : (ρ ^ 2) ^ (1 / 3 : ℝ) = ρ ^ (2 / 3 : ℝ) := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul hρ.le]; norm_num
      have hdiv_r : |Q| ^ (1 / 3 : ℝ) / ρ ^ (2 / 3 : ℝ) = |Q| ^ (1 / 3 : ℝ) * ρ ^ (-(2 / 3 : ℝ)) := by
        rw [div_eq_mul_inv, ← Real.rpow_neg hρ.le]
      rw [hρ23, hdiv_r, ← mul_assoc, ← Real.mul_rpow hc.le (abs_nonneg Q)]
    have hint_eq : (∫ ρ in (0 : ℝ)..R,
        (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * (|Q| / ρ ^ 2) ^ (1 / 3 : ℝ)) =
        ∫ ρ in (0 : ℝ)..R, C0 * ρ ^ (-(2 / 3 : ℝ)) :=
      intervalIntegral.integral_congr_ae (Filter.Eventually.of_forall fun ρ hρ => by
        rw [Set.uIoc_of_le hR.le] at hρ
        exact hrew ρ hρ.1)
    rw [hint_eq, intervalIntegral.integral_const_mul]
    have hrp := integral_rpow (a := (0 : ℝ)) (b := R) (r := -(2 / 3 : ℝ)) (Or.inl (by norm_num))
    rw [hrp, Real.zero_rpow (by norm_num)]
    have h13 : -(2 / 3 : ℝ) + 1 = 1 / 3 := by norm_num
    rw [h13]; ring
  -- 3a. Certified IntervalIntegrable + dominated upper bound for finite-radius KS radial energy
  have hint_rad : ∀ (Q R : ℝ), 0 < R →
      let g := fun ρ : ℝ => 4 * Real.pi * ρ ^ 2 * uStar *
        F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))
      let C_maj := 6 * Real.pi * uStar * K_vac r *
        (Q ^ 2 / (8 * Real.pi * uStar * K_vac r)) ^ (2 / 3 : ℝ)
      IntervalIntegrable g MeasureTheory.volume 0 R ∧
      (∫ ρ in (0 : ℝ)..R, g ρ) ≤ 3 * C_maj * R ^ (1 / 3 : ℝ) := by
    intro Q R hR g C_maj
    have henv := ks_envelope_deriv_concavity_convexity_and_screening hr hu
    have hF_cont : ContinuousOn (F_ks r) (Ici 0) := fun s hs => (henv.2.1 s hs).continuousWithinAt
    have hg_cont : ContinuousOn g (Ioi 0) := by
      have harg_cont : ContinuousOn (fun ρ : ℝ => (Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r)) (Ioi 0) :=
        ((continuousOn_const.div (continuousOn_pow 2) fun ρ hρ => (sq_pos_of_pos (Set.mem_Ioi.mp hρ)).ne').pow 2).div_const _
      have hcomp : ContinuousOn (fun ρ : ℝ => F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))) (Ioi 0) :=
        hF_cont.comp harg_cont fun ρ _ => Set.mem_Ici.mpr (by positivity [Real.pi_pos])
      exact (((continuousOn_const.mul (continuousOn_pow 2)).mul continuousOn_const).mul hcomp)
    have hg_meas : MeasureTheory.AEStronglyMeasurable g (MeasureTheory.volume.restrict (Set.uIoc 0 R)) :=
      (hg_cont.mono (by rw [Set.uIoc_of_le hR.le]; exact Set.Ioc_subset_Ioi_self)).aestronglyMeasurable
        measurableSet_uIoc
    have hg_bounds : ∀ ρ : ℝ, 0 < ρ → 0 ≤ g ρ ∧ g ρ ≤ C_maj * ρ ^ (-(2 / 3 : ℝ)) := by
      intro ρ hρ
      set sρ := (Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r)
      have hsρ : 0 ≤ sρ := by dsimp [sρ]; positivity [Real.pi_pos]
      have hF_nn : 0 ≤ F_ks r sρ := by
        have hlow := (hspec.1 sρ hsρ).2.2.2.2.2.2.2.1
        have h1p : 0 < 1 + sρ ^ (1 / 3 : ℝ) := by have := Real.rpow_nonneg hsρ (1 / 3 : ℝ); linarith
        have : 0 ≤ (2 * (K_vac r) ^ 2 / r) * (sρ / (1 + sρ ^ (1 / 3 : ℝ))) := by positivity
        linarith
      have hF_up := (hspec.1 sρ hsρ).2.2.2.2.2.2.2.2.2
      refine ⟨by dsimp [g]; positivity [Real.pi_pos], ?_⟩
      have hs_eq : sρ = (Q ^ 2 / (8 * Real.pi * uStar * K_vac r)) / ρ ^ 4 := by
        dsimp [sρ]; field_simp [hρ.ne', Real.pi_ne_zero, hu.ne', hk.ne']
      have hs23 : sρ ^ (2 / 3 : ℝ) = (Q ^ 2 / (8 * Real.pi * uStar * K_vac r)) ^ (2 / 3 : ℝ) / ρ ^ (8 / 3 : ℝ) := by
        rw [hs_eq, Real.div_rpow (by positivity [Real.pi_pos]) (pow_nonneg hρ.le 4)]
        have hρ83 : (ρ ^ 4) ^ (2 / 3 : ℝ) = ρ ^ (8 / 3 : ℝ) := by
          rw [← Real.rpow_natCast, ← Real.rpow_mul hρ.le]; norm_num
        rw [hρ83]
      have hρ_comb : ρ ^ 2 / ρ ^ (8 / 3 : ℝ) = ρ ^ (-(2 / 3 : ℝ)) := by
        have h2 : ρ ^ 2 = ρ ^ (2 : ℝ) := (Real.rpow_natCast ρ 2).symm
        rw [h2, ← Real.rpow_sub hρ]; norm_num
      calc g ρ = 4 * Real.pi * ρ ^ 2 * uStar * F_ks r sρ := rfl
        _ ≤ 4 * Real.pi * ρ ^ 2 * uStar * ((3 / 2 : ℝ) * K_vac r * sρ ^ (2 / 3 : ℝ)) :=
            mul_le_mul_of_nonneg_left hF_up (by positivity [Real.pi_pos])
        _ = 6 * Real.pi * uStar * K_vac r * (Q ^ 2 / (8 * Real.pi * uStar * K_vac r)) ^ (2 / 3 : ℝ) *
              (ρ ^ 2 / ρ ^ (8 / 3 : ℝ)) := by rw [hs23]; ring
        _ = C_maj * ρ ^ (-(2 / 3 : ℝ)) := by rw [hρ_comb]
    have hmaj_int : IntervalIntegrable (fun ρ : ℝ => C_maj * ρ ^ (-(2 / 3 : ℝ))) MeasureTheory.volume 0 R :=
      (intervalIntegral.intervalIntegrable_rpow' (by norm_num : -(1 : ℝ) < -(2 / 3 : ℝ))).const_mul C_maj
    have hg_int : IntervalIntegrable g MeasureTheory.volume 0 R := by
      refine hmaj_int.mono_fun' hg_meas ?_
      filter_upwards [MeasureTheory.ae_restrict_mem measurableSet_uIoc] with ρ hρ
      rw [Set.uIoc_of_le hR.le] at hρ
      rw [Real.norm_eq_abs, abs_of_nonneg (hg_bounds ρ hρ.1).1]
      exact (hg_bounds ρ hρ.1).2
    have hmaj_eval : ∫ ρ in (0 : ℝ)..R, C_maj * ρ ^ (-(2 / 3 : ℝ)) = 3 * C_maj * R ^ (1 / 3 : ℝ) := by
      rw [intervalIntegral.integral_const_mul]
      have hrp := integral_rpow (a := (0 : ℝ)) (b := R) (r := -(2 / 3 : ℝ)) (Or.inl (by norm_num))
      rw [hrp, Real.zero_rpow (by norm_num)]
      have h13 : -(2 / 3 : ℝ) + 1 = 1 / 3 := by norm_num
      rw [h13]; ring
    have hg_le : ∫ ρ in (0 : ℝ)..R, g ρ ≤ 3 * C_maj * R ^ (1 / 3 : ℝ) := by
      rw [← hmaj_eval]
      refine intervalIntegral.integral_mono_ae_restrict hR.le hg_int hmaj_int ?_
      filter_upwards [MeasureTheory.ae_restrict_mem measurableSet_Icc] with ρ hρ
      rcases hρ.1.eq_or_lt with rfl | hρ_pos
      · dsimp [g]; simp
      · exact (hg_bounds ρ hρ_pos).2
    exact ⟨hg_int, hg_le⟩
  -- 3b. Exact finite-radius Q^{3/2} radial energy scaling via change of variables ρ = √|Q| x
  have hscale_Q : ∀ (Q X : ℝ), Q ≠ 0 → 0 ≤ X →
      (∫ ρ in (0 : ℝ)..(Real.sqrt |Q| * X),
        4 * Real.pi * ρ ^ 2 * uStar *
          F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))) =
      |Q| ^ (3 / 2 : ℝ) *
        (∫ x in (0 : ℝ)..X,
          4 * Real.pi * x ^ 2 * uStar *
            F_ks r ((1 / x ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))) := by
    intro Q X hQ hX
    set s := Real.sqrt |Q|
    have hQpos : 0 < |Q| := abs_pos.mpr hQ
    have hs_pos : 0 < s := Real.sqrt_pos.mpr hQpos
    have hcomp := intervalIntegral.integral_comp_mul_left
      (fun ρ => 4 * Real.pi * ρ ^ 2 * uStar *
        F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r)))
      (a := (0 : ℝ)) (b := X) hs_pos.ne'
    simp only [mul_zero] at hcomp
    have hrew_sub : ∀ x : ℝ,
        4 * Real.pi * (s * x) ^ 2 * uStar *
          F_ks r ((Q / (s * x) ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r)) =
        |Q| * (4 * Real.pi * x ^ 2 * uStar *
          F_ks r ((1 / x ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))) := by
      intro x
      have hs2 : s ^ 2 = |Q| := Real.sq_sqrt hQpos.le
      have harg : (Q / (s * x) ^ 2) ^ 2 = (1 / x ^ 2) ^ 2 := by
        rw [mul_pow, hs2]
        by_cases hx : x = 0
        · subst hx; simp
        · have hQsq : Q ^ 2 = |Q| ^ 2 := (sq_abs Q).symm
          rw [div_pow, div_pow, mul_pow, hQsq]
          field_simp [hQpos.ne', hx]
      rw [harg, mul_pow, hs2]; ring
    have h32 : s * |Q| = |Q| ^ (3 / 2 : ℝ) := by
      dsimp [s]
      rw [Real.sqrt_eq_rpow]
      conv_lhs => arg 2; rw [(Real.rpow_one |Q|).symm]
      rw [← Real.rpow_add hQpos]; norm_num
    have hmul : ∫ ρ in (0 : ℝ)..(s * X),
        4 * Real.pi * ρ ^ 2 * uStar *
          F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r)) =
        s * ∫ x in (0 : ℝ)..X,
          4 * Real.pi * (s * x) ^ 2 * uStar *
            F_ks r ((Q / (s * x) ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r)) := by
      have h1 := congrArg (fun z => s * z) hcomp
      simp only [smul_eq_mul] at h1
      rw [← mul_assoc, mul_inv_cancel₀ hs_pos.ne', one_mul] at h1
      exact h1.symm
    rw [hmul]
    simp_rw [hrew_sub]
    rw [intervalIntegral.integral_const_mul, ← mul_assoc, h32]
  -- 4. Living CLR drift mobility form, repulsion, opposing initial sign & exact Lyapunov descent
  have hmob : ∀ (s K : ℝ), 0 < K →
      ksClrDrift η r s K = -(η * R_plus K) * ksStatFunc r s K := by
    intro s K hK
    unfold ksClrDrift ksStatFunc
    rw [phiPlusSlope_pos_eq r hK]
    have hRK : 0 < R_plus K := (R_plus_bounds hK).1
    field_simp [hr0.ne', hRK.ne']
    ring
  have hrepel : ∀ (s K : ℝ), 0 ≤ s → 0 < K → K < K_vac r → 0 < ksClrDrift η r s K := by
    intro s K hs hK hKlt
    rw [hmob s K hK]
    have hRK : 0 < R_plus K := (R_plus_bounds hK).1
    have hsl : phiPlusSlope r K < 1 := by
      rw [← hslope_k]
      exact phiPlusSlope_strictMonoOn hr0 hK.le hk.le hKlt
    have hst_neg : ksStatFunc r s K < 0 := by
      unfold ksStatFunc
      have hnn : 0 ≤ (K_vac r) ^ 2 * s / K ^ 2 := by positivity
      linarith
    nlinarith [mul_pos hη hRK]
  have hinit : ∀ (s : ℝ),
      ksClrDrift η r s (K_vac r) = η * R_plus (K_vac r) * s ∧
      (0 < s → 0 < ksClrDrift η r s (K_vac r)) := by
    intro s
    have heq : ksClrDrift η r s (K_vac r) = η * R_plus (K_vac r) * s := by
      rw [hmob s (K_vac r) hk]
      unfold ksStatFunc
      rw [hslope_k]
      field_simp [hk.ne']; ring
    refine ⟨heq, fun hs => ?_⟩
    rw [heq]
    exact mul_pos (mul_pos hη (R_plus_bounds hk).1) hs
  refine ⟨hfield, hint_pot, ⟨hint_rad, hscale_Q⟩, hmob, hrepel, hinit, ?_⟩
  intro E _ a ha f K t₀ hKp hKode s_e
  have hedge_deriv : ∀ e : E,
      HasDerivAt (fun τ => 2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e τ) +
          a ^ 3 * uStar * g_vac r (K e τ))
        (-(a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2)) t₀ := by
    intro e
    have hKe : 0 < K e t₀ := hKp e
    have hpsi : HasDerivAt (ksBondFreeEnergy r (s_e e)) (ksStatFunc r (s_e e) (K e t₀)) (K e t₀) := by
      have h1_raw := (hasDerivAt_inv hKe.ne').const_mul ((K_vac r) ^ 2 * s_e e)
      have h1_fn : (fun y => (K_vac r) ^ 2 * s_e e * y⁻¹) = fun y => (K_vac r) ^ 2 * s_e e / y := by
        ext y; ring
      rw [h1_fn] at h1_raw
      have h1 : HasDerivAt (fun y => (K_vac r) ^ 2 * s_e e / y)
          (-((K_vac r) ^ 2 * s_e e / (K e t₀) ^ 2)) (K e t₀) := by
        convert h1_raw using 1; ring
      have h2 : HasDerivAt (g_vac r) (phiPlusSlope r (K e t₀) - 1) (K e t₀) := by
        unfold g_vac bondFreeEnergy
        simpa using ((phiPlus_hasDerivAt hr0 hKe).sub ((hasDerivAt_id (K e t₀)).const_mul 1)).sub_const (e_vac r)
      convert h1.add h2 using 1
      unfold ksStatFunc; ring
    have hcomp := (hpsi.comp t₀ (hKode e)).const_mul (a ^ 3 * uStar)
    have heq_fn : (fun τ => a ^ 3 * uStar * (ksBondFreeEnergy r (s_e e) ∘ K e) τ) =
        (fun τ => 2 * Real.pi * K_vac r * (f e) ^ 2 / (a * K e τ) + a ^ 3 * uStar * g_vac r (K e τ)) := by
      ext τ
      exact ksBondFreeEnergy_eq_edge ha hu hk
    rw [heq_fn] at hcomp
    convert hcomp using 1
    rw [hmob (s_e e) (K e t₀) hKe]; ring
  have hsum_d := HasDerivAt.fun_sum (u := Finset.univ) fun e _ => hedge_deriv e
  have hsum_neg : ∑ e : E, (-(a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2)) =
      -∑ e : E, a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2 := by
    rw [Finset.sum_neg_distrib]
  rw [hsum_neg] at hsum_d
  have hnn_term : ∀ e : E, 0 ≤ a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2 := by
    intro e
    have hRp := (R_plus_bounds (hKp e)).1
    positivity
  refine ⟨hsum_d, neg_nonpos.mpr (Finset.sum_nonneg fun e _ => hnn_term e), ?_⟩
  rintro ⟨e₀, hne₀⟩
  have hs0 : 0 ≤ s_e e₀ := by dsimp [s_e]; unfold edgeStrain; positivity [Real.pi_pos]
  have hst_ne : ksStatFunc r (s_e e₀) (K e₀ t₀) ≠ 0 := by
    intro h0
    have hu_eq := (ks_equil_existsUnique hr hs0).unique ⟨hKp e₀, h0⟩
      ⟨(hspec.1 (s_e e₀) hs0).1, (hspec.1 (s_e e₀) hs0).2.1⟩
    exact hne₀ hu_eq
  have hpos₀ : 0 < a ^ 3 * uStar * η * R_plus (K e₀ t₀) * (ksStatFunc r (s_e e₀) (K e₀ t₀)) ^ 2 := by
    have hRp := (R_plus_bounds (hKp e₀)).1
    have hsq := sq_pos_of_ne_zero hst_ne
    positivity
  have hsum_pos := Finset.sum_pos' (fun e _ => hnn_term e) ⟨e₀, Finset.mem_univ e₀, hpos₀⟩
  linarith

/-- **HEADLINE PART 2 (`.mathematics`) — FIXED-DISPLACEMENT KOGUT–SUSSKIND DUAL LIVING
ELECTROSTATICS & COMPLETE DESTRUCTION OF NO-GO WALL #2:**
consolidates all Part 2 theorems into one registered headline declaration. -/
theorem ks_fixed_displacement_dual_electrostatics_and_anti_collapse_law {r uStar η : ℝ}
    (hr : 4 < r) (hu : 0 < uStar) (hη : 0 < η) :
    (∀ s : ℝ, 0 ≤ s →
      K_vac r * max 1 (s ^ (1 / 3 : ℝ)) ≤ K_ks r s ∧
      K_ks r s ≤ (r / 2) * (1 + s ^ (1 / 3 : ℝ)) ∧
      (2 * (K_vac r) ^ 2 / r) * (s / (1 + s ^ (1 / 3 : ℝ))) ≤ F_ks r s ∧
      F_ks r s ≤ K_vac r * s ∧
      F_ks r s ≤ (3 / 2 : ℝ) * K_vac r * s ^ (2 / 3 : ℝ)) ∧
    (∀ D : ℝ,
      let k := K_vac r
      let sD := D ^ 2 / (8 * Real.pi * uStar * k)
      let Estar := k * D / K_ks r sD
      (∀ E : ℝ, D * E / (4 * Real.pi) + uStar * E_clr r (-(E ^ 2 / (8 * Real.pi * uStar * k))) ≤
          uStar * F_ks r sD) ∧
      (D * Estar / (4 * Real.pi) + uStar * E_clr r (-(Estar ^ 2 / (8 * Real.pi * uStar * k))) =
          uStar * F_ks r sD)) ∧
    (∀ {V E : Type} [Fintype E] [DecidableEq V] (src dst : E → V) {a : ℝ}, 0 < a →
      (∀ (f₁ f₂ K₁ K₂ : E → ℝ) (t : ℝ),
        (∀ e, 0 < K₁ e) → (∀ e, 0 < K₂ e) → 0 < t → t < 1 → (f₁ ≠ f₂ ∨ K₁ ≠ K₂) →
        ksGraphEnergy r a uStar (fun e => (1 - t) * f₁ e + t * f₂ e)
          (fun e => (1 - t) * K₁ e + t * K₂ e) <
        (1 - t) * ksGraphEnergy r a uStar f₁ K₁ + t * ksGraphEnergy r a uStar f₂ K₂) ∧
      (∀ (q : V → ℝ), (∃ f₀ : E → ℝ, ∀ x, graphDiv src dst f₀ x = q x) →
        ∃! p : (E → ℝ) × (E → ℝ),
          (∀ x, graphDiv src dst p.1 x = q x) ∧
          (∀ e, 0 < p.2 e) ∧
          (∀ f K : E → ℝ, (∀ x, graphDiv src dst f x = q x) → (∀ e, 0 < K e) →
            ksGraphEnergy r a uStar p.1 p.2 ≤ ksGraphEnergy r a uStar f K) ∧
          (∀ e, K_vac r ≤ p.2 e ∧ p.2 e = K_ks r (edgeStrain a uStar (K_vac r) (p.1 e))))) ∧
    ((∀ s : ℝ, 0 ≤ s → HasDerivWithinAt (F_ks r) ((K_vac r) ^ 2 / K_ks r s) (Ici 0) s) ∧
     StrictConcaveOn ℝ (Ici 0) (F_ks r) ∧
     StrictConvexOn ℝ Set.univ (h_ks r uStar) ∧
     StrictMonoOn (ksSofteningExcess r) (Ici 0) ∧
     (∀ {E : Type} [Fintype E] (w s_nuc s_tot : E → ℝ),
       (∀ e, 0 ≤ w e) → (∀ e, 0 ≤ s_tot e) → (∀ e, s_tot e ≤ s_nuc e) →
       0 ≤ ∑ e : E, w e * uStar * (ksSofteningExcess r (s_nuc e) - ksSofteningExcess r (s_tot e)) ∧
       ((∃ e : E, 0 < w e ∧ s_tot e < s_nuc e) →
         0 < ∑ e : E, w e * uStar * (ksSofteningExcess r (s_nuc e) - ksSofteningExcess r (s_tot e))))) ∧
    ((∀ {E : Type} [Fintype E] [DecidableEq E] {m : ℕ} {a A d Q : ℝ},
        0 < a → 0 < A → 0 < d → ∀ (C : Fin m → Finset E),
        (∀ j, (C j).Nonempty) → (∀ j₁ j₂, j₁ ≠ j₂ → Disjoint (C j₁) (C j₂)) →
        (∀ j, ((C j).card : ℝ) * a ^ 2 ≤ A) → d ≤ (m : ℝ) * a →
        ∀ (σ : Fin m → E → ℝ) (f K : E → ℝ),
        (∀ j, ∀ e ∈ C j, |σ j e| ≤ 1) → (∀ j, |Q| ≤ |∑ e ∈ C j, σ j e * f e|) →
        (∀ e, 0 < K e) →
        d * A * h_ks r uStar (Q / A) ≤ ksGraphEnergy r a uStar f K ∧
        (Q ≠ 0 → 0 < d * A * h_ks r uStar (Q / A))) ∧
      (∀ {E : Type} [Fintype E] {a d Q : ℝ}, 0 < a → 0 < d → Q ≠ 0 →
        ∀ (S : Finset E), d ≤ (S.card : ℝ) * a → ∀ (f K : E → ℝ),
        (∀ e ∈ S, |Q| ≤ |f e|) → (∀ e, 0 < K e) →
        d * (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
          (a ^ 2 + (2 * Real.pi * Q ^ 2 / (uStar * K_vac r)) ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)) ≤
          ksGraphEnergy r a uStar f K) ∧
      (∀ {d Q : ℝ}, 0 < d → Q ≠ 0 →
        Tendsto (fun a : ℝ =>
          d * (2 * (K_vac r) ^ 2 / r) * (2 * Real.pi * Q ^ 2 / K_vac r) /
            (a ^ 2 + (2 * Real.pi * Q ^ 2 / (uStar * K_vac r)) ^ (1 / 3 : ℝ) * a ^ (2 / 3 : ℝ)))
          (nhdsWithin 0 (Ioi 0)) atTop)) ∧
    ((∀ D : ℝ,
        |E_ks_field r uStar D| ≤ |D| ∧
        |E_ks_field r uStar D| ≤ (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * |D| ^ (1 / 3 : ℝ)) ∧
     (∀ (Q R : ℝ), 0 < R →
        ∫ ρ in (0 : ℝ)..R, (8 * Real.pi * uStar * K_vac r) ^ (1 / 3 : ℝ) * (|Q| / ρ ^ 2) ^ (1 / 3 : ℝ) =
          3 * (8 * Real.pi * uStar * K_vac r * |Q|) ^ (1 / 3 : ℝ) * R ^ (1 / 3 : ℝ)) ∧
     (∀ (Q R : ℝ), 0 < R →
        let g := fun ρ : ℝ => 4 * Real.pi * ρ ^ 2 * uStar *
          F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))
        let C_maj := 6 * Real.pi * uStar * K_vac r *
          (Q ^ 2 / (8 * Real.pi * uStar * K_vac r)) ^ (2 / 3 : ℝ)
        IntervalIntegrable g MeasureTheory.volume 0 R ∧
        (∫ ρ in (0 : ℝ)..R, g ρ) ≤ 3 * C_maj * R ^ (1 / 3 : ℝ)) ∧
     (∀ (Q X : ℝ), Q ≠ 0 → 0 ≤ X →
        (∫ ρ in (0 : ℝ)..(Real.sqrt |Q| * X),
          4 * Real.pi * ρ ^ 2 * uStar *
            F_ks r ((Q / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r))) =
        |Q| ^ (3 / 2 : ℝ) *
          (∫ x in (0 : ℝ)..X,
            4 * Real.pi * x ^ 2 * uStar *
              F_ks r ((1 / x ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r)))) ∧
     (∀ s K : ℝ, 0 ≤ s → 0 < K → K < K_vac r → 0 < ksClrDrift η r s K) ∧
     (∀ s : ℝ, ksClrDrift η r s (K_vac r) = η * R_plus (K_vac r) * s) ∧
     (∀ {E : Type} [Fintype E] {a : ℝ}, 0 < a → ∀ (f : E → ℝ) (K : E → ℝ → ℝ) (t₀ : ℝ),
        (∀ e, 0 < K e t₀) →
        (∀ e, HasDerivAt (K e) (ksClrDrift η r (edgeStrain a uStar (K_vac r) (f e)) (K e t₀)) t₀) →
        let s_e := fun e => edgeStrain a uStar (K_vac r) (f e)
        HasDerivAt (fun τ => ksGraphEnergy r a uStar f (fun e => K e τ))
          (-∑ e : E, a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2) t₀ ∧
        -∑ e : E, a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2 ≤ 0 ∧
        ((∃ e : E, K e t₀ ≠ K_ks r (s_e e)) →
          -∑ e : E, a ^ 3 * uStar * η * R_plus (K e t₀) * (ksStatFunc r (s_e e) (K e t₀)) ^ 2 < 0))) := by
  have h1 := K_ks_and_F_ks_spec_and_sandwich hr
  have h3 := ks_envelope_deriv_concavity_convexity_and_screening hr hu
  have h4 := ks_jensen_disjoint_cut_lower_bound_and_filament_blowup hr hu
  have h5 := ks_point_charge_finiteness_and_living_clr_lyapunov hr hu hη
  refine ⟨fun s hs => let h := h1.1 s hs; ⟨h.2.2.2.2.2.1, h.2.2.2.2.2.2.1, h.2.2.2.2.2.2.2.1,
      h.2.2.2.2.2.2.2.2.1, h.2.2.2.2.2.2.2.2.2⟩,
    fun D => let h := ks_exact_negative_strain_dual hr hu D; ⟨h.1, h.2.2⟩,
    fun {V E} _ _ src dst {a} ha => ks_graph_strict_joint_convexity_and_unique_min src dst hr ha hu,
    ⟨h3.2.1, h3.2.2.2.1, h3.2.2.2.2.2.2.1, h3.2.2.2.2.1, h3.2.2.2.2.2.1⟩,
    ⟨h4.2.1, h4.2.2.1, h4.2.2.2⟩,
    ⟨h5.1, h5.2.1, h5.2.2.1.1, h5.2.2.1.2, h5.2.2.2.2.1, fun s => (h5.2.2.2.2.2.1 s).1, h5.2.2.2.2.2.2⟩⟩

end FixedDisplacementKogutSusskindElectrostatics

/-! ##########################################################################################
    PART 3 — CONDITIONAL SKYRMION SYMMETRY–COULOMB VALLEY MINIMIZER & NONLINEAR KS
    NUCLEAR-SENSITIVITY BOUND (`|ΔE_N| ≤ N (δ_X2C + δ_pol)`)
    ########################################################################################## -/

section SkyrmionValleyAndNonlinearNuclearSensitivity

/-- Continuous fixed-`Z` isospin-symmetry + Maxwell-Coulomb stability functional
`E_stab(c_s, c_C, Z, B) = c_s (B - 2 Z)² / B + c_C Z² B^{-1/3}` for `B > 0`. -/
def skyrmionValleyEnergy (c_s c_C Z B : ℝ) : ℝ :=
  c_s * (B - 2 * Z) ^ 2 / B + c_C * Z ^ 2 * B ^ (-(1 / 3 : ℝ))

/-- Polynomial cube-root formulation `x ↦ x⁶ / (4 + β x²)` (`x = B^{1/3}`, `β = c_C / (3 c_s)`). -/
def valleyRatioPoly (β x : ℝ) : ℝ := x ^ 6 / (4 + β * x ^ 2)

/-- **Conditional Skyrmion Symmetry–Coulomb Valley Minimizer (`x = B^{1/3}` Formulation):**
for any `c_s > 0, c_C > 0` (`β = c_C / (3 c_s)`):
1. For EVERY `Z > 0`, there exists a UNIQUE `B_*(Z) > 0` minimizing `skyrmionValleyEnergy c_s c_C Z`
   on `(0, ∞)`, satisfying `2 Z < B_*(Z)` and the exact polynomial equation `x^6 = Z^2 (4 + β x^2)`
   for `x = B_*(Z)^{1/3}`;
2. `B_*(Z)` is strictly increasing in `Z > 0`;
3. The neutron-excess ratio `B_*(Z) / (2 Z) = √(1 + β B_*(Z)^{2/3} / 4) > 1` is strictly increasing
   in `Z > 0`. -/
theorem skyrmion_symmetry_coulomb_valley_law {c_s c_C : ℝ} (hcs : 0 < c_s) (hcC : 0 < c_C) :
    let β := c_C / (3 * c_s)
    (∀ Z : ℝ, 0 < Z →
      ∃! x : ℝ, 0 < x ∧ x ^ 6 = Z ^ 2 * (4 + β * x ^ 2) ∧
        2 * Z < x ^ 3 ∧
        (∀ B : ℝ, 0 < B → B ≠ x ^ 3 →
          skyrmionValleyEnergy c_s c_C Z (x ^ 3) < skyrmionValleyEnergy c_s c_C Z B)) ∧
    (∀ Z₁ Z₂ x₁ x₂ : ℝ, 0 < Z₁ → Z₁ < Z₂ → 0 < x₁ → 0 < x₂ →
      x₁ ^ 6 = Z₁ ^ 2 * (4 + β * x₁ ^ 2) → x₂ ^ 6 = Z₂ ^ 2 * (4 + β * x₂ ^ 2) →
      x₁ ^ 3 < x₂ ^ 3 ∧
      x₁ ^ 3 / (2 * Z₁) = Real.sqrt (1 + β * x₁ ^ 2 / 4) ∧
      x₁ ^ 3 / (2 * Z₁) < x₂ ^ 3 / (2 * Z₂)) := by
  intro β
  have hβ : 0 < β := by dsimp [β]; positivity
  -- Strictly increasing polynomial ratio x ↦ x^6 / (4 + β x^2) on (0, ∞)
  have hpoly_mono : StrictMonoOn (valleyRatioPoly β) (Ioi 0) := by
    intro a ha b hb hab
    have ha0 : 0 < a := mem_Ioi.mp ha
    have hb0 : 0 < b := mem_Ioi.mp hb
    have hda : 0 < 4 + β * a ^ 2 := by positivity
    have hdb : 0 < 4 + β * b ^ 2 := by positivity
    unfold valleyRatioPoly
    rw [div_lt_div_iff₀ hda hdb]
    have hdiff : b ^ 6 * (4 + β * a ^ 2) - a ^ 6 * (4 + β * b ^ 2) =
        (b ^ 2 - a ^ 2) * (4 * (b ^ 4 + b ^ 2 * a ^ 2 + a ^ 4) + β * a ^ 2 * b ^ 2 * (b ^ 2 + a ^ 2)) := by
      ring
    have h1 : 0 < b ^ 2 - a ^ 2 := sub_pos.mpr (sq_lt_sq' (by linarith) hab)
    have h2 : 0 < 4 * (b ^ 4 + b ^ 2 * a ^ 2 + a ^ 4) + β * a ^ 2 * b ^ 2 * (b ^ 2 + a ^ 2) := by
      positivity
    nlinarith
  -- Derivative of E(B) = c_s (1 - 4 Z² / B²) - (c_C / 3) Z² B^{-4/3} = (c_s / x⁶)(x⁶ - Z²(4 + β x²))
  have hE_deriv : ∀ (Z B : ℝ), 0 < B →
      HasDerivAt (skyrmionValleyEnergy c_s c_C Z)
        (c_s * (1 - 4 * Z ^ 2 / B ^ 2) - (c_C / 3) * Z ^ 2 * B ^ (-(4 / 3 : ℝ))) B := by
    intro Z B hB
    have hev : (fun t : ℝ => c_s * (t - 2 * Z) ^ 2 / t) =ᶠ[nhds B]
        (fun t : ℝ => c_s * t - 4 * c_s * Z + 4 * c_s * Z ^ 2 * t⁻¹) := by
      filter_upwards [Ioi_mem_nhds hB] with t ht
      field_simp [(mem_Ioi.mp ht).ne']; ring
    have hd1 : HasDerivAt (fun t : ℝ => c_s * (t - 2 * Z) ^ 2 / t)
        (c_s * (1 - 4 * Z ^ 2 / B ^ 2)) B := by
      have hd1_rhs : HasDerivAt (fun t : ℝ => c_s * t - 4 * c_s * Z + 4 * c_s * Z ^ 2 * t⁻¹)
          (c_s * (1 - 4 * Z ^ 2 / B ^ 2)) B := by
        have h1 := ((hasDerivAt_id' B).const_mul c_s).sub_const (4 * c_s * Z)
        have h2 := (hasDerivAt_inv hB.ne').const_mul (4 * c_s * Z ^ 2)
        convert h1.add h2 using 1
        field_simp [hB.ne']; ring
      exact hd1_rhs.congr_of_eventuallyEq hev
    have hd2 : HasDerivAt (fun t : ℝ => c_C * Z ^ 2 * t ^ (-(1 / 3 : ℝ)))
        (-(c_C / 3) * Z ^ 2 * B ^ (-(4 / 3 : ℝ))) B := by
      have hrp := (Real.hasDerivAt_rpow_const (p := -(1 / 3 : ℝ)) (Or.inl hB.ne')).const_mul (c_C * Z ^ 2)
      convert hrp using 1
      norm_num; ring
    unfold skyrmionValleyEnergy
    convert hd1.add hd2 using 1
    ring
  -- Sign of E'(B) matches sign of B^{2} - Z² (4 + β B^{2/3})
  have hderiv_sign : ∀ (Z x : ℝ), 0 < x →
      c_s * (1 - 4 * Z ^ 2 / (x ^ 3) ^ 2) - (c_C / 3) * Z ^ 2 * (x ^ 3) ^ (-(4 / 3 : ℝ)) =
        (c_s / x ^ 6) * (x ^ 6 - Z ^ 2 * (4 + β * x ^ 2)) := by
    intro Z x hx
    have hpow : (x ^ 3) ^ (-(4 / 3 : ℝ)) = x ^ (-(4 : ℝ)) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hx.le]; norm_num
    have hneg4 : x ^ (-(4 : ℝ)) = 1 / x ^ 4 := by
      rw [Real.rpow_neg hx.le, one_div]; norm_cast
    rw [hpow, hneg4]
    dsimp [β]
    field_simp [hx.ne', hcs.ne']
    ring
  constructor
  · intro Z hZ
    -- IVT on [x_lo, x_hi] with x_lo = (2 Z)^{1/3} and large x_hi
    set x_lo := (2 * Z) ^ (1 / 3 : ℝ)
    have hxlo_pos : 0 < x_lo := Real.rpow_pos_of_pos (by linarith) _
    have hxlo3 : x_lo ^ 3 = 2 * Z := by
      dsimp [x_lo]; rw [← Real.rpow_natCast, ← Real.rpow_mul (by linarith)]; norm_num
    have hval_lo : valleyRatioPoly β x_lo < Z ^ 2 := by
      unfold valleyRatioPoly
      rw [div_lt_iff₀ (by positivity)]
      have hxlo6 : x_lo ^ 6 = 4 * Z ^ 2 := by
        calc x_lo ^ 6 = (x_lo ^ 3) ^ 2 := by ring
          _ = (2 * Z) ^ 2 := by rw [hxlo3]
          _ = 4 * Z ^ 2 := by ring
      rw [hxlo6]
      have : 0 < Z ^ 2 * (β * x_lo ^ 2) := by positivity
      linarith
    set x_hi := max (x_lo + 1) (max (2 * Z) (Real.sqrt (β * Z ^ 2 + 4 * Z ^ 2 + 1) + 1))
    have hxhi_gt : x_lo < x_hi := lt_of_lt_of_le (by linarith) (le_max_left _ _)
    have hxhi_pos : 0 < x_hi := lt_trans hxlo_pos hxhi_gt
    have hval_hi : Z ^ 2 < valleyRatioPoly β x_hi := by
      unfold valleyRatioPoly
      rw [lt_div_iff₀ (by positivity)]
      have hsq_nn : 0 ≤ Real.sqrt (β * Z ^ 2 + 4 * Z ^ 2 + 1) := Real.sqrt_nonneg _
      have hle_right : Real.sqrt (β * Z ^ 2 + 4 * Z ^ 2 + 1) + 1 ≤ x_hi :=
        le_trans (le_max_right _ _) (le_max_right _ _)
      have h1 : 1 < x_hi := by
        have hsq_pos : 0 < Real.sqrt (β * Z ^ 2 + 4 * Z ^ 2 + 1) :=
          Real.sqrt_pos.mpr (by positivity)
        linarith
      have h2 : Real.sqrt (β * Z ^ 2 + 4 * Z ^ 2 + 1) < x_hi := by linarith
      have hsq_hi : β * Z ^ 2 + 4 * Z ^ 2 + 1 < x_hi ^ 2 := by
        calc β * Z ^ 2 + 4 * Z ^ 2 + 1
            = (Real.sqrt (β * Z ^ 2 + 4 * Z ^ 2 + 1)) ^ 2 := (Real.sq_sqrt (by positivity)).symm
          _ < x_hi ^ 2 := sq_lt_sq' (by linarith) h2
      have h1sq : 1 < x_hi ^ 2 := by nlinarith
      have hx4 : x_hi ^ 2 < x_hi ^ 4 := by nlinarith [sq_pos_of_pos hxhi_pos]
      have h6 : x_hi ^ 6 = x_hi ^ 4 * x_hi ^ 2 := by ring
      nlinarith
    have hcont : ContinuousOn (valleyRatioPoly β) (Icc x_lo x_hi) := by
      unfold valleyRatioPoly
      exact (continuousOn_pow 6).div
        (continuousOn_const.add (continuousOn_const.mul (continuousOn_pow 2)))
        (fun x _ => (show 0 < 4 + β * x ^ 2 by positivity).ne')
    obtain ⟨x₀, hx₀mem, hx₀eq⟩ := intermediate_value_Icc hxhi_gt.le hcont ⟨hval_lo.le, hval_hi.le⟩
    have hx₀_pos : 0 < x₀ := lt_of_lt_of_le hxlo_pos hx₀mem.1
    have hx₀_eq6 : x₀ ^ 6 = Z ^ 2 * (4 + β * x₀ ^ 2) := by
      unfold valleyRatioPoly at hx₀eq
      exact (div_eq_iff (show 0 < 4 + β * x₀ ^ 2 by positivity).ne').mp hx₀eq
    have hx₀_gt_lo : x_lo < x₀ := by
      rcases hx₀mem.1.eq_or_lt with rfl | hlt
      · exfalso; linarith
      · exact hlt
    have hB0_gt : 2 * Z < x₀ ^ 3 := by
      rw [← hxlo3]
      exact pow_lt_pow_left₀ hx₀_gt_lo hxlo_pos.le (by norm_num)
    -- Strict global minimum on (0, ∞) via MVT and sign of E'(B)
    have hmin : ∀ B : ℝ, 0 < B → B ≠ x₀ ^ 3 →
        skyrmionValleyEnergy c_s c_C Z (x₀ ^ 3) < skyrmionValleyEnergy c_s c_C Z B := by
      intro B hB hne
      have hB0 : 0 < x₀ ^ 3 := pow_pos hx₀_pos 3
      rcases lt_or_gt_of_ne hne with hlt | hgt
      · obtain ⟨c, hc, hmvt⟩ := exists_hasDerivAt_eq_slope (skyrmionValleyEnergy c_s c_C Z)
          (fun t => c_s * (1 - 4 * Z ^ 2 / t ^ 2) - (c_C / 3) * Z ^ 2 * t ^ (-(4 / 3 : ℝ))) hlt
          (fun t ht => (hE_deriv Z t (lt_of_lt_of_le hB ht.1)).continuousAt.continuousWithinAt)
          (fun t ht => hE_deriv Z t (lt_trans hB ht.1))
        have hc_pos : 0 < c := lt_trans hB hc.1
        set xc := c ^ (1 / 3 : ℝ)
        have hxc_pos : 0 < xc := Real.rpow_pos_of_pos hc_pos _
        have hxc3 : xc ^ 3 = c := by
          dsimp [xc]; rw [← Real.rpow_natCast, ← Real.rpow_mul hc_pos.le]; norm_num
        have hxc_lt : xc < x₀ := by
          by_contra hge; push Not at hge
          have : x₀ ^ 3 ≤ xc ^ 3 := pow_le_pow_left₀ hx₀_pos.le hge 3
          linarith [hc.2]
        have hpol_lt : valleyRatioPoly β xc < Z ^ 2 := by
          rw [← hx₀eq]; exact hpoly_mono hxc_pos hx₀_pos hxc_lt
        have hnum_neg : xc ^ 6 - Z ^ 2 * (4 + β * xc ^ 2) < 0 := by
          unfold valleyRatioPoly at hpol_lt
          have := (div_lt_iff₀ (show 0 < 4 + β * xc ^ 2 by positivity)).mp hpol_lt
          linarith
        have hderiv_neg : c_s * (1 - 4 * Z ^ 2 / c ^ 2) - (c_C / 3) * Z ^ 2 * c ^ (-(4 / 3 : ℝ)) < 0 := by
          rw [← hxc3, hderiv_sign Z xc hxc_pos]
          exact mul_neg_of_pos_of_neg (by positivity) hnum_neg
        have hpos_diff : 0 < x₀ ^ 3 - B := by linarith
        have heq_mvt : (c_s * (1 - 4 * Z ^ 2 / c ^ 2) - (c_C / 3) * Z ^ 2 * c ^ (-(4 / 3 : ℝ))) *
            (x₀ ^ 3 - B) = skyrmionValleyEnergy c_s c_C Z (x₀ ^ 3) - skyrmionValleyEnergy c_s c_C Z B :=
          (eq_div_iff hpos_diff.ne').mp hmvt
        nlinarith
      · obtain ⟨c, hc, hmvt⟩ := exists_hasDerivAt_eq_slope (skyrmionValleyEnergy c_s c_C Z)
          (fun t => c_s * (1 - 4 * Z ^ 2 / t ^ 2) - (c_C / 3) * Z ^ 2 * t ^ (-(4 / 3 : ℝ))) hgt
          (fun t ht => (hE_deriv Z t (lt_of_lt_of_le hB0 ht.1)).continuousAt.continuousWithinAt)
          (fun t ht => hE_deriv Z t (lt_trans hB0 ht.1))
        have hc_pos : 0 < c := lt_trans hB0 hc.1
        set xc := c ^ (1 / 3 : ℝ)
        have hxc_pos : 0 < xc := Real.rpow_pos_of_pos hc_pos _
        have hxc3 : xc ^ 3 = c := by
          dsimp [xc]; rw [← Real.rpow_natCast, ← Real.rpow_mul hc_pos.le]; norm_num
        have hxc_gt : x₀ < xc := by
          by_contra hle; push Not at hle
          have : xc ^ 3 ≤ x₀ ^ 3 := pow_le_pow_left₀ hxc_pos.le hle 3
          linarith [hc.1]
        have hpol_gt : Z ^ 2 < valleyRatioPoly β xc := by
          rw [← hx₀eq]; exact hpoly_mono hx₀_pos hxc_pos hxc_gt
        have hnum_pos : 0 < xc ^ 6 - Z ^ 2 * (4 + β * xc ^ 2) := by
          unfold valleyRatioPoly at hpol_gt
          have := (lt_div_iff₀ (show 0 < 4 + β * xc ^ 2 by positivity)).mp hpol_gt
          linarith
        have hderiv_pos : 0 < c_s * (1 - 4 * Z ^ 2 / c ^ 2) - (c_C / 3) * Z ^ 2 * c ^ (-(4 / 3 : ℝ)) := by
          rw [← hxc3, hderiv_sign Z xc hxc_pos]
          exact mul_pos (by positivity) hnum_pos
        have hpos_diff : 0 < B - x₀ ^ 3 := by linarith
        have heq_mvt : (c_s * (1 - 4 * Z ^ 2 / c ^ 2) - (c_C / 3) * Z ^ 2 * c ^ (-(4 / 3 : ℝ))) *
            (B - x₀ ^ 3) = skyrmionValleyEnergy c_s c_C Z B - skyrmionValleyEnergy c_s c_C Z (x₀ ^ 3) :=
          (eq_div_iff hpos_diff.ne').mp hmvt
        nlinarith
    refine ⟨x₀, ⟨hx₀_pos, hx₀_eq6, hB0_gt, hmin⟩, ?_⟩
    intro x₁ ⟨hx₁_pos, hx₁_eq6, _, _⟩
    have h1 : valleyRatioPoly β x₁ = valleyRatioPoly β x₀ := by
      unfold valleyRatioPoly
      rw [hx₁_eq6, hx₀_eq6]
      field_simp [(show 0 < 4 + β * x₁ ^ 2 by positivity).ne',
        (show 0 < 4 + β * x₀ ^ 2 by positivity).ne']
    exact hpoly_mono.injOn hx₁_pos hx₀_pos h1
  · intro Z₁ Z₂ x₁ x₂ hZ₁ hZ12 hx₁ hx₂ heq1 heq2
    have hZ₂ : 0 < Z₂ := lt_trans hZ₁ hZ12
    have hp1 : valleyRatioPoly β x₁ = Z₁ ^ 2 := by
      unfold valleyRatioPoly; rw [heq1]; field_simp [(show 0 < 4 + β * x₁ ^ 2 by positivity).ne']
    have hp2 : valleyRatioPoly β x₂ = Z₂ ^ 2 := by
      unfold valleyRatioPoly; rw [heq2]; field_simp [(show 0 < 4 + β * x₂ ^ 2 by positivity).ne']
    have hx12 : x₁ < x₂ := by
      by_contra hge; push Not at hge
      have hle := hpoly_mono.monotoneOn hx₂ hx₁ hge
      rw [hp1, hp2] at hle
      have hsq : Z₁ ^ 2 < Z₂ ^ 2 := sq_lt_sq' (by linarith) hZ12
      linarith
    have hB12 : x₁ ^ 3 < x₂ ^ 3 := pow_lt_pow_left₀ hx12 hx₁.le (by norm_num)
    have hrat1 : x₁ ^ 3 / (2 * Z₁) = Real.sqrt (1 + β * x₁ ^ 2 / 4) := by
      have hsq : (x₁ ^ 3 / (2 * Z₁)) ^ 2 = 1 + β * x₁ ^ 2 / 4 := by
        rw [div_pow]; have h6 : (x₁ ^ 3) ^ 2 = x₁ ^ 6 := by ring
        rw [h6, heq1]; field_simp [hZ₁.ne']; ring
      rw [← hsq, Real.sqrt_sq (by positivity)]
    have hrat2 : x₂ ^ 3 / (2 * Z₂) = Real.sqrt (1 + β * x₂ ^ 2 / 4) := by
      have hsq : (x₂ ^ 3 / (2 * Z₂)) ^ 2 = 1 + β * x₂ ^ 2 / 4 := by
        rw [div_pow]; have h6 : (x₂ ^ 3) ^ 2 = x₂ ^ 6 := by ring
        rw [h6, heq2]; field_simp [hZ₂.ne']; ring
      rw [← hsq, Real.sqrt_sq (by positivity)]
    have hrat_lt : x₁ ^ 3 / (2 * Z₁) < x₂ ^ 3 / (2 * Z₂) := by
      rw [hrat1, hrat2]
      refine Real.sqrt_lt_sqrt (by positivity) ?_
      have hsq : x₁ ^ 2 < x₂ ^ 2 := sq_lt_sq' (by linarith) hx12
      nlinarith
    exact ⟨hB12, hrat1, hrat_lt⟩

/-- Inverse constitutive map `D_ks(E) = (K_eq(r, 1 + E² / (8π u_* k)) / k) * E` (1-strongly monotone!). -/
def D_ks_of_E (r uStar E : ℝ) : ℝ :=
  (K_eq r (1 + E ^ 2 / (8 * Real.pi * uStar * K_vac r)) / K_vac r) * E

/-- Exact quadrature nonlinear dielectric term `L_ks(r, u_*, R, Q) := 4π R² u_* G_ks(Q² / (8π R⁴ u_* k))`. -/
def quadPolTerm (r uStar R Q : ℝ) : ℝ :=
  4 * Real.pi * R ^ 2 * uStar *
    ksSofteningExcess r (Q ^ 2 / (8 * Real.pi * R ^ 4 * uStar * K_vac r))

/-- **Exact 1-Lipschitz KS Dielectric Field Law & Nonlinear Nuclear-Sensitivity Bound
(`|ΔE_N| ≤ N (δ_X2C + δ_pol)`, Upgrading Module 95 Part 4 Beyond Shared-`W`):**
1. **Exact Inverse & 1-Lipschitz Field Law (Zero `C²` Calculus Needed!):**
   `D_ks_of_E r uStar (E_ks_field r uStar D) = D` for ALL `D`, `E ↦ D_ks_of_E r uStar E` is
   1-strongly monotone (`E₂ - E₁ ≤ D(E₂) - D(E₁)` for `E₁ ≤ E₂`), hence `E_ks_field` AND the
   polarization `D - E_ks_field(D)` are BOTH monotone and **1-Lipschitz**:
   `0 ≤ E_ks(D₂) - E_ks(D₁) ≤ D₂ - D₁` and `0 ≤ (D₂ - E_ks(D₂)) - (D₁ - E_ks(D₁)) ≤ D₂ - D₁`;
2. **Exact Finite-Quadrature Nonlinear Dielectric Perturbation Bound:**
   for any two nuclear enclosed-charge profiles `Q_n1, Q_n2 : Fin J → ℝ`, weights `w_j ≥ 0`, radii
   `R_j > 0`, cumulative matrix `C : Matrix (Fin J) (Fin I) ℝ`, and normalized electronic density
   `ρ : Fin I → ℝ` (`ρ ≥ 0`, `∑ ρ = N`), defining `Q_e j = ∑ i, C j i * ρ i` and
   `δ_pol = max_i ∑_j (w_j * |C j i| * |Q_n2 j - Q_n1 j|) / R_j²`, the difference in reference-subtracted
   KS dielectric energies obeys `|ΔU_corr(ρ)| ≤ N * δ_pol`;
3. **Variational Ground-State & Ionization Error Propagation (`|ΔE_N| ≤ N (δ_X2C + δ_pol)`):**
   for any two energy functionals `E₁, E₂ : α → ℝ` on a nonempty domain satisfying
   `|E₂ x - E₁ x| ≤ N * (δ_X2C + δ_pol)` uniformly, any minimizers `x₁, x₂` obey
   `|E₂ x₂ - E₁ x₁| ≤ N * (δ_X2C + δ_pol)`, and ionization energies obey
   `|IE₂ - IE₁| ≤ (2 N - 1) * (δ_X2C + δ_pol)`;
4. **Radial Point-vs-Finite KS Potential Bound (`6 (8π u_* k Z)^{1/3} R_c^{1/3}`):**
   for two enclosed charges `Q₁, Q₂` agreeing outside `R_c > 0` with `|Q₁(ρ)|, |Q₂(ρ)| ≤ Z` on `(0, R_c]`,
   `|E_ks(Q₂(ρ)/ρ²) - E_ks(Q₁(ρ)/ρ²)| ≤ 2 (8π u_* k Z)^{1/3} ρ^{-2/3}`, whose integral over `(0, R_c]`
   is `6 (8π u_* k Z)^{1/3} R_c^{1/3}`! -/
theorem ks_nonlinear_nuclear_sensitivity_law {r uStar : ℝ} (hr : 4 < r) (hu : 0 < uStar) :
    (∀ D : ℝ, D_ks_of_E r uStar (E_ks_field r uStar D) = D) ∧
    (∀ D₁ D₂ : ℝ, D₁ ≤ D₂ →
      0 ≤ E_ks_field r uStar D₂ - E_ks_field r uStar D₁ ∧
      E_ks_field r uStar D₂ - E_ks_field r uStar D₁ ≤ D₂ - D₁) ∧
    (∀ {I J : ℕ} (w R Q_n1 Q_n2 : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
      (ρ : Fin I → ℝ) (N δ_pol : ℝ),
      (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
      (∀ i, 0 ≤ ρ i) → (∑ i : Fin I, ρ i = N) →
      (∀ i : Fin I, ∑ j : Fin J, w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 ≤ δ_pol) →
      let Q_e : Fin J → ℝ := fun j => ∑ i : Fin I, C j i * ρ i
      let U_corr := fun Q_n : Fin J → ℝ =>
        ∑ j : Fin J, w j * (quadPolTerm r uStar (R j) (Q_n j) - quadPolTerm r uStar (R j) (Q_n j - Q_e j))
      |U_corr Q_n2 - U_corr Q_n1| ≤ N * δ_pol) ∧
    (∀ {α β : Type} {I J : ℕ} (w R Q_n1 Q_n2 : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
      (N δ_X2C δ_pol : ℝ)
      (ρ_N : α → Fin I → ℝ) (E_x2c1 E_x2c2 : α → ℝ) (x₁ x₂ : α)
      (ρ_cat : β → Fin I → ℝ) (E_cat_x2c1 E_cat_x2c2 : β → ℝ) (y₁ y₂ : β),
      (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
      (∀ i : Fin I, ∑ j : Fin J, w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 ≤ δ_pol) →
      (∀ x i, 0 ≤ ρ_N x i) → (∀ x, ∑ i : Fin I, ρ_N x i = N) →
      (∀ x, |E_x2c2 x - E_x2c1 x| ≤ N * δ_X2C) →
      (∀ y i, 0 ≤ ρ_cat y i) → (∀ y, ∑ i : Fin I, ρ_cat y i = N - 1) →
      (∀ y, |E_cat_x2c2 y - E_cat_x2c1 y| ≤ (N - 1) * δ_X2C) →
      let U_corr_fn := fun (Q_n : Fin J → ℝ) (ρ : Fin I → ℝ) =>
        ∑ j : Fin J, w j *
          (quadPolTerm r uStar (R j) (Q_n j) -
           quadPolTerm r uStar (R j) (Q_n j - ∑ i : Fin I, C j i * ρ i))
      let E_tot1 := fun x => E_x2c1 x + U_corr_fn Q_n1 (ρ_N x)
      let E_tot2 := fun x => E_x2c2 x + U_corr_fn Q_n2 (ρ_N x)
      let E_cat1 := fun y => E_cat_x2c1 y + U_corr_fn Q_n1 (ρ_cat y)
      let E_cat2 := fun y => E_cat_x2c2 y + U_corr_fn Q_n2 (ρ_cat y)
      (∀ x, E_tot1 x₁ ≤ E_tot1 x) → (∀ x, E_tot2 x₂ ≤ E_tot2 x) →
      (∀ y, E_cat1 y₁ ≤ E_cat1 y) → (∀ y, E_cat2 y₂ ≤ E_cat2 y) →
      |E_tot2 x₂ - E_tot1 x₁| ≤ N * (δ_X2C + δ_pol) ∧
      |(E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁)| ≤ (2 * N - 1) * (δ_X2C + δ_pol)) ∧
    (∀ (Z R_c : ℝ), 0 ≤ Z → 0 < R_c →
      (∀ (ρ Q₁ Q₂ : ℝ), 0 < ρ → |Q₁| ≤ Z → |Q₂| ≤ Z →
        |E_ks_field r uStar (Q₂ / ρ ^ 2) - E_ks_field r uStar (Q₁ / ρ ^ 2)| ≤
          2 * (8 * Real.pi * uStar * K_vac r * Z) ^ (1 / 3 : ℝ) * ρ ^ (-(2 / 3 : ℝ))) ∧
      (∫ ρ in (0 : ℝ)..R_c,
        2 * (8 * Real.pi * uStar * K_vac r * Z) ^ (1 / 3 : ℝ) * ρ ^ (-(2 / 3 : ℝ))) =
        6 * (8 * Real.pi * uStar * K_vac r * Z) ^ (1 / 3 : ℝ) * R_c ^ (1 / 3 : ℝ)) := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  have henv := ks_envelope_deriv_concavity_convexity_and_screening hr hu
  -- 1. Exact inverse identity D_ks_of_E(E_ks_field(D)) = D
  have hinv : ∀ D : ℝ, D_ks_of_E r uStar (E_ks_field r uStar D) = D := by
    intro D
    have hdual := (ks_exact_negative_strain_dual hr hu D).2.1
    unfold D_ks_of_E E_ks_field
    have hrew : K_vac r / K_ks r (D ^ 2 / (8 * Real.pi * uStar * K_vac r)) * D =
        K_vac r * D / K_ks r (D ^ 2 / (8 * Real.pi * uStar * K_vac r)) := by ring
    rw [hrew, hdual]
    have hKpos : 0 < K_ks r (D ^ 2 / (8 * Real.pi * uStar * K_vac r)) :=
      (hspec.1 _ (by positivity [Real.pi_pos])).1
    field_simp [hk.ne', hKpos.ne']
  -- 1-strong monotonicity of D_ks_of_E
  have hD_smono : ∀ E₁ E₂ : ℝ, E₁ ≤ E₂ → E₂ - E₁ ≤ D_ks_of_E r uStar E₂ - D_ks_of_E r uStar E₁ := by
    intro E₁ E₂ h12
    let kof := fun E : ℝ => K_eq r (1 + E ^ 2 / (8 * Real.pi * uStar * K_vac r)) / K_vac r
    have hkof_ge1 : ∀ E : ℝ, 1 ≤ kof E := by
      intro E
      dsimp [kof]
      rw [one_le_div hk]
      have h1 : 1 ≤ 1 + E ^ 2 / (8 * Real.pi * uStar * K_vac r) := by
        have : 0 ≤ E ^ 2 / (8 * Real.pi * uStar * K_vac r) := by positivity [Real.pi_pos]
        linarith
      exact K_eq_monotone hr0 h1
    have hkof_mono : ∀ {a b : ℝ}, 0 ≤ a → a ≤ b → kof a ≤ kof b := by
      intro a b ha hab
      dsimp [kof]
      refine div_le_div_of_nonneg_right ?_ hk.le
      refine K_eq_monotone hr0 ?_
      have hsq : a ^ 2 ≤ b ^ 2 := sq_le_sq' (by linarith) hab
      have : a ^ 2 / (8 * Real.pi * uStar * K_vac r) ≤ b ^ 2 / (8 * Real.pi * uStar * K_vac r) :=
        div_le_div_of_nonneg_right hsq (by positivity [Real.pi_pos])
      linarith
    have hkof_even : ∀ E : ℝ, kof (-E) = kof E := fun E => by dsimp [kof]; simp
    have hD_eq : ∀ E : ℝ, D_ks_of_E r uStar E = kof E * E := fun _ => rfl
    rw [hD_eq E₂, hD_eq E₁]
    by_cases hE1 : 0 ≤ E₁
    · have h1 := hkof_ge1 E₁
      have h2 := hkof_mono hE1 h12
      nlinarith
    · push Not at hE1
      by_cases hE2 : 0 ≤ E₂
      · have h1 := hkof_ge1 E₁
        have h2 := hkof_ge1 E₂
        nlinarith
      · push Not at hE2
        have h1 := hkof_ge1 (-E₂)
        have h2 := hkof_mono (by linarith) (show -E₂ ≤ -E₁ by linarith)
        rw [hkof_even E₂] at h1
        rw [hkof_even E₂, hkof_even E₁] at h2
        nlinarith
  -- 2. Monotonicity & 1-Lipschitz of E_ks_field
  have hElip : ∀ D₁ D₂ : ℝ, D₁ ≤ D₂ →
      0 ≤ E_ks_field r uStar D₂ - E_ks_field r uStar D₁ ∧
      E_ks_field r uStar D₂ - E_ks_field r uStar D₁ ≤ D₂ - D₁ := by
    intro D₁ D₂ h12
    have hmono : E_ks_field r uStar D₁ ≤ E_ks_field r uStar D₂ := by
      by_contra hgt; push Not at hgt
      have hsm := hD_smono _ _ hgt.le
      rw [hinv D₁, hinv D₂] at hsm
      linarith
    have hlip := hD_smono _ _ hmono
    rw [hinv D₁, hinv D₂] at hlip
    exact ⟨sub_nonneg.mpr hmono, hlip⟩
  -- 3. Finite-quadrature nonlinear dielectric perturbation bound via FTC on t ∈ [0, 1]
  have hquad : ∀ {I J : ℕ} (w R Q_n1 Q_n2 : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
      (ρ : Fin I → ℝ) (N δ_pol : ℝ),
      (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
      (∀ i, 0 ≤ ρ i) → (∑ i : Fin I, ρ i = N) →
      (∀ i : Fin I, ∑ j : Fin J, w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 ≤ δ_pol) →
      let Q_e : Fin J → ℝ := fun j => ∑ i : Fin I, C j i * ρ i
      let U_corr := fun Q_n : Fin J → ℝ =>
        ∑ j : Fin J, w j * (quadPolTerm r uStar (R j) (Q_n j) - quadPolTerm r uStar (R j) (Q_n j - Q_e j))
      |U_corr Q_n2 - U_corr Q_n1| ≤ N * δ_pol := by
    intro I J w R Q_n1 Q_n2 C ρ N δ_pol hw hR hρ hρsum hδ Q_e U_corr
    -- Derivative of Q ↦ quadPolTerm r uStar Rj Q is (Q - Rj² E_ks(Q / Rj²)) / Rj²
    have hL_deriv : ∀ (Rj Q : ℝ), 0 < Rj →
        HasDerivAt (quadPolTerm r uStar Rj)
          (Q / Rj ^ 2 - E_ks_field r uStar (Q / Rj ^ 2)) Q := by
      intro Rj Q hRj
      set cR := 8 * Real.pi * Rj ^ 4 * uStar * K_vac r
      have hcR : 0 < cR := by dsimp [cR]; positivity [Real.pi_pos]
      have hs_fn : HasDerivAt (fun x : ℝ => x ^ 2 / cR) (2 * Q / cR) Q := by
        have h1 : HasDerivAt (fun x : ℝ => x ^ 2) (2 * Q) Q := by
          convert (hasDerivAt_id' Q).pow 2 using 1; ring
        exact h1.div_const cR
      -- Composition of ksSofteningExcess r with x ↦ x² / cR
      have hG_comp : HasDerivAt (fun x : ℝ => ksSofteningExcess r (x ^ 2 / cR))
          (K_vac r * (1 - K_vac r / K_ks r (Q ^ 2 / cR)) * (2 * Q / cR)) Q := by
        rcases eq_or_ne Q 0 with rfl | hQ
        · -- At Q = 0, derivative of Q² / cR is 0 and ksSofteningExcess has finite right deriv 0!
          have h0 : K_vac r * (1 - K_vac r / K_ks r (0 ^ 2 / cR)) * (2 * 0 / cR) = 0 := by simp
          rw [h0, hasDerivAt_iff_tendsto_slope_zero]
          have hG0 : ksSofteningExcess r (0 ^ 2 / cR) = 0 := by
            unfold ksSofteningExcess; simp [hspec.2.2.1]
          have hbound : ∀ t : ℝ, t ≠ 0 →
              |t⁻¹ * (ksSofteningExcess r (t ^ 2 / cR) - ksSofteningExcess r (0 ^ 2 / cR))| ≤
                (K_vac r / cR) * |t| := by
            intro t ht
            rw [hG0, sub_zero]
            have hs_nn : 0 ≤ t ^ 2 / cR := by positivity
            have hG_nn : 0 ≤ ksSofteningExcess r (t ^ 2 / cR) := by
              unfold ksSofteningExcess; linarith [(hspec.1 _ hs_nn).2.2.2.2.2.2.2.2.1]
            have hG_le : ksSofteningExcess r (t ^ 2 / cR) ≤ K_vac r * (t ^ 2 / cR) := by
              have hF_nn : 0 ≤ F_ks r (t ^ 2 / cR) := by
                have hlow := (hspec.1 _ hs_nn).2.2.2.2.2.2.2.1
                have : 0 ≤ (2 * (K_vac r) ^ 2 / r) * ((t ^ 2 / cR) / (1 + (t ^ 2 / cR) ^ (1 / 3 : ℝ))) := by
                  have := Real.rpow_nonneg hs_nn (1 / 3 : ℝ); positivity
                linarith
              unfold ksSofteningExcess; linarith
            rw [abs_mul, abs_inv, abs_of_nonneg hG_nn]
            calc |t|⁻¹ * ksSofteningExcess r (t ^ 2 / cR)
                ≤ |t|⁻¹ * (K_vac r * (t ^ 2 / cR)) :=
                  mul_le_mul_of_nonneg_left hG_le (inv_nonneg.mpr (abs_nonneg t))
              _ = (K_vac r / cR) * |t| := by
                  rw [← sq_abs t]; field_simp [(abs_pos.mpr ht).ne']
          refine squeeze_zero_norm' ?_ (by
            have h1 : Tendsto (fun t : ℝ => (K_vac r / cR) * |t|) (nhdsWithin 0 {0}ᶜ) (nhds 0) := by
              have habs0 : Tendsto (fun t : ℝ => |t|) (nhdsWithin 0 {0}ᶜ) (nhds 0) := by
                simpa using ((continuous_abs : Continuous fun t : ℝ => |t|).continuousAt
                  (x := (0 : ℝ))).tendsto.mono_left (nhdsWithin_le_nhds (s := ({0}ᶜ : Set ℝ)))
              simpa [mul_zero] using (tendsto_const_nhds (x := K_vac r / cR)).mul habs0
            exact h1)
          filter_upwards [self_mem_nhdsWithin] with t ht
          simpa [smul_eq_mul, Real.norm_eq_abs] using hbound t ht
        · have hs_pos : 0 < Q ^ 2 / cR := div_pos (sq_pos_of_ne_zero hQ) hcR
          have hF_d := henv.2.2.1 (Q ^ 2 / cR) hs_pos
          have hG_d : HasDerivAt (ksSofteningExcess r)
              (K_vac r - (K_vac r) ^ 2 / K_ks r (Q ^ 2 / cR)) (Q ^ 2 / cR) := by
            unfold ksSofteningExcess
            convert ((hasDerivAt_id' (Q ^ 2 / cR)).const_mul (K_vac r)).sub hF_d using 1; ring
          have hcomp := hG_d.comp Q hs_fn
          convert hcomp using 1
          ring
      have hmul := hG_comp.const_mul (4 * Real.pi * Rj ^ 2 * uStar)
      unfold quadPolTerm
      convert hmul using 1
      unfold E_ks_field
      have hs_eq : (Q / Rj ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r) = Q ^ 2 / cR := by
        dsimp [cR]; field_simp [hRj.ne', hu.ne', hk.ne', Real.pi_ne_zero]
      rw [hs_eq]
      dsimp [cR]
      have hKpos : 0 < K_ks r (Q ^ 2 / (8 * Real.pi * Rj ^ 4 * uStar * K_vac r)) :=
        (hspec.1 _ (by positivity [Real.pi_pos])).1
      field_simp [hRj.ne', hu.ne', hk.ne', Real.pi_ne_zero, hKpos.ne']
      ring
    -- Pointwise mixed difference bound for each quadrature node j:
    -- |(L(Q_n2) - L(Q_n2 - Q_e)) - (L(Q_n1) - L(Q_n1 - Q_e))| ≤ |Q_e| * |Q_n2 - Q_n1| / R_j²
    have hmixed : ∀ j : Fin J,
        |(quadPolTerm r uStar (R j) (Q_n2 j) - quadPolTerm r uStar (R j) (Q_n2 j - Q_e j)) -
         (quadPolTerm r uStar (R j) (Q_n1 j) - quadPolTerm r uStar (R j) (Q_n1 j - Q_e j))| ≤
          |Q_e j| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 := by
      intro j
      let φ : ℝ → ℝ := fun t =>
        quadPolTerm r uStar (R j) (Q_n2 j - (1 - t) * Q_e j) -
        quadPolTerm r uStar (R j) (Q_n1 j - (1 - t) * Q_e j)
      have hφ0 : φ 0 = quadPolTerm r uStar (R j) (Q_n2 j - Q_e j) -
          quadPolTerm r uStar (R j) (Q_n1 j - Q_e j) := by dsimp [φ]; ring_nf
      have hφ1 : φ 1 = quadPolTerm r uStar (R j) (Q_n2 j) -
          quadPolTerm r uStar (R j) (Q_n1 j) := by dsimp [φ]; ring_nf
      let φ' : ℝ → ℝ := fun t =>
        Q_e j * (((Q_n2 j - (1 - t) * Q_e j) / (R j) ^ 2 -
            E_ks_field r uStar ((Q_n2 j - (1 - t) * Q_e j) / (R j) ^ 2)) -
          ((Q_n1 j - (1 - t) * Q_e j) / (R j) ^ 2 -
            E_ks_field r uStar ((Q_n1 j - (1 - t) * Q_e j) / (R j) ^ 2)))
      have hφ_deriv : ∀ t : ℝ, HasDerivAt φ (φ' t) t := by
        intro t
        have ha1 : HasDerivAt (fun s => Q_n2 j - (1 - s) * Q_e j) (Q_e j) t := by
          have h1 : (fun s => Q_n2 j - (1 - s) * Q_e j) = fun s => (Q_n2 j - Q_e j) + Q_e j * s := by
            ext s; ring
          rw [h1]
          convert (hasDerivAt_const t (Q_n2 j - Q_e j)).add ((hasDerivAt_id' t).const_mul (Q_e j)) using 1; ring
        have ha2 : HasDerivAt (fun s => Q_n1 j - (1 - s) * Q_e j) (Q_e j) t := by
          have h1 : (fun s => Q_n1 j - (1 - s) * Q_e j) = fun s => (Q_n1 j - Q_e j) + Q_e j * s := by
            ext s; ring
          rw [h1]
          convert (hasDerivAt_const t (Q_n1 j - Q_e j)).add ((hasDerivAt_id' t).const_mul (Q_e j)) using 1; ring
        have hd1 := (hL_deriv (R j) (Q_n2 j - (1 - t) * Q_e j) (hR j)).comp t ha1
        have hd2 := (hL_deriv (R j) (Q_n1 j - (1 - t) * Q_e j) (hR j)).comp t ha2
        convert hd1.sub hd2 using 1
        dsimp [φ']; ring
      obtain ⟨c, _, hmvt⟩ := exists_hasDerivAt_eq_slope φ φ' zero_lt_one
        (fun t _ => (hφ_deriv t).continuousAt.continuousWithinAt)
        (fun t _ => hφ_deriv t)
      have hdiff_eq : (quadPolTerm r uStar (R j) (Q_n2 j) - quadPolTerm r uStar (R j) (Q_n2 j - Q_e j)) -
          (quadPolTerm r uStar (R j) (Q_n1 j) - quadPolTerm r uStar (R j) (Q_n1 j - Q_e j)) =
          φ' c := by
        have h1 : φ 1 - φ 0 = φ' c := by simpa using hmvt.symm
        rw [hφ1, hφ0] at h1; linarith
      rw [hdiff_eq]
      dsimp [φ']
      rw [abs_mul]
      set D2 := (Q_n2 j - (1 - c) * Q_e j) / (R j) ^ 2
      set D1 := (Q_n1 j - (1 - c) * Q_e j) / (R j) ^ 2
      have hD_diff : |D2 - D1| = |Q_n2 j - Q_n1 j| / (R j) ^ 2 := by
        have h1 : D2 - D1 = (Q_n2 j - Q_n1 j) / (R j) ^ 2 := by dsimp [D2, D1]; ring
        rw [h1, abs_div, abs_of_pos (sq_pos_of_pos (hR j))]
      have hpol_lip : |(D2 - E_ks_field r uStar D2) - (D1 - E_ks_field r uStar D1)| ≤ |D2 - D1| := by
        rcases le_total D1 D2 with h | h
        · have hl := hElip D1 D2 h
          have hnn : 0 ≤ (D2 - E_ks_field r uStar D2) - (D1 - E_ks_field r uStar D1) := by linarith
          rw [abs_of_nonneg hnn, abs_of_nonneg (sub_nonneg.mpr h)]; linarith
        · have hl := hElip D2 D1 h
          have hnp : (D2 - E_ks_field r uStar D2) - (D1 - E_ks_field r uStar D1) ≤ 0 := by linarith
          rw [abs_of_nonpos hnp, abs_of_nonpos (sub_nonpos.mpr h)]; linarith
      calc |Q_e j| * |(D2 - E_ks_field r uStar D2) - (D1 - E_ks_field r uStar D1)|
          ≤ |Q_e j| * |D2 - D1| := mul_le_mul_of_nonneg_left hpol_lip (abs_nonneg _)
        _ = |Q_e j| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 := by rw [hD_diff]; ring
    -- Sum over j and swap sum with i
    have hsum_abs : |U_corr Q_n2 - U_corr Q_n1| ≤
        ∑ j : Fin J, w j * |Q_e j| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 := by
      dsimp [U_corr]
      rw [← Finset.sum_sub_distrib]
      calc |∑ j : Fin J, (w j * (quadPolTerm r uStar (R j) (Q_n2 j) -
              quadPolTerm r uStar (R j) (Q_n2 j - Q_e j)) -
            w j * (quadPolTerm r uStar (R j) (Q_n1 j) -
              quadPolTerm r uStar (R j) (Q_n1 j - Q_e j)))|
          ≤ ∑ j : Fin J, |w j * ((quadPolTerm r uStar (R j) (Q_n2 j) -
              quadPolTerm r uStar (R j) (Q_n2 j - Q_e j)) -
            (quadPolTerm r uStar (R j) (Q_n1 j) -
              quadPolTerm r uStar (R j) (Q_n1 j - Q_e j)))| := by
            have h1 := Finset.abs_sum_le_sum_abs (s := Finset.univ)
              (f := fun j : Fin J => w j * (quadPolTerm r uStar (R j) (Q_n2 j) -
                  quadPolTerm r uStar (R j) (Q_n2 j - Q_e j)) -
                w j * (quadPolTerm r uStar (R j) (Q_n1 j) -
                  quadPolTerm r uStar (R j) (Q_n1 j - Q_e j)))
            refine le_trans h1 (Finset.sum_le_sum fun j _ => ?_)
            have hfac : w j * (quadPolTerm r uStar (R j) (Q_n2 j) -
                  quadPolTerm r uStar (R j) (Q_n2 j - Q_e j)) -
                w j * (quadPolTerm r uStar (R j) (Q_n1 j) -
                  quadPolTerm r uStar (R j) (Q_n1 j - Q_e j)) =
                w j * ((quadPolTerm r uStar (R j) (Q_n2 j) -
                  quadPolTerm r uStar (R j) (Q_n2 j - Q_e j)) -
                (quadPolTerm r uStar (R j) (Q_n1 j) -
                  quadPolTerm r uStar (R j) (Q_n1 j - Q_e j))) := by ring
            rw [hfac]
        _ ≤ ∑ j : Fin J, w j * (|Q_e j| * |Q_n2 j - Q_n1 j| / (R j) ^ 2) := by
            refine Finset.sum_le_sum fun j _ => ?_
            rw [abs_mul, abs_of_nonneg (hw j)]
            exact mul_le_mul_of_nonneg_left (hmixed j) (hw j)
        _ = ∑ j : Fin J, w j * |Q_e j| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 :=
            Finset.sum_congr rfl fun j _ => by ring
    have hswap : ∑ j : Fin J, w j * |Q_e j| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 ≤ N * δ_pol := by
      have hQe_le : ∀ j : Fin J, |Q_e j| ≤ ∑ i : Fin I, |C j i| * ρ i := by
        intro j
        dsimp [Q_e]
        calc |∑ i : Fin I, C j i * ρ i|
            ≤ ∑ i : Fin I, |C j i * ρ i| := Finset.abs_sum_le_sum_abs _ _
          _ = ∑ i : Fin I, |C j i| * ρ i :=
              Finset.sum_congr rfl fun i _ => by rw [abs_mul, abs_of_nonneg (hρ i)]
      calc ∑ j : Fin J, w j * |Q_e j| * |Q_n2 j - Q_n1 j| / (R j) ^ 2
          ≤ ∑ j : Fin J, w j * (∑ i : Fin I, |C j i| * ρ i) * |Q_n2 j - Q_n1 j| / (R j) ^ 2 := by
            refine Finset.sum_le_sum fun j _ => ?_
            refine div_le_div_of_nonneg_right ?_ (sq_nonneg (R j))
            exact mul_le_mul_of_nonneg_right
              (mul_le_mul_of_nonneg_left (hQe_le j) (hw j)) (abs_nonneg _)
        _ = ∑ j : Fin J, ∑ i : Fin I, ρ i * (w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2) := by
            refine Finset.sum_congr rfl fun j _ => ?_
            rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_div]
            exact Finset.sum_congr rfl fun i _ => by ring
        _ = ∑ i : Fin I, ρ i * (∑ j : Fin J, w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2) := by
            rw [Finset.sum_comm]
            exact Finset.sum_congr rfl fun i _ => (Finset.mul_sum _ _ _).symm
        _ ≤ ∑ i : Fin I, ρ i * δ_pol :=
            Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hδ i) (hρ i)
        _ = N * δ_pol := by rw [← Finset.sum_mul, hρsum]
    exact le_trans hsum_abs hswap
  -- 4 & 5. Composed total-energy & ionization perturbation + Radial point-vs-finite KS potential bound
  have hvar : ∀ {α : Type} (E₁ E₂ : α → ℝ) (x₁ x₂ : α) (Δ : ℝ),
      (∀ x, E₁ x₁ ≤ E₁ x) → (∀ x, E₂ x₂ ≤ E₂ x) →
      (∀ x, |E₂ x - E₁ x| ≤ Δ) →
      |E₂ x₂ - E₁ x₁| ≤ Δ := by
    intro α E₁ E₂ x₁ x₂ Δ h1 h2 hΔ
    have ha1 := abs_le.mp (hΔ x₁)
    have ha2 := abs_le.mp (hΔ x₂)
    rw [abs_le]
    exact ⟨by linarith [h1 x₂], by linarith [h2 x₁]⟩
  refine ⟨hinv, hElip, hquad, ?_, ?_⟩
  · intro α β I J w R Q_n1 Q_n2 C N δ_X2C δ_pol ρ_N E_x2c1 E_x2c2 x₁ x₂
      ρ_cat E_cat_x2c1 E_cat_x2c2 y₁ y₂ hw hR hδ hρN hρNsum hX2CN hρC hρCsum hX2CC
      U_corr_fn E_tot1 E_tot2 E_cat1 E_cat2 hmin1 hmin2 hminC1 hminC2
    have hdiffN : ∀ x : α, |E_tot2 x - E_tot1 x| ≤ N * (δ_X2C + δ_pol) := by
      intro x
      have hpol := hquad w R Q_n1 Q_n2 C (ρ_N x) N δ_pol hw hR (hρN x) (hρNsum x) hδ
      have hx2 := hX2CN x
      have hrew : E_tot2 x - E_tot1 x = (E_x2c2 x - E_x2c1 x) +
          (U_corr_fn Q_n2 (ρ_N x) - U_corr_fn Q_n1 (ρ_N x)) := by dsimp [E_tot1, E_tot2]; ring
      rw [hrew]
      have htri := abs_add_le (E_x2c2 x - E_x2c1 x) (U_corr_fn Q_n2 (ρ_N x) - U_corr_fn Q_n1 (ρ_N x))
      linarith
    have hdiffC : ∀ y : β, |E_cat2 y - E_cat1 y| ≤ (N - 1) * (δ_X2C + δ_pol) := by
      intro y
      have hpol := hquad w R Q_n1 Q_n2 C (ρ_cat y) (N - 1) δ_pol hw hR (hρC y) (hρCsum y) hδ
      have hx2 := hX2CC y
      have hrew : E_cat2 y - E_cat1 y = (E_cat_x2c2 y - E_cat_x2c1 y) +
          (U_corr_fn Q_n2 (ρ_cat y) - U_corr_fn Q_n1 (ρ_cat y)) := by dsimp [E_cat1, E_cat2]; ring
      rw [hrew]
      have htri := abs_add_le (E_cat_x2c2 y - E_cat_x2c1 y) (U_corr_fn Q_n2 (ρ_cat y) - U_corr_fn Q_n1 (ρ_cat y))
      linarith
    have hEN := hvar E_tot1 E_tot2 x₁ x₂ (N * (δ_X2C + δ_pol)) hmin1 hmin2 hdiffN
    have hEC := hvar E_cat1 E_cat2 y₁ y₂ ((N - 1) * (δ_X2C + δ_pol)) hminC1 hminC2 hdiffC
    refine ⟨hEN, ?_⟩
    have hIE_rew : (E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁) =
        (E_cat2 y₂ - E_cat1 y₁) - (E_tot2 x₂ - E_tot1 x₁) := by ring
    rw [hIE_rew]
    have htri := abs_sub (E_cat2 y₂ - E_cat1 y₁) (E_tot2 x₂ - E_tot1 x₁)
    linarith
  · intro Z R_c hZ hRc
    have hpt := (ks_point_charge_finiteness_and_living_clr_lyapunov hr hu one_pos).1
    constructor
    · intro ρ Q₁ Q₂ hρ hQ1 hQ2
      have hb : ∀ Q : ℝ, |Q| ≤ Z →
          |E_ks_field r uStar (Q / ρ ^ 2)| ≤
            (8 * Real.pi * uStar * K_vac r * Z) ^ (1 / 3 : ℝ) * ρ ^ (-(2 / 3 : ℝ)) := by
        intro Q hQ
        have h1 := (hpt (Q / ρ ^ 2)).2
        have h2 : |Q / ρ ^ 2| = |Q| / ρ ^ 2 := by rw [abs_div, abs_of_pos (sq_pos_of_pos hρ)]
        rw [h2, Real.div_rpow (abs_nonneg Q) (sq_nonneg ρ)] at h1
        have hρ23 : (ρ ^ 2) ^ (1 / 3 : ℝ) = ρ ^ (2 / 3 : ℝ) := by
          rw [← Real.rpow_natCast, ← Real.rpow_mul hρ.le]; norm_num
        have hdiv_r : |Q| ^ (1 / 3 : ℝ) / ρ ^ (2 / 3 : ℝ) = |Q| ^ (1 / 3 : ℝ) * ρ ^ (-(2 / 3 : ℝ)) := by
          rw [div_eq_mul_inv, ← Real.rpow_neg hρ.le]
        rw [hρ23, hdiv_r, ← mul_assoc,
          ← Real.mul_rpow (by positivity [Real.pi_pos]) (abs_nonneg Q)] at h1
        have hmono : (8 * Real.pi * uStar * K_vac r * |Q|) ^ (1 / 3 : ℝ) ≤
            (8 * Real.pi * uStar * K_vac r * Z) ^ (1 / 3 : ℝ) :=
          Real.rpow_le_rpow (by positivity [Real.pi_pos])
            (mul_le_mul_of_nonneg_left hQ (by positivity [Real.pi_pos])) (by norm_num)
        exact le_trans h1 (mul_le_mul_of_nonneg_right hmono (Real.rpow_nonneg hρ.le _))
      have htri := abs_sub (E_ks_field r uStar (Q₂ / ρ ^ 2)) (E_ks_field r uStar (Q₁ / ρ ^ 2))
      linarith [hb Q₂ hQ2, hb Q₁ hQ1]
    · rw [intervalIntegral.integral_const_mul]
      have hrp := integral_rpow (a := (0 : ℝ)) (b := R_c) (r := -(2 / 3 : ℝ)) (Or.inl (by norm_num))
      rw [hrp, Real.zero_rpow (by norm_num)]
      norm_num; ring

/-- **HEADLINE PART 3 (`.mathematics`) — CONDITIONAL SKYRMION SYMMETRY–COULOMB VALLEY MINIMIZER
& NONLINEAR KS NUCLEAR-SENSITIVITY BOUND (`|ΔE_N| ≤ N (δ_X2C + δ_pol)`):**
consolidates both Part 3 theorems into one registered headline declaration. -/
theorem skyrmion_valley_and_nonlinear_ks_nuclear_sensitivity_law :
    (∀ {c_s c_C : ℝ}, 0 < c_s → 0 < c_C →
      let β := c_C / (3 * c_s)
      (∀ Z : ℝ, 0 < Z →
        ∃! x : ℝ, 0 < x ∧ x ^ 6 = Z ^ 2 * (4 + β * x ^ 2) ∧
          2 * Z < x ^ 3 ∧
          (∀ B : ℝ, 0 < B → B ≠ x ^ 3 →
            skyrmionValleyEnergy c_s c_C Z (x ^ 3) < skyrmionValleyEnergy c_s c_C Z B)) ∧
      (∀ Z₁ Z₂ x₁ x₂ : ℝ, 0 < Z₁ → Z₁ < Z₂ → 0 < x₁ → 0 < x₂ →
        x₁ ^ 6 = Z₁ ^ 2 * (4 + β * x₁ ^ 2) → x₂ ^ 6 = Z₂ ^ 2 * (4 + β * x₂ ^ 2) →
        x₁ ^ 3 < x₂ ^ 3 ∧
        x₁ ^ 3 / (2 * Z₁) = Real.sqrt (1 + β * x₁ ^ 2 / 4) ∧
        x₁ ^ 3 / (2 * Z₁) < x₂ ^ 3 / (2 * Z₂))) ∧
    (∀ {r uStar : ℝ}, 4 < r → 0 < uStar →
      (∀ D₁ D₂ : ℝ, D₁ ≤ D₂ →
        0 ≤ E_ks_field r uStar D₂ - E_ks_field r uStar D₁ ∧
        E_ks_field r uStar D₂ - E_ks_field r uStar D₁ ≤ D₂ - D₁) ∧
      (∀ {I J : ℕ} (w R Q_n1 Q_n2 : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
        (ρ : Fin I → ℝ) (N δ_pol : ℝ),
        (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
        (∀ i, 0 ≤ ρ i) → (∑ i : Fin I, ρ i = N) →
        (∀ i : Fin I, ∑ j : Fin J, w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 ≤ δ_pol) →
        let Q_e : Fin J → ℝ := fun j => ∑ i : Fin I, C j i * ρ i
        let U_corr := fun Q_n : Fin J → ℝ =>
          ∑ j : Fin J, w j * (quadPolTerm r uStar (R j) (Q_n j) - quadPolTerm r uStar (R j) (Q_n j - Q_e j))
        |U_corr Q_n2 - U_corr Q_n1| ≤ N * δ_pol) ∧
      (∀ {α β : Type} {I J : ℕ} (w R Q_n1 Q_n2 : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
        (N δ_X2C δ_pol : ℝ)
        (ρ_N : α → Fin I → ℝ) (E_x2c1 E_x2c2 : α → ℝ) (x₁ x₂ : α)
        (ρ_cat : β → Fin I → ℝ) (E_cat_x2c1 E_cat_x2c2 : β → ℝ) (y₁ y₂ : β),
        (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
        (∀ i : Fin I, ∑ j : Fin J, w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 ≤ δ_pol) →
        (∀ x i, 0 ≤ ρ_N x i) → (∀ x, ∑ i : Fin I, ρ_N x i = N) →
        (∀ x, |E_x2c2 x - E_x2c1 x| ≤ N * δ_X2C) →
        (∀ y i, 0 ≤ ρ_cat y i) → (∀ y, ∑ i : Fin I, ρ_cat y i = N - 1) →
        (∀ y, |E_cat_x2c2 y - E_cat_x2c1 y| ≤ (N - 1) * δ_X2C) →
        let U_corr_fn := fun (Q_n : Fin J → ℝ) (ρ : Fin I → ℝ) =>
          ∑ j : Fin J, w j *
            (quadPolTerm r uStar (R j) (Q_n j) -
             quadPolTerm r uStar (R j) (Q_n j - ∑ i : Fin I, C j i * ρ i))
        let E_tot1 := fun x => E_x2c1 x + U_corr_fn Q_n1 (ρ_N x)
        let E_tot2 := fun x => E_x2c2 x + U_corr_fn Q_n2 (ρ_N x)
        let E_cat1 := fun y => E_cat_x2c1 y + U_corr_fn Q_n1 (ρ_cat y)
        let E_cat2 := fun y => E_cat_x2c2 y + U_corr_fn Q_n2 (ρ_cat y)
        (∀ x, E_tot1 x₁ ≤ E_tot1 x) → (∀ x, E_tot2 x₂ ≤ E_tot2 x) →
        (∀ y, E_cat1 y₁ ≤ E_cat1 y) → (∀ y, E_cat2 y₂ ≤ E_cat2 y) →
        |E_tot2 x₂ - E_tot1 x₁| ≤ N * (δ_X2C + δ_pol) ∧
        |(E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁)| ≤ (2 * N - 1) * (δ_X2C + δ_pol)) ∧
      (∀ (Z R_c : ℝ), 0 ≤ Z → 0 < R_c →
        (∫ ρ in (0 : ℝ)..R_c,
          2 * (8 * Real.pi * uStar * K_vac r * Z) ^ (1 / 3 : ℝ) * ρ ^ (-(2 / 3 : ℝ))) =
          6 * (8 * Real.pi * uStar * K_vac r * Z) ^ (1 / 3 : ℝ) * R_c ^ (1 / 3 : ℝ))) := by
  refine ⟨fun hcs hcC => skyrmion_symmetry_coulomb_valley_law hcs hcC,
    fun hr hu =>
    let h := ks_nonlinear_nuclear_sensitivity_law hr hu
    ⟨h.2.1, h.2.2.1, h.2.2.2.1, fun Z Rc hZ hRc => (h.2.2.2.2 Z Rc hZ hRc).2⟩⟩

end SkyrmionValleyAndNonlinearNuclearSensitivity

/-! ##########################################################################################
    PART 4 — COMPETING-BRANCH VARIATIONAL LEVEL-CROSSING CRITERION & DOUBLE-CROSSING
    COUNTEREXAMPLE (`Au` `5d¹⁰ 6s¹` vs. `5d⁹ 6s²`)
    ########################################################################################## -/

section CompetingBranchVariationalCrossing

/-- **HEADLINE PART 4 (`.mathematics`) — COMPETING-BRANCH VARIATIONAL LEVEL-CROSSING CRITERION &
DOUBLE-CROSSING COUNTEREXAMPLE:**
1. **Existence (IVT):** any two continuous branch energies `E_A, E_B` on `[t_lo, t_hi]` with
   `E_B(t_lo) > E_A(t_lo)` and `E_B(t_hi) < E_A(t_hi)` cross at some `t_* ∈ (t_lo, t_hi)`;
2. **Variational Competitor Slope Separation → Unique Crossing:** if `E_A(t), E_B(t)` are attained
   variational minima of `H_A(t, ·), H_B(t, ·)` on branch spaces `X_A, X_B` satisfying the uniform
   slope separation `(H_B t₂ y - H_B t₁ y) - (H_A t₂ x - H_A t₁ x) ≤ -μ (t₂ - t₁)` (`μ > 0`) for
   all `t_lo ≤ t₁ < t₂ ≤ t_hi` and all `(x, y) ∈ X_A × X_B`, then `D(t) = E_B(t) - E_A(t)` obeys
   `D(t₂) - D(t₁) ≤ -μ (t₂ - t₁)`, forcing a **UNIQUE** crossing `t_* ∈ (t_lo, t_hi)` with
   `E_A(t) < E_B(t)` on `[t_lo, t_*)` and `E_B(t) < E_A(t)` on `(t_*, t_hi]`;
3. **Adversarial Double-Crossing Counterexample:** `E_A(t) = min (-t) (3 - 4 * t)` and
   `E_B(t) = 1 - 3 * t` are BOTH strictly decreasing AND concave on `ℝ`, yet cross **TWICE**
   (at `t = 1/2` and `t = 2`, with strict opposite signs at `t = 0, 1, 3`), proving that individual
   branch monotonicity and concavity alone do NOT guarantee a unique crossing! -/
theorem competing_branch_variational_crossing_and_counterexample_law :
    (∀ (E_A E_B : ℝ → ℝ) {t_lo t_hi : ℝ}, t_lo < t_hi →
      ContinuousOn E_A (Icc t_lo t_hi) → ContinuousOn E_B (Icc t_lo t_hi) →
      E_A t_lo < E_B t_lo → E_B t_hi < E_A t_hi →
      ∃ t_star ∈ Ioo t_lo t_hi, E_A t_star = E_B t_star) ∧
    (∀ {α β : Type*} (H_A : ℝ → α → ℝ) (H_B : ℝ → β → ℝ) (E_A E_B : ℝ → ℝ)
      {t_lo t_hi μ : ℝ}, t_lo < t_hi → 0 < μ →
      ContinuousOn E_A (Icc t_lo t_hi) → ContinuousOn E_B (Icc t_lo t_hi) →
      (∀ t ∈ Icc t_lo t_hi, ∃ x : α, H_A t x = E_A t ∧ ∀ x' : α, E_A t ≤ H_A t x') →
      (∀ t ∈ Icc t_lo t_hi, ∃ y : β, H_B t y = E_B t ∧ ∀ y' : β, E_B t ≤ H_B t y') →
      (∀ t₁ t₂, t_lo ≤ t₁ → t₁ < t₂ → t₂ ≤ t_hi →
        ∀ (x : α) (y : β), (H_B t₂ y - H_B t₁ y) - (H_A t₂ x - H_A t₁ x) ≤ -μ * (t₂ - t₁)) →
      E_A t_lo < E_B t_lo → E_B t_hi < E_A t_hi →
      (∀ t₁ t₂, t_lo ≤ t₁ → t₁ < t₂ → t₂ ≤ t_hi →
        (E_B t₂ - E_A t₂) - (E_B t₁ - E_A t₁) ≤ -μ * (t₂ - t₁)) ∧
      ∃! t_star : ℝ, t_star ∈ Ioo t_lo t_hi ∧ E_A t_star = E_B t_star) ∧
    (let E_A : ℝ → ℝ := fun t => min (-t) (3 - 4 * t)
     let E_B : ℝ → ℝ := fun t => 1 - 3 * t
     StrictAnti E_A ∧ StrictAnti E_B ∧
     ConcaveOn ℝ Set.univ E_A ∧ ConcaveOn ℝ Set.univ E_B ∧
     E_A (1 / 2) = E_B (1 / 2) ∧ E_A 2 = E_B 2 ∧
     E_A 0 < E_B 0 ∧ E_B 1 < E_A 1 ∧ E_A 3 < E_B 3) := by
  have hex : ∀ (E_A E_B : ℝ → ℝ) {t_lo t_hi : ℝ}, t_lo < t_hi →
      ContinuousOn E_A (Icc t_lo t_hi) → ContinuousOn E_B (Icc t_lo t_hi) →
      E_A t_lo < E_B t_lo → E_B t_hi < E_A t_hi →
      ∃ t_star ∈ Ioo t_lo t_hi, E_A t_star = E_B t_star := by
    intro E_A E_B t_lo t_hi hlt hCA hCB hlo hhi
    let D := fun t => E_A t - E_B t
    have hCD : ContinuousOn D (Icc t_lo t_hi) := hCA.sub hCB
    have h0mem : (0 : ℝ) ∈ Icc (D t_lo) (D t_hi) := ⟨by dsimp [D]; linarith, by dsimp [D]; linarith⟩
    obtain ⟨t_s, hts_mem, hts_eq⟩ := intermediate_value_Icc hlt.le hCD h0mem
    have hts_gt : t_lo < t_s := by
      rcases hts_mem.1.eq_or_lt with rfl | h
      · exfalso; dsimp [D] at hts_eq; linarith
      · exact h
    have hts_lt : t_s < t_hi := by
      rcases hts_mem.2.eq_or_lt with rfl | h
      · exfalso; dsimp [D] at hts_eq; linarith
      · exact h
    exact ⟨t_s, ⟨hts_gt, hts_lt⟩, sub_eq_zero.mp hts_eq⟩
  refine ⟨hex, ?_, ?_⟩
  · intro α β H_A H_B E_A E_B t_lo t_hi μ hlt hμ hCA hCB hminA hminB hslope hlo hhi
    have hD_step : ∀ t₁ t₂, t_lo ≤ t₁ → t₁ < t₂ → t₂ ≤ t_hi →
        (E_B t₂ - E_A t₂) - (E_B t₁ - E_A t₁) ≤ -μ * (t₂ - t₁) := by
      intro t₁ t₂ h1 h12 h2
      obtain ⟨y₁, hy₁_eq, _⟩ := hminB t₁ ⟨h1, le_trans h12.le h2⟩
      obtain ⟨_, _, hy₂_le⟩ := hminB t₂ ⟨le_trans h1 h12.le, h2⟩
      obtain ⟨x₂, hx₂_eq, _⟩ := hminA t₂ ⟨le_trans h1 h12.le, h2⟩
      obtain ⟨_, _, hx₁_le⟩ := hminA t₁ ⟨h1, le_trans h12.le h2⟩
      have hB_diff : E_B t₂ - E_B t₁ ≤ H_B t₂ y₁ - H_B t₁ y₁ := by
        linarith [hy₂_le y₁, hy₁_eq]
      have hA_diff : H_A t₂ x₂ - H_A t₁ x₂ ≤ E_A t₂ - E_A t₁ := by
        linarith [hx₁_le x₂, hx₂_eq]
      have hsl := hslope t₁ t₂ h1 h12 h2 x₂ y₁
      linarith
    obtain ⟨t_s, hts_mem, hts_eq⟩ := hex E_A E_B hlt hCA hCB hlo hhi
    refine ⟨hD_step, t_s, ⟨hts_mem, hts_eq⟩, ?_⟩
    intro t' ⟨ht'_mem, ht'_eq⟩
    by_contra hne
    rcases lt_or_gt_of_ne hne with h1 | h2
    · have := hD_step t' t_s ht'_mem.1.le h1 hts_mem.2.le
      nlinarith
    · have := hD_step t_s t' hts_mem.1.le h2 ht'_mem.2.le
      nlinarith
  · dsimp only
    have hantiA : StrictAnti (fun t : ℝ => min (-t) (3 - 4 * t)) := by
      intro a b hab
      exact min_lt_min (by linarith) (by linarith)
    have hantiB : StrictAnti (fun t : ℝ => (1 : ℝ) - 3 * t) := fun a b hab => by linarith
    have hconcA : ConcaveOn ℝ Set.univ (fun t : ℝ => min (-t) (3 - 4 * t)) := by
      refine ⟨convex_univ, fun x _ y _ a b ha hb hab => ?_⟩
      simp only [smul_eq_mul]
      refine le_min ?_ ?_
      · have hx := min_le_left (-x) (3 - 4 * x)
        have hy := min_le_left (-y) (3 - 4 * y)
        nlinarith
      · have hx := min_le_right (-x) (3 - 4 * x)
        have hy := min_le_right (-y) (3 - 4 * y)
        nlinarith
    have hconcB : ConcaveOn ℝ Set.univ (fun t : ℝ => (1 : ℝ) - 3 * t) := by
      refine ⟨convex_univ, fun x _ y _ a b ha hb hab => ?_⟩
      simp only [smul_eq_mul]; nlinarith
    refine ⟨hantiA, hantiB, hconcA, hconcB, ?_, ?_, ?_, ?_, ?_⟩ <;> norm_num

end CompetingBranchVariationalCrossing

/-! ##########################################################################################
    PART 5 — STRICTLY IRREDUCIBLE `.rooted` SUBSTRATE BRIDGE
    (`LivingFRKogutSusskindBridgePackage S P`, `eft_interface_bridged`) & NON-VACUOUS `N = 2` WITNESS
    ########################################################################################## -/

section RootedLivingFRKSBridge

/-- Strictly irreducible Rung-2.4C substrate bridge package (`2` own data / `2` own proof fields —
every single field strictly load-bearing and pairwise non-subsumed) wiring ANY Rung-0
`SubstrateSpec S` and Rung-2.2 `LivingSolitonEmergencePackage S` (`P`) into a shared-parameter
`5/5` rooted bundle: (1) FR `Γ_N` spin-1/2 character reduction + PSD OS-positive alternating
transfer `T_FR` (with coincident-tuple Pauli vanishing) + Slater 1-RDM charge neutrality +
conditional on a supplied Poisson solution `φ`, unique fixed-displacement KS minimizer, opposing
initial living `CliffordCLR` drifts (`K̇_direct < 0 < K̇_KS`), and KS Lyapunov `HasDerivAt ≤ 0`;
(2) disjoint-cut global anti-collapse; (3) simple-filament `Ω(a^{-2/3})` lower bound; (4) signed KS
screening shift; and (5) finite-quadrature nonlinear KS nuclear-sensitivity bound. -/
structure LivingFRKogutSusskindBridgePackage
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S) where
  a_lat : ℝ
  u_star : ℝ
  h_a_pos : 0 < a_lat
  h_u_pos : 0 < u_star

/-- **HEADLINE PART 5 (`.rooted`, `eft_interface_bridged`) — STRICTLY IRREDUCIBLE
`LivingFRKogutSusskindBridgePackage` SUBSTRATE BRIDGE (`5/5` SPINE-REACHING CONJUNCTS):**
every top-level conjunct genuinely couples `(S, P, B)` with zero dead fields, zero piggybacking,
and zero positivity echoes (honestly distinguishing shared-parameter coupling from conditional
hypotheses on supplied `f_os`, `X`, and `φ`):
1. **FR `Γ_N` Reduction, OS-Positive `T_FR` (+ Pauli Vanishing), Slater 1-RDM Neutrality &
   Conditional Fixed-Displacement KS Minimizer / Opposing Initial Living CLR Drifts / Lyapunov Descent:**
   for any `2 ≤ N`, any finite graph `(Fin M, E, src, dst)`, any FR character `χ` on `Γ_N` with
   `χ(flip 0) = χ(swap 0 1) = -1`, any single-particle OS kernel `K = osKernel lam f` (`lam ≥ 0`),
   any Slater frame `X ∈ St(N, M)`, and nuclear charges `Z_site` with `∑ Z_site = N`:
   - `χ = frChar`, `T_FR = frTwistedOSTransfer N lam f` is PSD AND vanishes on coincident tuples;
   - `q v = Z_site v - (stiefelProj X v v).re` satisfies `∑ v, q v = 0`;
   - conditional on any supplied Poisson solution `φ` with vacuum resistance `4π / B.a_lat`, there
     exists a UNIQUE global fixed-displacement KS minimizer `(f_KS, K_KS)` with `K_KS ≥ K_vac P.r_lat`,
     at the Thomson flux `f_*` and `K = K_vac P.r_lat` the direct-strain and fixed-displacement
     living `CliffordCLR` drifts have **EXACT OPPOSITE SIGNS** (`-S.η R_+(k) s_*` vs. `+S.η R_+(k) s_*`),
     and any differentiable coupling map `K` matching `ksClrDrift` at `t = 0` has exact `HasDerivAt`
     Lyapunov derivative `≤ 0` (strictly `< 0` whenever `∃ e, f_* e ≠ 0`);
2. **Disjoint-Cut Global Anti-Collapse & Simple-Filament `Ω(a^{-2/3})` Lower Bound:**
   for any `m` pairwise disjoint cuts with area `≤ A`, flux `≥ |Q|`, and thickness `m * B.a_lat ≥ d`,
   `ksGraphEnergy P.r_lat B.a_lat B.u_star f K ≥ d * A * h_ks P.r_lat B.u_star (Q / A)` (`> 0` for
   `Q ≠ 0`), AND any simple filament of distinct edges carrying `|f e| ≥ |Q| > 0` with physical length
   `S.card * B.a_lat ≥ d` obeys the `Ω(d |Q|^{4/3} a^{-2/3})` lower bound;
3. **Signed KS Screening Shift:** for screened strains `0 ≤ s_tot e ≤ s_nuc e`, the reference-subtracted
   KS screening shift is `≥ 0` (strictly `> 0` whenever `∃ e, s_tot e < s_nuc e`);
4. **Nonlinear KS Nuclear-Sensitivity Bound (`|ΔU_corr| ≤ N δ_pol`):** for any two radial nuclear
   charge profiles on a common quadrature mesh, `|U_corr Q_n2 - U_corr Q_n1| ≤ N * δ_pol`! -/
theorem canonical_living_fr_ks_periodic_table_substrate_bridge
    (S : SubstrateSpec)
    (P : LivingSolitonEmergencePackage S)
    (B : LivingFRKogutSusskindBridgePackage S P) :
    (∀ {M N : ℕ} (hN : 2 ≤ N) {E κ : Type} [Fintype E] [DecidableEq E] [Fintype κ]
      (χ : SignedPerm N → ℂ),
      χ (spOne N) = 1 → (∀ g h, χ (spMul g h) = χ g * χ h) →
      χ (spFlip ⟨0, by omega⟩) = χ (spSwap ⟨0, by omega⟩ ⟨1, by omega⟩) →
      χ (spFlip ⟨0, by omega⟩) = -1 →
      ∀ (lam : κ → ℝ), (∀ α, 0 ≤ lam α) → ∀ (f_os : κ → Fin M → ℂ)
        (src dst : E → Fin M) (X : Matrix (Fin M) (Fin N) ℂ), Xᴴ * X = 1 →
      ∀ (Z_site : Fin M → ℝ), (∑ v : Fin M, Z_site v = (N : ℝ)) →
      let q : Fin M → ℝ := fun v => Z_site v - (stiefelProj X v v).re
      (∀ g, χ g = frChar g) ∧
      (frTwistedOSTransfer N lam f_os).PosSemidef ∧
      (∀ x y : Config N (Fin M),
        ((∃ a b : Fin N, a ≠ b ∧ x a = x b) ∨ (∃ a b : Fin N, a ≠ b ∧ y a = y b)) →
        frTwistedOSTransfer N lam f_os x y = 0) ∧
      (∑ v : Fin M, q v = 0) ∧
      ∀ (φ : Fin M → ℝ),
        (∀ x, graphDiv src dst (fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e) x = q x) →
        let f_star : E → ℝ := fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e
        let s_star : E → ℝ := fun e => edgeStrain B.a_lat B.u_star (K_vac P.r_lat) (f_star e)
        (∃! p : (E → ℝ) × (E → ℝ),
          (∀ x, graphDiv src dst p.1 x = q x) ∧ (∀ e, 0 < p.2 e) ∧
          (∀ f K : E → ℝ, (∀ x, graphDiv src dst f x = q x) → (∀ e, 0 < K e) →
            ksGraphEnergy P.r_lat B.a_lat B.u_star p.1 p.2 ≤
              ksGraphEnergy P.r_lat B.a_lat B.u_star f K) ∧
          (∀ e, K_vac P.r_lat ≤ p.2 e ∧
            p.2 e = K_ks P.r_lat (edgeStrain B.a_lat B.u_star (K_vac P.r_lat) (p.1 e)))) ∧
        (∀ e : E,
          clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) =
            -S.η * R_plus (K_vac P.r_lat) * s_star e ∧
          ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat) =
            S.η * R_plus (K_vac P.r_lat) * s_star e ∧
          (f_star e ≠ 0 →
            clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) < 0 ∧
            0 < ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat))) ∧
        (∀ (K : E → ℝ → ℝ),
          (∀ e, K e 0 = K_vac P.r_lat) →
          (∀ e, HasDerivAt (K e) (ksClrDrift S.η P.r_lat (s_star e) (K e 0)) 0) →
          HasDerivAt (fun τ => ksGraphEnergy P.r_lat B.a_lat B.u_star f_star (fun e => K e τ))
            (-∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2) 0 ∧
          -∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2 ≤ 0 ∧
          ((∃ e : E, f_star e ≠ 0) →
            -∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2 < 0))) ∧
    ((∀ {E : Type} [Fintype E] [DecidableEq E] {m : ℕ} {A d Q : ℝ},
        0 < A → 0 < d →
        ∀ (C : Fin m → Finset E),
        (∀ j, (C j).Nonempty) → (∀ j₁ j₂, j₁ ≠ j₂ → Disjoint (C j₁) (C j₂)) →
        (∀ j, ((C j).card : ℝ) * B.a_lat ^ 2 ≤ A) → d ≤ (m : ℝ) * B.a_lat →
        ∀ (σ : Fin m → E → ℝ) (f K : E → ℝ),
        (∀ j, ∀ e ∈ C j, |σ j e| ≤ 1) → (∀ j, |Q| ≤ |∑ e ∈ C j, σ j e * f e|) →
        (∀ e, 0 < K e) →
        d * A * h_ks P.r_lat B.u_star (Q / A) ≤ ksGraphEnergy P.r_lat B.a_lat B.u_star f K ∧
        (Q ≠ 0 → 0 < d * A * h_ks P.r_lat B.u_star (Q / A))) ∧
      (∀ {E : Type} [Fintype E] {d Q : ℝ}, 0 < d → Q ≠ 0 →
        ∀ (S_fil : Finset E), d ≤ (S_fil.card : ℝ) * B.a_lat → ∀ (f K : E → ℝ),
        (∀ e ∈ S_fil, |Q| ≤ |f e|) → (∀ e, 0 < K e) →
        d * (2 * (K_vac P.r_lat) ^ 2 / P.r_lat) * (2 * Real.pi * Q ^ 2 / K_vac P.r_lat) /
          (B.a_lat ^ 2 + (2 * Real.pi * Q ^ 2 / (B.u_star * K_vac P.r_lat)) ^ (1 / 3 : ℝ) *
            B.a_lat ^ (2 / 3 : ℝ)) ≤
          ksGraphEnergy P.r_lat B.a_lat B.u_star f K)) ∧
    ((∀ {E : Type} [Fintype E] (s_nuc s_tot : E → ℝ),
        (∀ e, 0 ≤ s_tot e) → (∀ e, s_tot e ≤ s_nuc e) →
        0 ≤ ∑ e : E, B.a_lat ^ 3 * B.u_star *
            (ksSofteningExcess P.r_lat (s_nuc e) - ksSofteningExcess P.r_lat (s_tot e)) ∧
        ((∃ e : E, s_tot e < s_nuc e) →
          0 < ∑ e : E, B.a_lat ^ 3 * B.u_star *
            (ksSofteningExcess P.r_lat (s_nuc e) - ksSofteningExcess P.r_lat (s_tot e)))) ∧
      (∀ {I J : ℕ} (w R Q_n1 Q_n2 : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
        (ρ : Fin I → ℝ) (N δ_pol : ℝ),
        (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
        (∀ i, 0 ≤ ρ i) → (∑ i : Fin I, ρ i = N) →
        (∀ i : Fin I, ∑ j : Fin J, w j * |C j i| * |Q_n2 j - Q_n1 j| / (R j) ^ 2 ≤ δ_pol) →
        let Q_e : Fin J → ℝ := fun j => ∑ i : Fin I, C j i * ρ i
        let U_corr := fun Q_n : Fin J → ℝ =>
          ∑ j : Fin J, w j *
            (quadPolTerm P.r_lat B.u_star (R j) (Q_n j) -
             quadPolTerm P.r_lat B.u_star (R j) (Q_n j - Q_e j))
        |U_corr Q_n2 - U_corr Q_n1| ≤ N * δ_pol)) := by
  have hr4 : 4 < P.r_lat := P.h_r_gt_four
  have hr0 : 0 < P.r_lat := by linarith
  have hk : 0 < K_vac P.r_lat := K_vac_pos hr4
  have hRp : 0 < R_plus (K_vac P.r_lat) := (R_plus_bounds hk).1
  have hslope1 : phiPlusSlope P.r_lat (K_vac P.r_lat) = 1 :=
    (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr4)).2.1
  refine ⟨?_, ?_, ?_⟩
  · intro M N hN E κ _ _ _ χ hχ1 hχm hχfr hχneg lam hlam f_os src dst X hX Z_site hZsum q
    have hfr := (signedPerm_four_char_classification_and_fr_reduction hN).2.2.2.2 χ hχ1 hχm hχfr hχneg
    have hpsd := (fr_twisted_os_transfer_and_pauli_ground_state_law.1 N lam hlam f_os).2.1
    have hpauli := fr_twisted_os_transfer_and_pauli_ground_state_law.2.2.1 N lam f_os
    have htrP : ∑ v : Fin M, (stiefelProj X v v).re = (N : ℝ) := by
      have h1 : (stiefelProj X).trace = (Xᴴ * X).trace := Matrix.trace_mul_comm X Xᴴ
      rw [hX] at h1
      have hre := congrArg Complex.re h1
      simpa [Matrix.trace, Matrix.diag, Complex.re_sum] using hre
    have hneut : ∑ v : Fin M, q v = 0 := by
      dsimp [q]; rw [Finset.sum_sub_distrib, hZsum, htrP, sub_self]
    refine ⟨hfr, hpsd, hpauli, hneut, ?_⟩
    intro φ hpois f_star s_star
    have huniq := (ks_graph_strict_joint_convexity_and_unique_min src dst hr4 B.h_a_pos B.h_u_pos).2
      q ⟨f_star, hpois⟩
    have hopp : ∀ e : E,
        clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) =
          -S.η * R_plus (K_vac P.r_lat) * s_star e ∧
        ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat) =
          S.η * R_plus (K_vac P.r_lat) * s_star e ∧
        (f_star e ≠ 0 →
          clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) < 0 ∧
          0 < ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat)) := by
      intro e
      have hd1 : clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) =
          -S.η * R_plus (K_vac P.r_lat) * s_star e := by
        rw [clrDriftPlus_eq_mobility_form S.η P.r_lat (1 - s_star e) hk hr0.ne', hslope1]; ring
      have hd2 := (ks_point_charge_finiteness_and_living_clr_lyapunov hr4 B.h_u_pos S.h_η_pos).2.2.2.2.2.1 (s_star e)
      refine ⟨hd1, hd2.1, fun hne => ?_⟩
      have hspos : 0 < s_star e := by
        dsimp [s_star]; unfold edgeStrain
        have hf2 : 0 < (f_star e) ^ 2 := sq_pos_of_ne_zero hne
        positivity [B.h_a_pos, B.h_u_pos, hk, Real.pi_pos]
      have hpos := mul_pos (mul_pos S.h_η_pos hRp) hspos
      exact ⟨by linarith, hd2.2 hspos⟩
    refine ⟨huniq, hopp, fun K hK0 hKode => ?_⟩
    have hKp : ∀ e, 0 < K e 0 := fun e => by rw [hK0 e]; exact hk
    have hlyap := (ks_point_charge_finiteness_and_living_clr_lyapunov hr4 B.h_u_pos S.h_η_pos).2.2.2.2.2.2
      B.h_a_pos f_star K 0 hKp hKode
    have hst_eval : ∀ e : E, ksStatFunc P.r_lat (s_star e) (K e 0) = -(s_star e) := by
      intro e; rw [hK0 e]; unfold ksStatFunc; rw [hslope1]; field_simp [hk.ne']; ring
    have hrew : (-∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K e 0) *
          (ksStatFunc P.r_lat (s_star e) (K e 0)) ^ 2) =
        -∑ e : E, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2 := by
      congr 1; refine Finset.sum_congr rfl fun e _ => ?_
      rw [hst_eval e, hK0 e]; ring
    dsimp only at hlyap
    rw [hrew] at hlyap
    refine ⟨hlyap.1, hlyap.2.1, ?_⟩
    rintro ⟨e₀, hne₀⟩
    have hspos : 0 < s_star e₀ := by
      dsimp [s_star]; unfold edgeStrain
      have hf2 : 0 < (f_star e₀) ^ 2 := sq_pos_of_ne_zero hne₀
      positivity [B.h_a_pos, B.h_u_pos, hk, Real.pi_pos]
    have hK_ne : K e₀ 0 ≠ K_ks P.r_lat (s_star e₀) := by
      rw [hK0 e₀]
      exact ((K_ks_and_F_ks_spec_and_sandwich hr4).1 (s_star e₀) hspos.le).2.2.2.1 hspos |>.ne
    exact hlyap.2.2 ⟨e₀, hK_ne⟩
  · refine ⟨fun hA hd C hCne hCdisj harea hthick σ f K hσ hQ hK =>
        (ks_jensen_disjoint_cut_lower_bound_and_filament_blowup hr4 B.h_u_pos).2.1
          B.h_a_pos hA hd C hCne hCdisj harea hthick σ f K hσ hQ hK,
      fun hd hQ S_fil hlen f K hfQ hK =>
        (ks_jensen_disjoint_cut_lower_bound_and_filament_blowup hr4 B.h_u_pos).2.2.1
          B.h_a_pos hd hQ S_fil hlen f K hfQ hK⟩
  · refine ⟨fun s_nuc s_tot hst hscr => ?_, fun w R Q1 Q2 C ρ N δ hw hR hρ hρsum hδ => ?_⟩
    · have h := (ks_envelope_deriv_concavity_convexity_and_screening hr4 B.h_u_pos).2.2.2.2.2.1
        (fun _ => B.a_lat ^ 3) s_nuc s_tot (fun _ => pow_nonneg B.h_a_pos.le 3) hst hscr
      exact ⟨h.1, fun ⟨e₀, hlt⟩ => h.2 ⟨e₀, pow_pos B.h_a_pos 3, hlt⟩⟩
    · exact (ks_nonlinear_nuclear_sensitivity_law hr4 B.h_u_pos).2.2.1
        w R Q1 Q2 C ρ N δ hw hR hρ hρsum hδ

/-- **Concrete Non-Vacuous `N = 2, M = 3` Witness (`r_lat = 6, a_lat = 1/2, u_star = 1`):**
exercises the genuine `N = 2` FR `Γ_2` exchange leaf (`frChar (spSwap 0 1) = -1`), a **genuinely
nonzero** alternating OS transfer matrix `T_FR` built from the 3 coordinate features `eDiag`
(`T_FR (0, 1) (0, 1) = 1/2 ≠ 0` and `T_FR *ᵥ slaterDet X = slaterDet X` with `X = stdStiefelFrame 3 2`),
nuclear charge `Z_site = ![0, 1, 1]` giving nonzero neutral dipole `q = ![-1, 0, +1]` on the 2-edge
chain `0 → 1 → 2` (2 disjoint 1-edge cuts!), exact Thomson flux `f_* = ![-1, -1]`, **strictly opposing
initial living `CliffordCLR` drifts** (`K̇_direct < 0 < K̇_KS`), an **explicit initial tangent witness**
`K_lin` satisfying the CLR derivative and strictly negative Lyapunov derivative `U̇_KS(0) < 0` at
`t = 0` (not claiming an interval ODE solution), AND a strictly positive disjoint-cut anti-collapse
lower bound `> 0`! -/
theorem canonical_living_fr_ks_periodic_table_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (B : LivingFRKogutSusskindBridgePackage S P),
      P.r_lat = 6 ∧ B.a_lat = 1 / 2 ∧ B.u_star = 1 ∧
      let src : Fin 2 → Fin 3 := fun e => if e = 0 then 0 else 1
      let dst : Fin 2 → Fin 3 := fun e => if e = 0 then 1 else 2
      let eDiag : Fin 3 → Fin 3 → ℂ := fun k j => if j = k then 1 else 0
      let cfg01 : Config 2 (Fin 3) := fun p => if p = 0 then (0 : Fin 3) else 1
      let X : Matrix (Fin 3) (Fin 2) ℂ := stdStiefelFrame 3 2
      let Z_site : Fin 3 → ℝ := fun v => if v = 0 then 0 else 1
      let φ : Fin 3 → ℝ := fun v => if v = 0 then -(16 * Real.pi) else if v = 1 then -(8 * Real.pi) else 0
      let q : Fin 3 → ℝ := fun v => Z_site v - (stiefelProj X v v).re
      let f_star : Fin 2 → ℝ := fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e
      let s_star : Fin 2 → ℝ := fun e => edgeStrain B.a_lat B.u_star (K_vac P.r_lat) (f_star e)
      let K_lin : Fin 2 → ℝ → ℝ := fun e t =>
        K_vac P.r_lat + t * ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat)
      frChar (spSwap (0 : Fin 2) 1) = -1 ∧
      frTwistedOSTransfer 2 (fun _ : Fin 3 => 1) eDiag cfg01 cfg01 = (1 / 2 : ℂ) ∧
      frTwistedOSTransfer 2 (fun _ : Fin 3 => 1) eDiag *ᵥ slaterDet X = (1 : ℂ) • slaterDet X ∧
      Xᴴ * X = 1 ∧
      (∑ v : Fin 3, Z_site v = ((2 : ℕ) : ℝ)) ∧
      (∀ x, graphDiv src dst f_star x = q x) ∧
      (∀ e : Fin 2, f_star e = -1) ∧
      (∀ e : Fin 2, clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) < 0 ∧
        0 < ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat)) ∧
      HasDerivAt (fun t => ksGraphEnergy P.r_lat B.a_lat B.u_star f_star (fun e => K_lin e t))
        (-∑ e : Fin 2, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2) 0 ∧
      (-∑ e : Fin 2, B.a_lat ^ 3 * B.u_star * S.η * R_plus (K_vac P.r_lat) * (s_star e) ^ 2) < 0 ∧
      0 < (1 : ℝ) * (1 / 4 : ℝ) * h_ks P.r_lat B.u_star ((-1 : ℝ) / (1 / 4 : ℝ)) ∧
      (1 : ℝ) * (1 / 4 : ℝ) * h_ks P.r_lat B.u_star ((-1 : ℝ) / (1 / 4 : ℝ)) ≤
        ksGraphEnergy P.r_lat B.a_lat B.u_star f_star (fun _ => K_vac P.r_lat) := by
  obtain ⟨S, P, hr6, _, _, _, _⟩ := canonical_living_soliton_instantiation
  let B : LivingFRKogutSusskindBridgePackage S P :=
    { a_lat := 1 / 2
      u_star := 1
      h_a_pos := by norm_num
      h_u_pos := by norm_num }
  let src : Fin 2 → Fin 3 := fun e => if e = 0 then 0 else 1
  let dst : Fin 2 → Fin 3 := fun e => if e = 0 then 1 else 2
  let eDiag : Fin 3 → Fin 3 → ℂ := fun k j => if j = k then 1 else 0
  let cfg01 : Config 2 (Fin 3) := fun p => if p = 0 then (0 : Fin 3) else 1
  let X : Matrix (Fin 3) (Fin 2) ℂ := stdStiefelFrame 3 2
  let Z_site : Fin 3 → ℝ := fun v => if v = 0 then 0 else 1
  let φ : Fin 3 → ℝ := fun v => if v = 0 then -(16 * Real.pi) else if v = 1 then -(8 * Real.pi) else 0
  let q : Fin 3 → ℝ := fun v => Z_site v - (stiefelProj X v v).re
  let f_star : Fin 2 → ℝ := fun e => (4 * Real.pi / B.a_lat)⁻¹ * graphGrad src dst φ e
  let s_star : Fin 2 → ℝ := fun e => edgeStrain B.a_lat B.u_star (K_vac P.r_lat) (f_star e)
  let K_lin : Fin 2 → ℝ → ℝ := fun e t =>
    K_vac P.r_lat + t * ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat)
  have hfr_swap : frChar (spSwap (0 : Fin 2) 1) = -1 := by
    have h01 : (0 : Fin 2) ≠ 1 := by decide
    simp [frChar, signedPermChar, spSwap, spPure, boolSignC, permSignC_swap h01]
  have hdiag_spec := (fr_twisted_os_transfer_and_pauli_ground_state_law.2.2.2 3 2 (fun _ => 1)).2
    (by omega) (fun _ => zero_le_one) (fun _ _ _ => le_rfl)
  have hX : Xᴴ * X = 1 := hdiag_spec.1
  have hT_slater : frTwistedOSTransfer 2 (fun _ : Fin 3 => 1) eDiag *ᵥ slaterDet X =
      (1 : ℂ) • slaterDet X := by
    simpa [eDiag, X] using hdiag_spec.2.1
  have hT_01 : frTwistedOSTransfer 2 (fun _ : Fin 3 => 1) eDiag cfg01 cfg01 = (1 / 2 : ℂ) := by
    rw [fr_twisted_os_transfer_and_pauli_ground_state_law.2.1]
    have hK : ∀ i j : Fin 3, osKernel (fun _ : Fin 3 => (1 : ℝ)) eDiag i j = if i = j then 1 else 0 := by
      intro i j
      fin_cases i <;> fin_cases j <;> simp [osKernel, eDiag]
    have hdet : (Matrix.of fun a b : Fin 2 => osKernel (fun _ : Fin 3 => (1 : ℝ)) eDiag (cfg01 a) (cfg01 b)).det = 1 := by
      rw [Matrix.det_fin_two]
      simp [cfg01, hK]
    rw [hdet]
    norm_num
  have hZ : ∑ v : Fin 3, Z_site v = ((2 : ℕ) : ℝ) := by
    simp [Z_site, Fin.sum_univ_three]
    norm_num
  have hf_val : ∀ e : Fin 2, f_star e = -1 := by
    intro e
    fin_cases e
    · dsimp [f_star, B, graphGrad, src, dst, φ]
      have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
      field_simp [hpi]; ring
    · dsimp [f_star, B, graphGrad, src, dst, φ]
      have hpi : Real.pi ≠ 0 := Real.pi_ne_zero
      field_simp [hpi]; ring
  have hpois : ∀ x : Fin 3, graphDiv src dst f_star x = q x := by
    intro x
    fin_cases x <;>
      simp [graphDiv, Fin.sum_univ_two, src, dst, hf_val, q, Z_site, stiefelProj, X,
        stdStiefelFrame, Matrix.mul_apply, Matrix.conjTranspose_apply]
  have hbridge := canonical_living_fr_ks_periodic_table_substrate_bridge S P B
  have hfr_id : frChar (spFlip (⟨0, by omega⟩ : Fin 2)) = -1 := by
    simp [frChar, signedPermChar, spFlip, boolSignC, permSignC_one]
  have hfr_eq : frChar (spFlip (⟨0, by omega⟩ : Fin 2)) =
      frChar (spSwap (⟨0, by omega⟩ : Fin 2) ⟨1, by omega⟩) := by
    rw [hfr_id]
    exact hfr_swap.symm
  have hpart1 := (hbridge.1 (M := 3) (N := 2) (by omega) (E := Fin 2) (κ := Fin 3)
    frChar (signedPermChar_one true true) (signedPermChar_mul true true)
    hfr_eq hfr_id
    (fun _ => 1) (fun _ => zero_le_one) eDiag src dst X hX Z_site hZ).2.2.2.2 φ hpois
  have hopp : ∀ e : Fin 2, clrDriftPlus S.η P.r_lat (1 - s_star e) (K_vac P.r_lat) < 0 ∧
      0 < ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat) := fun e =>
    (hpart1.2.1 e).2.2 (by change f_star e ≠ 0; rw [hf_val e]; norm_num)
  have hK0 : ∀ e : Fin 2, K_lin e 0 = K_vac P.r_lat := fun e => by simp [K_lin]
  have hKode : ∀ e : Fin 2,
      HasDerivAt (K_lin e) (ksClrDrift S.η P.r_lat (s_star e) (K_lin e 0)) 0 := by
    intro e
    rw [hK0 e]
    have h1 := (hasDerivAt_const (0 : ℝ) (K_vac P.r_lat)).add
      ((hasDerivAt_id (0 : ℝ)).mul_const (ksClrDrift S.η P.r_lat (s_star e) (K_vac P.r_lat)))
    convert h1 using 1; ring
  have hlyap := hpart1.2.2 K_lin hK0 hKode
  have hlyap_neg := hlyap.2.2 ⟨0, by change f_star 0 ≠ 0; rw [hf_val 0]; norm_num⟩
  -- Two disjoint 1-edge cuts C 0 = {0}, C 1 = {1}, A = 1/4, d = 1, Q = -1
  let C : Fin 2 → Finset (Fin 2) := fun j => {j}
  have hcut := hbridge.2.1.1 (m := 2) (A := 1 / 4) (d := 1) (Q := -1) (by norm_num) (by norm_num) C
    (fun j => Finset.singleton_nonempty j)
    (fun j₁ j₂ hne => Finset.disjoint_singleton.mpr hne)
    (fun j => by simp [C, B]; norm_num)
    (by dsimp [B]; norm_num)
    (fun _ _ => 1) f_star (fun _ => K_vac P.r_lat)
    (fun _ _ _ => by norm_num)
    (fun j => by simp [C, hf_val j])
    (fun _ => K_vac_pos P.h_r_gt_four)
  exact ⟨S, P, B, hr6, rfl, rfl, hfr_swap, hT_01, hT_slater, hX, hZ, hpois, hf_val, hopp,
    hlyap.1, hlyap_neg, hcut.2 (by norm_num), hcut.1⟩

end RootedLivingFRKSBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 98)
    ########################################################################################## -/

section RegisteredNodes

def node_fr_spin_statistics_framed_exchange_and_os_alternating_transfer_law : NodeMeta :=
  { decl := ``fr_spin_statistics_framed_exchange_and_os_alternating_transfer_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod36.{quatToSO3, quatToSO3Mat, quatToSO3_kernel_and_fibers, spinZQuat}, Mod40.{osKernel}, Mod97.{osFeatureMat, osKernelN, permMat, antisymProj, sectorProj_properties, slaterDet, slaterDet_antisym_pauli_and_unitary_cov}, Mathlib.{Equiv.Perm.isConj_swap, Equiv.Perm.swap_induction_on', Matrix.det_apply', Finset.orderEmbOfFin}",
      "MODEL: unit-quaternion Q_8 lifts qI/qJ/qK inside unitary H = SU(2), simultaneous spatial/isorotation framedAction (g, h) (x, q) = (R(h) x, g q h^{-1}), based S^3 homotopy spin4piHomotopy, signed-permutation group SignedPerm N = (Z_2)^N rtimes S_N with four characters signedPermChar, and alternating OS transfer matrix frTwistedOSTransfer N lam f = P_alt * Z_N * P_alt",
      "SCOPE: proves directly in the registered headline (1) Q_8 -> V_4 commutator qK * qI * qK^{-1} * qI^{-1} = -1 in ker(quatToSO3) with projected SO(3) commutation, plus the adversarial scalar-character no-go (every 1D homomorphism H ->* C^* on any subgroup containing qI, qK sends -1 to +1); (2) explicit continuous framed 2-Skyrmion attractive-channel exchange path A (proved Continuous pathA, distinct centers for d != 0, preserving perpendicular relative orientation at all t) with signed-permutation holonomy frChar(spSwap 0 1) = -1, paired with positive control path B (proved Continuous pathB) swapping the exact same centers with lifted holonomy frChar(spMul (spFlip 0) (spSwap 0 1)) = +1; (3) explicit continuous based S^3 null-homotopy contracting spinZQuat(4 pi t) to 1 with fixed endpoints while spinZQuat(2 pi) = -1 != 1; (4) exact 4-character classification & distinctness of Gamma_N (N >= 2), intermediate 4 -> 2 reduction under flip = swap, and unique reduction to frChar under spin-1/2 (flip = -1); and (5) exact OS Gram factorization, PSD reflection positivity (including symmetric diagonal weights D^H T_FR D), Karlin-McGregor determinant formula (N!)^{-1} det[K(x_a, y_b)], Pauli vanishing on coincident spin-orbital tuples, vanishing for M < N, and exact diagonal top eigenvalue prod_{a < N} mu_a attained by slaterDet (strictly < mu_0^N iff exists a, mu_a < mu_0, assuming M > 0 and strictly positive weights forall k, 0 < mu k). HARD BOUNDARY: shrinks the finite-particle scalar exchange-sector choice to one topological Z_2 superselection bit conditional on the continuum FR identification (exchange ~ 2 pi rotation); does not derive the continuum FR homotopy on the unconstrained lattice (S^3)^{L^3} or electron-soliton identification; planned numerical companion: EXP-LP-098A"
    ],
    title := "PART 1 (MOD 98) — FINKELSTEIN–RUBINSTEIN `ℤ₂` SPIN-STATISTICS, FRAMED 2-SKYRMION EXCHANGE + CONTROL, BASED `S³` HOMOTOPY & OS-POSITIVE ALTERNATING TRANSFER",
    paper := "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean (Module 98, Part 1)" }

def node_ks_fixed_displacement_dual_electrostatics_and_anti_collapse_law : NodeMeta :=
  { decl := ``ks_fixed_displacement_dual_electrostatics_and_anti_collapse_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.{R_plus, R_plus_bounds, R_plus_deriv_and_curvature_bounds, phiPlusSlope, phiPlusSlope_strictMonoOn, phiPlusSlope_gt_linear, phiPlus, phiPlus_hasDerivAt, phiPlus_strictConvexOn, phiPlus_coercive, bondFreeEnergy, K_eq, K_eq_spec, K_eq_eq_of_slope, K_vac, K_vac_pos, e_vac, B_bag_pos, E_clr, E_clr_le_bondFreeEnergy}, Mod97.{graphDiv, edgeStrain}, Mathlib.{IsCompact.exists_isMinOn, ConvexOn.map_sum_le, integral_rpow, intervalIntegral.intervalIntegrable_rpow', intervalIntegral.integral_comp_mul_left}",
      "MODEL: fixed-displacement classical Hamiltonian living electrostatic energy ksGraphEnergy r a u_* f K = sum_e [2 pi K_vac f_e^2 / (a K_e) + a^3 u_* g_vac(r, K_e)] (permittivity eps = K / K_vac), equilibrium coupling K_ks r s >= K_vac r, equilibrium envelope F_ks r s, softening excess ksSofteningExcess r s, reduced flux-density energy h_ks r u_* x, electric field E_ks_field, and living CliffordCLR driving drift ksClrDrift",
      "SCOPE: completely eliminates Module 97's No-Go Wall #2 for the fixed-displacement constitutive model with zero new substrate parameters: proves directly in the registered headline (1) exact two-sided analytic sandwich k max(1, s^{1/3}) <= K_ks <= (r/2)(1 + s^{1/3}) and (2 k^2 / r) s / (1 + s^{1/3}) <= F_ks <= min(k s, (3/2) k s^{2/3}); (2) exact negative-strain Legendre-Fenchel dual linking F_ks directly to Module 93's E_clr(r, -E^2 / (8 pi u_* k)); (3) strict joint convexity and global existence/uniqueness of (f_*, K_*) on {graphDiv f = q} x (0, infty)^E with K_* >= K_vac (zero melting); (4) exact C^1 derivative F_ks'(s) = k^2 / K_ks, strict concavity in s, reference-subtracted screening shift Delta U_KS >= 0 (strictly > 0 whenever exists e, 0 < w e and s_tot e < s_nuc e), and simultaneous strict convexity of h_ks in flux f; (5) Jensen disjoint-cut a-independent global lower bound U_graph >= d A h_ks(Q / A) > 0 AND simple-filament Omega(d |Q|^{4/3} a^{-2/3}) -> +infty blowup as a -> 0+; and (6) Born-Infeld-like point-charge field bound |E_ks(D)| <= min(|D|, (8 pi u_* k)^{1/3} |D|^{1/3}), integrable radial potential majorant 3 (8 pi u_* k |Q|)^{1/3} R^{1/3}, certified IntervalIntegrable finite-radius radial self-energy on 0..R with dominated upper bound and exact finite-radius rescaling U_rad(Q; sqrt(|Q|) X) = |Q|^{3/2} U_rad(1; X) (infinite-domain R -> infty convergence and phi_Q(0) = 3 U_point(Q)/(2 Q) are left to planned numerical verification), and living CliffordCLR ODE (dK/dt != 0) repulsion from 0 (ksClrDrift > 0 on (0, K_vac)) + exact Lyapunov HasDerivAt <= 0 (< 0 off equilibrium). HARD BOUNDARY: applies to classical continuous-flux fixed-displacement electrostatics with constitutive law eps = K / K_vac; Module 97's No-Go Wall #2 remains valid for the original capped direct-strain model; independent Cartesian edge couplings retain continuum cubic anisotropy relative to the isotropic radial model; planned numerical companion: EXP-LP-098B"
    ],
    title := "PART 2 (MOD 98) — FIXED-DISPLACEMENT KOGUT–SUSSKIND DUAL LIVING ELECTROSTATICS, JENSEN ANTI-COLLAPSE & LIVING `CliffordCLR` REPULSION (WALL #2 RESOLVED)",
    paper := "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean (Module 98, Part 2)" }

def node_skyrmion_valley_and_nonlinear_ks_nuclear_sensitivity_law : NodeMeta :=
  { decl := ``skyrmion_valley_and_nonlinear_ks_nuclear_sensitivity_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.{K_eq, K_eq_monotone, K_vac, K_vac_pos}, Mod98.Part2.{K_ks, F_ks, ksSofteningExcess, E_ks_field, ks_exact_negative_strain_dual, ks_envelope_deriv_concavity_convexity_and_screening}, Mathlib.{exists_hasDerivAt_eq_slope, intermediate_value_Icc, integral_rpow}",
      "MODEL: continuous fixed-Z symmetry-Coulomb functional skyrmionValleyEnergy c_s c_C Z B = c_s (B - 2 Z)^2 / B + c_C Z^2 B^{-1/3} (recast via x = B^{1/3} as x^6 = Z^2 (4 + beta x^2)), inverse constitutive map D_ks_of_E, and radial quadrature polarization term quadPolTerm",
      "SCOPE: proves directly in the registered headline (1) existence, uniqueness, B_*(Z) > 2 Z, strict Z-monotonicity, and strictly increasing neutron-excess ratio B_*(Z)/(2 Z) = sqrt(1 + beta x_*^2 / 4) for the continuous fixed-Z symmetry-Coulomb minimizer; (2) exact 1-Lipschitz KS dielectric field law 0 <= E_ks(D_2) - E_ks(D_1) <= D_2 - D_1 (proved purely via 1-strong monotonicity of D_ks_of_E without C^2 calculus); (3) exact finite-quadrature nonlinear dielectric perturbation bound |U_corr(Q_n2) - U_corr(Q_n1)| <= N delta_pol AND its explicit composition with uniform neutral (N) and cation (N - 1) X2C bounds into total-energy |E_tot2(x_2) - E_tot1(x_1)| <= N (delta_X2C + delta_pol) and ionization |IE_2 - IE_1| <= (2 N - 1) (delta_X2C + delta_pol); and (4) radial point-vs-finite KS potential majorant integral 6 (8 pi u_* k Z)^{1/3} R_c^{1/3}. HARD BOUNDARY: skyrmionValleyEnergy is a conditional continuous Maxwell-Coulomb nuclear model (physical nuclear stability additionally requires bulk/surface/pairing energies, integer B, and an independent derivation of c_s and the baryon-to-charge radius calibration); planned numerical companion: EXP-LP-098C"
    ],
    title := "PART 3 (MOD 98) — CONDITIONAL SKYRMION SYMMETRY–COULOMB VALLEY & NONLINEAR KS NUCLEAR-SENSITIVITY BOUND (`|ΔE_N| ≤ N (δ_X2C + δ_pol)`)",
    paper := "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean (Module 98, Part 3)" }

def node_competing_branch_variational_crossing_and_counterexample_law : NodeMeta :=
  { decl := ``competing_branch_variational_crossing_and_counterexample_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{intermediate_value_Icc, ConcaveOn}",
      "MODEL: competing variational branch minima E_A(t), E_B(t) of parameterized functionals H_A(t, x), H_B(t, y) on [t_lo, t_hi], plus piecewise-linear decreasing concave counterexample E_A(t) = min(-t, 3 - 4 t), E_B(t) = 1 - 3 t",
      "SCOPE: proves (1) crossing existence on (t_lo, t_hi) for continuous branches with opposite endpoint ordering; (2) exact unique crossing under uniform pointwise slope separation (H_B(t_2, y) - H_B(t_1, y)) - (H_A(t_2, x) - H_A(t_1, x)) <= -mu (t_2 - t_1) (via variational competitor inequalities); and (3) explicit double-crossing counterexample showing individual branch monotonicity and concavity alone do not force unique crossing. HARD BOUNDARY: abstract variational crossing criterion; actual Au (5d^10 6s^1 vs 5d^9 6s^2) competing-basin energies across Paper 07D's alpha_EM^{-1} band are targeted by planned companion experiment EXP-LP-098C"
    ],
    title := "PART 4 (MOD 98) — COMPETING-BRANCH VARIATIONAL LEVEL-CROSSING CRITERION & DOUBLE-CROSSING COUNTEREXAMPLE",
    paper := "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean (Module 98, Part 4)" }

def node_canonical_living_fr_ks_periodic_table_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_fr_ks_periodic_table_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec, canonicalSubstrate_exists}, Mod93.{LivingSolitonEmergencePackage, canonical_living_soliton_instantiation, R_plus, R_plus_bounds, phiPlusSlope, clrDriftPlus, clrDriftPlus_eq_mobility_form, K_eq_spec, K_vac, K_vac_pos}, Mod95.{stiefelProj}, Mod97.{graphDiv, graphGrad, edgeStrain}, Mod98.Parts1-3",
      "MODEL: strictly irreducible (2 own data / 2 own proof fields: a_lat > 0, u_star > 0) bridge package LivingFRKogutSusskindBridgePackage S P wiring Rung-0 SubstrateSpec S and Rung-2.2 LivingSolitonEmergencePackage S into a shared-parameter 5/5 rooted bundle covering FR Gamma_N reduction, OS-positive alternating transfer T_FR (+ Pauli vanishing), Slater 1-RDM neutrality, conditional fixed-displacement KS minimizer & opposing initial living CLR drifts + KS Lyapunov HasDerivAt, disjoint-cut anti-collapse, simple-filament Omega(a^{-2/3}) lower bound, signed KS screening shift, and nonlinear KS nuclear sensitivity",
      "SCOPE: strictly zero-piggybacking, zero-dead-field rooted bridge (4/4 own fields strictly load-bearing, 5/5 top-level spine-reaching conjuncts, zero positivity echoes) deriving from shared (S, P, B) parameters: (1) FR Gamma_N reduction to frChar, PSD OS-positive T_FR with coincident-tuple Pauli vanishing, exact Slater 1-RDM neutrality sum_v q_v = 0, and conditional on a supplied Poisson solution phi, unique global fixed-displacement KS minimizer (f_KS, K_KS) with K_KS >= K_vac(P.r_lat), exact opposing initial living CliffordCLR drifts (-S.eta R_+(k) s_* < 0 < +S.eta R_+(k) s_* when f_* != 0), and exact KS Lyapunov HasDerivAt <= 0 (< 0 whenever exists e, f_* e != 0); (2) disjoint-cut a-independent global anti-collapse lower bound d A h_ks(Q / A) <= ksGraphEnergy (> 0 for Q != 0); (3) simple-filament Omega(d |Q|^{4/3} a^{-2/3}) lower bound; (4) signed KS screening shift >= 0 (> 0 whenever exists e, s_tot e < s_nuc e); and (5) exact finite-quadrature nonlinear nuclear sensitivity |U_corr(Q_n2) - U_corr(Q_n1)| <= N delta_pol. Non-vacuity is constructively witnessed at N = 2, M = 3, r_lat = 6, a_lat = 1/2, u_star = 1 by canonical_living_fr_ks_periodic_table_instantiation (exercising frChar(swap 0 1) = -1, a genuinely nonzero alternating transfer T_FR (0,1) (0,1) = 1/2 with T_FR *ᵥ slaterDet X = slaterDet X for X = stdStiefelFrame 3 2, nonzero dipole q = ![-1, 0, +1] on a 2-edge chain, opposing initial living drifts, explicit initial tangent witness K_lin with Udot_KS(0) < 0 at t = 0, and strictly positive 2-cut lower bound). HARD BOUNDARY (eft_interface_bridged): character reduction, OS transfer PSD, Slater neutrality, and Poisson-conditional KS minimization share (S, P, B) without deriving X from f_os or proving graph connectivity without phi; explicitly retains (a) FR covering-space identification, nontrivial Z_2 sector selection, and electron-soliton identification; (b) classical continuous-flux constitutive identification eps = K / K_vac and electrical unit scale; (c) conditional nuclear packing/symmetry-energy parameters and helium length/energy calibrations; and (d) PDG-conditioned upstream alpha_EM matching, X2C reduction, HF/correlation boundary, and finite numerical resolution targeted by planned companion experiments EXP-LP-098A/B/C"
    ],
    title := "PART 5 (MOD 98) — STRICTLY IRREDUCIBLE `LivingFRKogutSusskindBridgePackage` SUBSTRATE BRIDGE & `N = 2` WALL-REMOVAL SYNTHESIS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean (Module 98, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei

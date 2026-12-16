/-
Rung 2 (matter / 3D — Rung 2.4D) — CONDITIONAL TOP-DOWN 2-LOOP `Sp(4)` CONFINEMENT & `S_3c`
GAUGE/THRESHOLD UNDERDETERMINATION + EXACT 1-LOOP `MS̄(M_Z) → OS(0)` QED MATCHING, SHARPER
KOGUT–SUSSKIND RESPONSE LIPSCHITZ LAW & ACTUAL FINITE-MESH MANY-ELECTRON `u_*`-PLATEAU BOUND
(COVERING X2C, NONLINEAR KS DIELECTRIC & POINT-MODE DISCRETE BARE-LINEARIZATION SUBTRACTION),
BUCKINGHAM-Π SCALE INVARIANCE & DIMENSIONAL-ANCHOR NO-GO, EXACT COMPLEX GRASSMANN HESSIAN
CURVATURE / INEXACT NEWTON DESCENT / STEIHAUG–TOINT NEGATIVE-CURVATURE TRUST-REGION BOUNDARY
LEMMA, AND STRICTLY IRREDUCIBLE `.rooted` SUBSTRATE BRIDGE (Module 99).

Strictly aligned with:
  - Module 62: `Foundation/Rung2_Matter_3D/UnifiedPhysicsInterface.lean`
  - Module 91: `Foundation/Rung2_Matter_3D/LivingMatrixTreeOrbifoldLiftAndPrecisionUnificationClosure.lean`
  - Module 93: `Foundation/Rung2_Matter_3D/LivingHotSoupDerrickVirialAndSolitonEmergence.lean`
  - Module 95: `Foundation/Rung2_Matter_3D/LivingStiefelManifoldPeriodicTableAndCouplingAtlas.lean`
  - Module 97: `Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean`
  - Module 98: `Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean`
  - Planned Companion Experiments: `EXP-LP-099A`, `EXP-LP-099B`, `EXP-LP-099C`.

Five load-bearing theorem parts (`0 sorry`, strictly `[propext, Classical.choice, Quot.sound]`,
`0 native_decide`, `0 set_option`, `0` custom axioms, `0` warnings, zero user-defined global instances):
  1. **Part 1 (`.mathematics`) — Conditional Top-Down 2-Loop `Sp(4)` Confinement Law, 3-Stage `S_3c`
     Downward Running, Exact 1-Loop `MS̄(M_Z) → OS(0)` QED Matching & Threshold Underdetermination**
     (`conditional_top_down_sp4_confinement_s3c_qed_matching_and_underdetermination_law`):
     - Exact integrated 2-loop isolated gauge confinement log
       `twoLoopConfLog b₀ b₁ x_U x_IR = (2π / b₀) * ((x_U - x_IR) - a * log ((x_U + a) / (x_IR + a)))`
       with exact `HasDerivAt` in `x_U` (`> 0`) and `x_IR` (`< 0`), strict endpoint monotonicity,
       strict 2-loop shortening `< (2π / b₀) * (x_U - x_IR)` for `b₁ > 0`, and strict monotonicity
       along the `Sp(4)` fundamental Weyl ladder `n_W1 < n_W2 ≤ 16`;
     - Exact 3-stage `S_3c` downward 1-loop inverse couplings from Module 91's rational betas
       yielding `A(M_Z) = (5/3) x_1U + x_2U + (1/(2π)) ((4/3) t_1 + (19/3) t_hc + (11/3) t_3)`
       and `x_3(M_Z) = x_3U - (5/(2π)) t_hc - (7/(2π)) t_3`;
     - Exact 1-loop `MS̄(M_Z) → OS(0)` QED matching `alphaOSInvFullSM` (including the finite W-boson
       term `-1/(6π)`, `-(7/(4π)) L_W`, and full-SM `+(4/(9π)) L_t`), exact equivalence with the
       top-decoupled form `alphaOSInvTopDecoupled` (zero double-counting), and exact `-1/(6π)`
       offset from the omitted-finite-W truncation;
     - **Conditional Underdetermination Theorem:** even with UV slab couplings `(x_1U, x_2U, x_3U)`,
       `t_1`, and all fermion/W log ratios fixed, strictly varying `x_U`, `x_IR`, `n_W`, or the IR
       misalignment `t_3 = ln(Λ_IR / M_Z)` strictly shifts both `α_OS⁻¹(0)` and `α_3⁻¹(M_Z)`, and
       every real target shift `ΔA` is uniquely realized by `t_3' = t_3 + (6π / 11) ΔA`.
  2. **Part 2 (`.mathematics`) — Sharper KS Response Lipschitz Law, Pointwise/Pairwise Nuclear
     Potential `u_*`-Continuity & Actual Finite-Mesh Many-Electron Variational `u_*`-Plateau Bound**
     (`ks_sharper_lipschitz_pairwise_potential_and_finite_mesh_plateau_law`):
     - Defines `ksGamma r := 1 - K_vac r * R_plus_deriv (K_vac r) / R_plus (K_vac r) ∈ (0, 1)`
       from Module 93's `R_plus_deriv_and_curvature_bounds` and proves `Φ''_⊕(r, K) ≥ γ k / K²`
       for `K ≥ k`, yielding the sharper KS response Lipschitz law
       `0 ≤ ksFrac r s₂ - ksFrac r s₁ ≤ (s₂ - s₁) / ksGamma r` (`0 ≤ s₁ ≤ s₂`);
     - Deduces the exact pointwise field continuity bound
       `|E_ks_field r u₂ D - E_ks_field r u₁ D| ≤ |D|³ / (8π k γ) * |u₁⁻¹ - u₂⁻¹|`, certified
       improper-integral `IntegrableOn` nuclear softening potential `ksSofteningPot r u Z R` on
       `(R, ∞)` obeying `0 ≤ ΔV_u(R) ≤ min(Z / R, Z³ / (40π k γ u R⁵))`, AND exact pairwise
       continuity `0 < ΔV_{u₁}(R) - ΔV_{u₂}(R) ≤ Z³ / (40π k γ R⁵) * (u₁⁻¹ - u₂⁻¹)` for
       `0 < u₁ < u₂, Z > 0, R > 0`;
     - **Part 2b (Actual Finite-Mesh Many-Electron Functional Bound):** covers ALL THREE
       `u`-dependent terms of the production solver — (i) one-electron Hermitian X2C trace
       `|Re Tr(Xᴴ h_2 X) - Re Tr(Xᴴ h_1 X)| ≤ N δ_h` for `Xᴴ X = 1`, (ii) reference-subtracted
       nonlinear KS dielectric energy `U_corr(u, ρ)`, and (iii) point-mode discrete bare-nucleus
       linearization subtraction `U_bare(u, ρ)` (`subBare : Bool`) — deriving directly from these
       constituent terms (with `u`-independent two-electron energy `E_2e`) the exact `sInf` bound,
       attained global-minimizer bound `|E_tot(u₂, x₂) - E_tot(u₁, x₁)| ≤ N (δ_h + δ_pol)`, and
       neutral–cation ionization bound `|IE(u₂) - IE(u₁)| ≤ (2 N - 1) (δ_h + δ_pol)` with
       `δ_pol = (|u₁⁻¹ - u₂⁻¹| / (8π k γ)) max_i ∑_j (w_j |C_{ji}| / R_j⁶) (M_j³ + |Q_{n,j}|³)`.
  3. **Part 3 (`.mathematics`) — Buckingham-Π Scale Invariance of `u_*^{au}` & Dimensionless
     `IE_Z / IE_H` + Dimensional-Anchor No-Go Theorem**
     (`buckingham_pi_uStar_invariance_and_dimensional_anchor_nogo_law`):
     - Proves exact scale invariance of `uStarAU C_QCD Lam_QCD m_phys alpha = C_QCD (Lam_QCD / m_phys)⁴ / alpha⁵`
       under `(m_phys, Lam_QCD) ↦ (λ m_phys, λ Lam_QCD)` (`λ > 0`), links `hartreeEnergyUnit`
       directly to Module 97's `relativistic_dirac1s_alpha_band_and_unit_scaling_law`, proves exact
       invariance of dimensionless ratios `IE_Z / IE_H` whenever the denominator is nonzero, and
       proves the **Dimensional-Anchor No-Go Theorem** showing no function of scale-invariant
       dimensionless observables can recover any nonzero SI atomic energy `m_phys α² e₀`.
  4. **Part 4 (`.mathematics`) — Exact Complex Grassmann Hessian Curvature Formula, `U(N)` Gauge
     Covariance, Inexact Newton Descent & Steihaug–Toint Negative-Curvature Trust-Region Lemma**
     (`complex_grassmann_hessian_inexact_newton_and_steihaug_boundary_law`):
     - Reuses Module 95's `realFrob`, `frobNormSq`, `stiefelProj`, `horizGrad` to define
       `grassmannHess X YX DY_D D := (1 - stiefelProj X) * DY_D - D * (Xᴴ * YX)`;
     - Proves exact horizontal tangency `Xᴴ * grassmannHess = 0`, exact `HasDerivAt` Riemannian
       ambient derivative of `t ↦ (1 - X_t X_tᴴ) Y_t` projecting under `(1 - P)` identically onto
       `grassmannHess` (certifying the curvature term `-D (Xᴴ Y_X)`), exact right-`U(N)` gauge
       covariance, Cauchy–Schwarz for `realFrob`, **Inexact Newton Descent**
       `realFrob G p ≤ -(1 - θ) m frobNormSq p < 0`, and the **Steihaug–Toint Negative-Curvature
       Trust-Region Boundary Lemma** (unique positive root `τ_* > 0` achieving `‖p_k + τ_* d‖_F² = Δ²`
       and globally minimizing the quadratic model along `[0, τ_*]` with strict decrease).
  5. **Part 5 (`.rooted`, `eft_interface_bridged`) — Strictly Irreducible
     `LivingConditionalAlphaPlateauBridgePackage` Substrate Bridge & Concrete Witness**
     (`canonical_living_conditional_alpha_plateau_substrate_bridge` &
     `canonical_living_conditional_alpha_plateau_instantiation`):
     - Strictly irreducible 4-field package (`u_lo, u_hi`, `0 < u_lo < u_hi`) wiring Rung-0
       `SubstrateSpec S` and Rung-2.2 `LivingSolitonEmergencePackage S` across `7/7` spine-reaching
       conjuncts and constructively witnessed non-vacuously at `r_lat = 6, u_lo = 1, u_hi = 2, Z = 1,
       R = 1, n_W = 10`, plus an explicit `2 × 1` Grassmann Newton & Steihaug–Toint witness.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.LivingMatrixTreeOrbifoldLiftAndPrecisionUnificationClosure
import Foundation.Rung2_Matter_3D.LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei

namespace Foundation.Rung2.LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton

open scoped BigOperators Matrix ComplexConjugate
open Real Finset Set Matrix Filter Topology MeasureTheory
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.LivingMatrixTreeOrbifoldLiftAndPrecisionUnificationClosure
  (b1_SM b2_SM b3_SM db1_QD db2_QD db3_QD db1_L db2_L db3_L)
open Foundation.Rung2.LivingHotSoupDerrickVirialAndSolitonEmergence
  (R_plus R_plus_deriv R_plus_deriv2 R_plus_bounds R_plus_deriv_and_curvature_bounds
   R_plus_div_id_strictAntiOn phiPlusSlope phiPlusSlopeDeriv phiPlusSlope_pos_eq
   phiPlusSlope_hasDerivAt phiPlusSlope_continuousOn K_eq_spec K_vac K_vac_pos
   LivingSolitonEmergencePackage canonical_living_soliton_instantiation)
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (realFrob frobNormSq stiefelProj horizGrad
   realFrob_eq_trace_re realFrob_comm realFrob_add_left realFrob_add_right
   realFrob_sub_left realFrob_sub_right realFrob_neg_right
   frobNormSq_eq_sum_normSq frobNormSq_nonneg frobNormSq_eq_zero_iff
   stiefelProj_unitary_invariant)
open Foundation.Rung2.LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer
  (dirac1sRestFrac dirac1sHartree relativistic_dirac1s_alpha_band_and_unit_scaling_law)
open Foundation.Rung2.LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei
  (ksStatFunc K_ks F_ks ksSofteningExcess E_ks_field ksClrDrift quadPolTerm
   K_ks_and_F_ks_spec_and_sandwich ks_envelope_deriv_concavity_convexity_and_screening
   ks_point_charge_finiteness_and_living_clr_lyapunov)

noncomputable section

/-! ##########################################################################################
    PART 1 — CONDITIONAL TOP-DOWN 2-LOOP `Sp(4)` CONFINEMENT, 3-STAGE `S_3c` DOWNWARD RUNNING,
    EXACT 1-LOOP `MS̄(M_Z) → OS(0)` QED MATCHING & THRESHOLD UNDERDETERMINATION
    ########################################################################################## -/

section ConditionalTopDownGaugeAndMatching

/-- Exact 2-loop ratio parameter `a = b₁ / (4π b₀)` for an isolated gauge sector with 1-loop
coefficient `b₀` and 2-loop coefficient `b₁`. -/
def twoLoopRatioParam (b₀ b₁ : ℝ) : ℝ :=
  b₁ / (4 * Real.pi * b₀)

/-- Exact integrated 2-loop isolated gauge confinement log `t = ln(μ_U / Λ_IR)` from UV inverse
coupling `x_U = α⁻¹(μ_U)` down to strong-coupling IR marker `x_IR = α⁻¹(Λ_IR)`:
`twoLoopConfLog b₀ b₁ x_U x_IR = (2π / b₀) * ((x_U - x_IR) - a * ln((x_U + a) / (x_IR + a)))`. -/
def twoLoopConfLog (b₀ b₁ x_U x_IR : ℝ) : ℝ :=
  let a := twoLoopRatioParam b₀ b₁
  (2 * Real.pi / b₀) * ((x_U - x_IR) - a * Real.log ((x_U + a) / (x_IR + a)))

/-- Exact 1-loop and 2-loop `Sp(4)` gauge beta-function coefficients for `n_W` fundamental Weyl
hyperfermions (`C₂(G) = 3`, `T(F) = 1/2`, `C₂(F) = 5/4`):
`b₀(n_W) = 11 - n_W / 3`, `b₁(n_W) = 102 - (25 / 4) n_W`. -/
def sp4B0 (n_W : ℝ) : ℝ := 11 - n_W / 3
def sp4B1 (n_W : ℝ) : ℝ := 102 - (25 / 4 : ℝ) * n_W

/-- Exact 3-stage `S_3c` 1-loop downward inverse gauge couplings at `M_Z` from UV boundary
`(x1U, x2U, x3U)` and stage log intervals `t_1 = ln(μ_U / M_PQ)`, `t_hc = ln(μ_U / Λ_IR)`
(so `t_2 = t_hc - t_1`), and `t_3 = ln(Λ_IR / M_Z)`, built directly from Module 91's rational
betas `(b_i^SM, Δb_i^{QD}, Δb_i^L)`. -/
def s3cDownwardA1 (x1U t_1 t_hc t_3 : ℝ) : ℝ :=
  x1U + (1 / (2 * Real.pi)) *
    ((b1_SM + db1_QD + db1_L) * t_1 + (b1_SM + db1_QD) * (t_hc - t_1) + b1_SM * t_3)

def s3cDownwardA2 (x2U t_1 t_hc t_3 : ℝ) : ℝ :=
  x2U + (1 / (2 * Real.pi)) *
    ((b2_SM + db2_QD + db2_L) * t_1 + (b2_SM + db2_QD) * (t_hc - t_1) + b2_SM * t_3)

def s3cDownwardA3 (x3U t_1 t_hc t_3 : ℝ) : ℝ :=
  x3U + (1 / (2 * Real.pi)) *
    ((b3_SM + db3_QD + db3_L) * t_1 + (b3_SM + db3_QD) * (t_hc - t_1) + b3_SM * t_3)

/-- Non-decoupled 1-loop electroweak inverse coupling combination at `M_Z`:
`A_MZ = (5 / 3) α_1⁻¹(M_Z) + α_2⁻¹(M_Z)`. -/
def s3cDownwardAEM (x1U x2U t_1 t_hc t_3 : ℝ) : ℝ :=
  (5 / 3 : ℝ) * s3cDownwardA1 x1U t_1 t_hc t_3 + s3cDownwardA2 x2U t_1 t_hc t_3

/-- Exact 1-loop `MS̄(M_Z) → OS(0)` QED inverse-coupling matching from a full non-decoupled SM
input `A_MZ = (5/3) α_1⁻¹ + α_2⁻¹` and log ratios `L_f = ln(M_Z² / m_f²)`, including the finite
W-boson constant `-1 / (6π)`, the W logarithm `-(7 / (4π)) L_W`, and the full-SM top term
`+(4 / (9π)) L_t` (Martin 2019 Eqs. 2.13–2.16; PDG 2024 Eq. 10.13). -/
def alphaOSInvFullSM (A_MZ L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W : ℝ) : ℝ :=
  A_MZ
    + (1 / (3 * Real.pi)) * (L_e + L_mu + L_tau)
    + (4 / (9 * Real.pi)) * (L_u + L_c)
    + (1 / (9 * Real.pi)) * (L_d + L_s + L_b)
    + (4 / (9 * Real.pi)) * L_t
    - 1 / (6 * Real.pi)
    - (7 / (4 * Real.pi)) * L_W

/-- Exact 1-loop `MS̄(M_Z) → OS(0)` QED matching truncated by omitting the finite W-boson
constant `-1 / (6π)` (used solely to certify the exact `-1 / (6π)` discrepancy against
`alphaOSInvFullSM`). -/
def alphaOSInvFullSMNoFiniteW (A_MZ L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W : ℝ) : ℝ :=
  A_MZ
    + (1 / (3 * Real.pi)) * (L_e + L_mu + L_tau)
    + (4 / (9 * Real.pi)) * (L_u + L_c)
    + (1 / (9 * Real.pi)) * (L_d + L_s + L_b)
    + (4 / (9 * Real.pi)) * L_t
    - (7 / (4 * Real.pi)) * L_W

/-- Exact 1-loop `MS̄(M_Z) → OS(0)` QED inverse-coupling matching starting from an already
top-decoupled 5-flavor input `A_dec = A_MZ + (4 / (9π)) L_t` (omitting `L_t` so the top loop is
never double-counted). -/
def alphaOSInvTopDecoupled (A_dec L_e L_mu L_tau L_u L_d L_s L_c L_b L_W : ℝ) : ℝ :=
  A_dec
    + (1 / (3 * Real.pi)) * (L_e + L_mu + L_tau)
    + (4 / (9 * Real.pi)) * (L_u + L_c)
    + (1 / (9 * Real.pi)) * (L_d + L_s + L_b)
    - 1 / (6 * Real.pi)
    - (7 / (4 * Real.pi)) * L_W

lemma twoLoopConfLog_self (b₀ b₁ x : ℝ) (hx : x + twoLoopRatioParam b₀ b₁ ≠ 0) :
    twoLoopConfLog b₀ b₁ x x = 0 := by
  unfold twoLoopConfLog; dsimp only
  rw [sub_self, div_self hx, Real.log_one, mul_zero, sub_zero, mul_zero]

lemma twoLoopConfLog_hasDerivAt_xU {b₀ b₁ x_U x_IR : ℝ}
    (hb₀ : 0 < b₀) (hU : 0 < x_U + twoLoopRatioParam b₀ b₁)
    (hIR : 0 < x_IR + twoLoopRatioParam b₀ b₁) :
    HasDerivAt (fun x => twoLoopConfLog b₀ b₁ x x_IR)
      ((2 * Real.pi / b₀) * (x_U / (x_U + twoLoopRatioParam b₀ b₁))) x_U := by
  set a := twoLoopRatioParam b₀ b₁
  have hdiv_pos : 0 < (x_U + a) / (x_IR + a) := div_pos hU hIR
  have hlin : HasDerivAt (fun x : ℝ => (x + a) / (x_IR + a)) (1 / (x_IR + a)) x_U := by
    have h1 : HasDerivAt (fun x : ℝ => x + a) 1 x_U := by
      simpa using (hasDerivAt_id' x_U).add_const a
    exact h1.div_const (x_IR + a)
  have hlog : HasDerivAt (fun x : ℝ => Real.log ((x + a) / (x_IR + a)))
      ((1 / (x_IR + a)) / ((x_U + a) / (x_IR + a))) x_U :=
    hlin.log hdiv_pos.ne'
  have hsub : HasDerivAt (fun x : ℝ => (x - x_IR) - a * Real.log ((x + a) / (x_IR + a)))
      (1 - a * ((1 / (x_IR + a)) / ((x_U + a) / (x_IR + a)))) x_U :=
    ((hasDerivAt_id' x_U).sub_const x_IR).sub (hlog.const_mul a)
  have hmul := hsub.const_mul (2 * Real.pi / b₀)
  unfold twoLoopConfLog
  convert hmul using 1
  field_simp [hb₀.ne', hU.ne', hIR.ne']
  ring

lemma twoLoopConfLog_hasDerivAt_xIR {b₀ b₁ x_U x_IR : ℝ}
    (hb₀ : 0 < b₀) (hU : 0 < x_U + twoLoopRatioParam b₀ b₁)
    (hIR : 0 < x_IR + twoLoopRatioParam b₀ b₁) :
    HasDerivAt (fun y => twoLoopConfLog b₀ b₁ x_U y)
      (-((2 * Real.pi / b₀) * (x_IR / (x_IR + twoLoopRatioParam b₀ b₁)))) x_IR := by
  set a := twoLoopRatioParam b₀ b₁
  have hdiv_pos : 0 < (x_U + a) / (x_IR + a) := div_pos hU hIR
  have hden : HasDerivAt (fun y : ℝ => y + a) 1 x_IR := by
    simpa using (hasDerivAt_id' x_IR).add_const a
  have hquot : HasDerivAt (fun y : ℝ => (x_U + a) / (y + a))
      (-((x_U + a) * 1) / (x_IR + a) ^ 2) x_IR := by
    have h := (hasDerivAt_const x_IR (x_U + a)).div hden hIR.ne'
    convert h using 1; ring
  have hlog : HasDerivAt (fun y : ℝ => Real.log ((x_U + a) / (y + a)))
      ((-((x_U + a) * 1) / (x_IR + a) ^ 2) / ((x_U + a) / (x_IR + a))) x_IR :=
    hquot.log hdiv_pos.ne'
  have hlin : HasDerivAt (fun y : ℝ => x_U - y) (-1) x_IR := by
    convert (hasDerivAt_const x_IR x_U).sub (hasDerivAt_id' x_IR) using 1
    ring
  have hsub := hlin.sub (hlog.const_mul a)
  have hmul := hsub.const_mul (2 * Real.pi / b₀)
  unfold twoLoopConfLog
  convert hmul using 1
  field_simp [hb₀.ne', hU.ne', hIR.ne']
  ring

lemma twoLoopConfLog_deriv_eq_inv_beta {b₀ b₁ x : ℝ} (hb₀ : 0 < b₀)
    (hx : 0 < x + twoLoopRatioParam b₀ b₁) :
    (2 * Real.pi / b₀) * (x / (x + twoLoopRatioParam b₀ b₁)) =
      2 * Real.pi * x / (b₀ * x + b₁ / (4 * Real.pi)) := by
  unfold twoLoopRatioParam
  have hden : b₀ * x + b₁ / (4 * Real.pi) ≠ 0 := by
    have h1 : b₀ * (x + b₁ / (4 * Real.pi * b₀)) = b₀ * x + b₁ / (4 * Real.pi) := by
      field_simp [hb₀.ne', Real.pi_ne_zero]
    rw [← h1]
    exact (mul_pos hb₀ hx).ne'
  field_simp [hb₀.ne', hx.ne', hden, Real.pi_ne_zero]

lemma twoLoopConfLog_strictMono_sp4 {n1 n2 x_U x_IR : ℝ}
    (hn12 : n1 < n2) (hn2 : n2 ≤ 16) (hxIR : 0 < x_IR) (hx : x_IR < x_U) :
    twoLoopConfLog (sp4B0 n1) (sp4B1 n1) x_U x_IR <
      twoLoopConfLog (sp4B0 n2) (sp4B1 n2) x_U x_IR := by
  have hb0_2 : 0 < sp4B0 n2 := by unfold sp4B0; linarith
  have hb0_1 : 0 < sp4B0 n1 := by unfold sp4B0; linarith
  have hb1_2 : 0 < sp4B1 n2 := by unfold sp4B1; linarith
  have hb1_1 : 0 < sp4B1 n1 := by unfold sp4B1; linarith
  have ha1_pos : 0 < twoLoopRatioParam (sp4B0 n1) (sp4B1 n1) := by
    unfold twoLoopRatioParam; positivity [Real.pi_pos]
  have ha2_pos : 0 < twoLoopRatioParam (sp4B0 n2) (sp4B1 n2) := by
    unfold twoLoopRatioParam; positivity [Real.pi_pos]
  let g : ℝ → ℝ := fun x =>
    twoLoopConfLog (sp4B0 n2) (sp4B1 n2) x x_IR -
    twoLoopConfLog (sp4B0 n1) (sp4B1 n1) x x_IR
  have hg_deriv : ∀ x ∈ Icc x_IR x_U,
      HasDerivAt g
        (2 * Real.pi * x / (sp4B0 n2 * x + sp4B1 n2 / (4 * Real.pi)) -
         2 * Real.pi * x / (sp4B0 n1 * x + sp4B1 n1 / (4 * Real.pi))) x := by
    intro x hxmem
    have hxpos : 0 < x := lt_of_lt_of_le hxIR hxmem.1
    have hd2 := twoLoopConfLog_hasDerivAt_xU (x_U := x) (x_IR := x_IR) hb0_2 (by linarith) (by linarith)
    have hd1 := twoLoopConfLog_hasDerivAt_xU (x_U := x) (x_IR := x_IR) hb0_1 (by linarith) (by linarith)
    rw [twoLoopConfLog_deriv_eq_inv_beta hb0_2 (by linarith)] at hd2
    rw [twoLoopConfLog_deriv_eq_inv_beta hb0_1 (by linarith)] at hd1
    convert hd2.sub hd1 using 1
  have hg_mono : StrictMonoOn g (Icc x_IR x_U) := by
    refine strictMonoOn_of_deriv_pos (convex_Icc x_IR x_U)
      (fun x hxmem => (hg_deriv x hxmem).continuousAt.continuousWithinAt) ?_
    intro x hxmem
    have hxIcc : x ∈ Icc x_IR x_U := interior_subset hxmem
    have hxpos : 0 < x := lt_of_lt_of_le hxIR hxIcc.1
    rw [(hg_deriv x hxIcc).deriv]
    have hden2 : 0 < sp4B0 n2 * x + sp4B1 n2 / (4 * Real.pi) := by positivity [Real.pi_pos]
    have hden1 : 0 < sp4B0 n1 * x + sp4B1 n1 / (4 * Real.pi) := by positivity [Real.pi_pos]
    have hden_lt : sp4B0 n2 * x + sp4B1 n2 / (4 * Real.pi) <
        sp4B0 n1 * x + sp4B1 n1 / (4 * Real.pi) := by
      have h1 : sp4B0 n2 < sp4B0 n1 := by unfold sp4B0; linarith
      have h2 : sp4B1 n2 < sp4B1 n1 := by unfold sp4B1; linarith
      have h3 : sp4B1 n2 / (4 * Real.pi) < sp4B1 n1 / (4 * Real.pi) :=
        div_lt_div_of_pos_right h2 (by positivity [Real.pi_pos])
      nlinarith
    have hquot_lt : 2 * Real.pi * x / (sp4B0 n1 * x + sp4B1 n1 / (4 * Real.pi)) <
        2 * Real.pi * x / (sp4B0 n2 * x + sp4B1 n2 / (4 * Real.pi)) :=
      div_lt_div_of_pos_left (by positivity [Real.pi_pos]) hden2 hden_lt
    linarith
  have hg0 : g x_IR = 0 := by
    dsimp [g]
    rw [twoLoopConfLog_self _ _ _ (by linarith), twoLoopConfLog_self _ _ _ (by linarith), sub_self]
  have hgt : g x_IR < g x_U := hg_mono ⟨le_rfl, hx.le⟩ ⟨hx.le, le_rfl⟩ hx
  rw [hg0] at hgt
  dsimp [g] at hgt
  linarith

/-- **HEADLINE PART 1 (`.mathematics`) — CONDITIONAL TOP-DOWN 2-LOOP `Sp(4)` CONFINEMENT LAW,
3-STAGE `S_3c` DOWNWARD RUNNING, EXACT 1-LOOP `MS̄(M_Z) → OS(0)` QED MATCHING & THRESHOLD
UNDERDETERMINATION:**
1. Exact 2-loop confinement calculus: `twoLoopConfLog b₀ b₁ x_IR x_IR = 0`, exact `HasDerivAt`
   in `x_U` (`> 0`) and `x_IR` (`< 0`), strict endpoint monotonicity/antitonicity, strict 2-loop
   shortening `< (2π / b₀) (x_U - x_IR)` when `b₁ > 0` and `x_IR < x_U`, and strict ladder
   monotonicity `twoLoopConfLog (sp4B0 n1) (sp4B1 n1) < twoLoopConfLog (sp4B0 n2) (sp4B1 n2)` for
   `n1 < n2 ≤ 16`;
2. Exact 3-stage `S_3c` 1-loop downward identities from Module 91's rational betas:
   `s3cDownwardAEM = (5/3) x1U + x2U + (1/(2π)) ((4/3) t_1 + (19/3) t_hc + (11/3) t_3)` and
   `s3cDownwardA3 = x3U - (5/(2π)) t_hc - (7/(2π)) t_3`;
3. Exact 1-loop `MS̄(M_Z) → OS(0)` QED matching consistency: `alphaOSInvTopDecoupled` at
   `A_MZ + (4/(9π)) L_t` equals `alphaOSInvFullSM` identically (zero top double-counting) and
   differs from the omitted-finite-W approximation by exactly `-1 / (6π) < 0`;
4. **Conditional Underdetermination Theorem:** with UV couplings `(x1U, x2U, x3U)`, `t_1`, and all
   fermion/W log ratios held fixed, strictly increasing `t_hc` (e.g., via `x_U`, `x_IR`, or `n_W`)
   or strictly increasing `t_3` strictly increases `alphaOSInvFullSM` while strictly decreasing
   `s3cDownwardA3`, and any real shift `ΔA` is uniquely realized by `t_3' = t_3 + (6π / 11) ΔA`. -/
theorem conditional_top_down_sp4_confinement_s3c_qed_matching_and_underdetermination_law :
    (∀ {b₀ b₁ x_U x_IR : ℝ}, 0 < b₀ → 0 < x_U → 0 < x_IR →
      0 < x_U + twoLoopRatioParam b₀ b₁ → 0 < x_IR + twoLoopRatioParam b₀ b₁ →
      twoLoopConfLog b₀ b₁ x_IR x_IR = 0 ∧
      HasDerivAt (fun x => twoLoopConfLog b₀ b₁ x x_IR)
        ((2 * Real.pi / b₀) * (x_U / (x_U + twoLoopRatioParam b₀ b₁))) x_U ∧
      0 < (2 * Real.pi / b₀) * (x_U / (x_U + twoLoopRatioParam b₀ b₁)) ∧
      HasDerivAt (fun y => twoLoopConfLog b₀ b₁ x_U y)
        (-((2 * Real.pi / b₀) * (x_IR / (x_IR + twoLoopRatioParam b₀ b₁)))) x_IR ∧
      -((2 * Real.pi / b₀) * (x_IR / (x_IR + twoLoopRatioParam b₀ b₁))) < 0 ∧
      (x_IR < x_U → 0 < twoLoopConfLog b₀ b₁ x_U x_IR) ∧
      (0 < b₁ → x_IR < x_U →
        twoLoopConfLog b₀ b₁ x_U x_IR < (2 * Real.pi / b₀) * (x_U - x_IR))) ∧
    (∀ {b₀ b₁ x_IR x_U1 x_U2 : ℝ}, 0 < b₀ → 0 < x_IR →
      0 < x_IR + twoLoopRatioParam b₀ b₁ →
      0 < x_U1 → x_U1 < x_U2 → 0 < x_U1 + twoLoopRatioParam b₀ b₁ →
      twoLoopConfLog b₀ b₁ x_U1 x_IR < twoLoopConfLog b₀ b₁ x_U2 x_IR) ∧
    (∀ {b₀ b₁ x_U x_IR1 x_IR2 : ℝ}, 0 < b₀ → 0 < x_U →
      0 < x_U + twoLoopRatioParam b₀ b₁ →
      0 < x_IR1 → x_IR1 < x_IR2 → 0 < x_IR1 + twoLoopRatioParam b₀ b₁ →
      twoLoopConfLog b₀ b₁ x_U x_IR2 < twoLoopConfLog b₀ b₁ x_U x_IR1) ∧
    (∀ {n1 n2 x_U x_IR : ℝ}, n1 < n2 → n2 ≤ 16 → 0 < x_IR → x_IR < x_U →
      twoLoopConfLog (sp4B0 n1) (sp4B1 n1) x_U x_IR <
        twoLoopConfLog (sp4B0 n2) (sp4B1 n2) x_U x_IR) ∧
    (∀ (x1U x2U x3U t_1 t_hc t_3 : ℝ),
      s3cDownwardAEM x1U x2U t_1 t_hc t_3 =
        (5 / 3 : ℝ) * x1U + x2U +
          (1 / (2 * Real.pi)) * ((4 / 3 : ℝ) * t_1 + (19 / 3 : ℝ) * t_hc + (11 / 3 : ℝ) * t_3) ∧
      s3cDownwardA3 x3U t_1 t_hc t_3 =
        x3U - (5 / (2 * Real.pi)) * t_hc - (7 / (2 * Real.pi)) * t_3) ∧
    (∀ (A_MZ L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W : ℝ),
      alphaOSInvTopDecoupled (A_MZ + (4 / (9 * Real.pi)) * L_t)
        L_e L_mu L_tau L_u L_d L_s L_c L_b L_W =
      alphaOSInvFullSM A_MZ L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W ∧
      alphaOSInvFullSM A_MZ L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W -
        alphaOSInvFullSMNoFiniteW A_MZ L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W =
        -(1 / (6 * Real.pi)) ∧
      -(1 / (6 * Real.pi)) < 0) ∧
    (∀ (x1U x2U x3U t_1 L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W : ℝ),
      (∀ t_hc1 t_hc2 t_3 : ℝ, t_hc1 < t_hc2 →
        alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc1 t_3)
          L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W <
        alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc2 t_3)
          L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W ∧
        s3cDownwardA3 x3U t_1 t_hc2 t_3 < s3cDownwardA3 x3U t_1 t_hc1 t_3) ∧
      (∀ t_hc t_3a t_3b : ℝ, t_3a < t_3b →
        alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc t_3a)
          L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W <
        alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc t_3b)
          L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W ∧
        s3cDownwardA3 x3U t_1 t_hc t_3b < s3cDownwardA3 x3U t_1 t_hc t_3a) ∧
      (∀ t_hc t_3 ΔA : ℝ,
        ∃! t_3' : ℝ,
          alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc t_3')
            L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W -
          alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc t_3)
            L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W = ΔA)) := by
  have hmono_xU : ∀ {b₀ b₁ x_IR x_U1 x_U2 : ℝ}, 0 < b₀ → 0 < x_IR →
      0 < x_IR + twoLoopRatioParam b₀ b₁ →
      0 < x_U1 → x_U1 < x_U2 → 0 < x_U1 + twoLoopRatioParam b₀ b₁ →
      twoLoopConfLog b₀ b₁ x_U1 x_IR < twoLoopConfLog b₀ b₁ x_U2 x_IR := by
    intro b₀ b₁ x_IR x_U1 x_U2 hb₀ _ hIR hx1 hx12 hU1
    have hd : ∀ x ∈ Icc x_U1 x_U2,
        HasDerivAt (fun z => twoLoopConfLog b₀ b₁ z x_IR)
          ((2 * Real.pi / b₀) * (x / (x + twoLoopRatioParam b₀ b₁))) x :=
      fun x hx => twoLoopConfLog_hasDerivAt_xU hb₀ (by linarith [hx.1]) hIR
    exact strictMonoOn_of_deriv_pos (convex_Icc x_U1 x_U2)
      (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
      (fun x hx => by
        have hIcc := interior_subset hx
        rw [(hd x hIcc).deriv]
        have hxpos : 0 < x := lt_of_lt_of_le hx1 hIcc.1
        have hxa : 0 < x + twoLoopRatioParam b₀ b₁ := by linarith [hIcc.1]
        positivity [Real.pi_pos])
      ⟨le_rfl, hx12.le⟩ ⟨hx12.le, le_rfl⟩ hx12
  have hanti_xIR : ∀ {b₀ b₁ x_U x_IR1 x_IR2 : ℝ}, 0 < b₀ → 0 < x_U →
      0 < x_U + twoLoopRatioParam b₀ b₁ →
      0 < x_IR1 → x_IR1 < x_IR2 → 0 < x_IR1 + twoLoopRatioParam b₀ b₁ →
      twoLoopConfLog b₀ b₁ x_U x_IR2 < twoLoopConfLog b₀ b₁ x_U x_IR1 := by
    intro b₀ b₁ x_U x_IR1 x_IR2 hb₀ _ hU hy1 hy12 hIR1
    have hd : ∀ y ∈ Icc x_IR1 x_IR2,
        HasDerivAt (fun z => twoLoopConfLog b₀ b₁ x_U z)
          (-((2 * Real.pi / b₀) * (y / (y + twoLoopRatioParam b₀ b₁)))) y :=
      fun y hy => twoLoopConfLog_hasDerivAt_xIR hb₀ hU (by linarith [hy.1])
    exact strictAntiOn_of_deriv_neg (convex_Icc x_IR1 x_IR2)
      (fun y hy => (hd y hy).continuousAt.continuousWithinAt)
      (fun y hy => by
        have hIcc := interior_subset hy
        rw [(hd y hIcc).deriv]
        have hypos : 0 < y := lt_of_lt_of_le hy1 hIcc.1
        have hya : 0 < y + twoLoopRatioParam b₀ b₁ := by linarith [hIcc.1]
        have hpos : 0 < (2 * Real.pi / b₀) * (y / (y + twoLoopRatioParam b₀ b₁)) := by
          positivity [Real.pi_pos]
        linarith)
      ⟨le_rfl, hy12.le⟩ ⟨hy12.le, le_rfl⟩ hy12
  have hAEM : ∀ (x1U x2U t_1 t_hc t_3 : ℝ),
      s3cDownwardAEM x1U x2U t_1 t_hc t_3 =
        (5 / 3 : ℝ) * x1U + x2U +
          (1 / (2 * Real.pi)) * ((4 / 3 : ℝ) * t_1 + (19 / 3 : ℝ) * t_hc + (11 / 3 : ℝ) * t_3) := by
    intro x1U x2U t_1 t_hc t_3
    unfold s3cDownwardAEM s3cDownwardA1 s3cDownwardA2 b1_SM b2_SM db1_QD db2_QD db1_L db2_L
    ring
  have hA3 : ∀ (x3U t_1 t_hc t_3 : ℝ),
      s3cDownwardA3 x3U t_1 t_hc t_3 =
        x3U - (5 / (2 * Real.pi)) * t_hc - (7 / (2 * Real.pi)) * t_3 := by
    intro x3U t_1 t_hc t_3
    unfold s3cDownwardA3 b3_SM db3_QD db3_L
    ring
  refine ⟨?_, hmono_xU, hanti_xIR,
    fun hn12 hn2 hxIR hx => twoLoopConfLog_strictMono_sp4 hn12 hn2 hxIR hx,
    fun x1U x2U x3U t_1 t_hc t_3 => ⟨hAEM x1U x2U t_1 t_hc t_3, hA3 x3U t_1 t_hc t_3⟩,
    ?_, ?_⟩
  · intro b₀ b₁ x_U x_IR hb₀ hxU hxIR hUa hIRa
    have hself := twoLoopConfLog_self b₀ b₁ x_IR hIRa.ne'
    have hdU := twoLoopConfLog_hasDerivAt_xU hb₀ hUa hIRa
    have hdIR := twoLoopConfLog_hasDerivAt_xIR hb₀ hUa hIRa
    have hposU : 0 < (2 * Real.pi / b₀) * (x_U / (x_U + twoLoopRatioParam b₀ b₁)) := by
      positivity [Real.pi_pos]
    have hnegIR : -((2 * Real.pi / b₀) * (x_IR / (x_IR + twoLoopRatioParam b₀ b₁))) < 0 := by
      have : 0 < (2 * Real.pi / b₀) * (x_IR / (x_IR + twoLoopRatioParam b₀ b₁)) := by
        positivity [Real.pi_pos]
      linarith
    refine ⟨hself, hdU, hposU, hdIR, hnegIR, ?_, ?_⟩
    · intro hlt
      rw [← hself]
      exact hmono_xU hb₀ hxIR hIRa hxIR hlt hIRa
    · intro hb1 hlt
      unfold twoLoopConfLog; dsimp only
      have ha : 0 < twoLoopRatioParam b₀ b₁ := by
        unfold twoLoopRatioParam; positivity [Real.pi_pos]
      have hgt1 : 1 < (x_U + twoLoopRatioParam b₀ b₁) / (x_IR + twoLoopRatioParam b₀ b₁) :=
        (one_lt_div hIRa).mpr (by linarith)
      have hlog_pos : 0 < Real.log ((x_U + twoLoopRatioParam b₀ b₁) / (x_IR + twoLoopRatioParam b₀ b₁)) :=
        Real.log_pos hgt1
      have hfac : 0 < 2 * Real.pi / b₀ := by positivity [Real.pi_pos]
      have halog : 0 < twoLoopRatioParam b₀ b₁ *
          Real.log ((x_U + twoLoopRatioParam b₀ b₁) / (x_IR + twoLoopRatioParam b₀ b₁)) :=
        mul_pos ha hlog_pos
      exact mul_lt_mul_of_pos_left (by linarith) hfac
  · intro A_MZ L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W
    refine ⟨by unfold alphaOSInvTopDecoupled alphaOSInvFullSM; ring,
      by unfold alphaOSInvFullSM alphaOSInvFullSMNoFiniteW; ring, ?_⟩
    have : 0 < 1 / (6 * Real.pi) := by positivity [Real.pi_pos]
    linarith
  · intro x1U x2U x3U t_1 L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W
    have hpi : 0 < Real.pi := Real.pi_pos
    refine ⟨?_, ?_, ?_⟩
    · intro t_hc1 t_hc2 t_3 hlt
      constructor
      · unfold alphaOSInvFullSM
        rw [hAEM x1U x2U t_1 t_hc1 t_3, hAEM x1U x2U t_1 t_hc2 t_3]
        have hc : 0 < (1 / (2 * Real.pi)) * (19 / 3 : ℝ) := by positivity
        nlinarith
      · rw [hA3 x3U t_1 t_hc1 t_3, hA3 x3U t_1 t_hc2 t_3]
        have hc : 0 < 5 / (2 * Real.pi) := by positivity
        nlinarith
    · intro t_hc t_3a t_3b hlt
      constructor
      · unfold alphaOSInvFullSM
        rw [hAEM x1U x2U t_1 t_hc t_3a, hAEM x1U x2U t_1 t_hc t_3b]
        have hc : 0 < (1 / (2 * Real.pi)) * (11 / 3 : ℝ) := by positivity
        nlinarith
      · rw [hA3 x3U t_1 t_hc t_3a, hA3 x3U t_1 t_hc t_3b]
        have hc : 0 < 7 / (2 * Real.pi) := by positivity
        nlinarith
    · intro t_hc t_3 ΔA
      have hdiff_eq : ∀ t_3' : ℝ,
          alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc t_3')
            L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W -
          alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc t_3)
            L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W =
          (11 / (6 * Real.pi)) * (t_3' - t_3) := by
        intro t_3'
        unfold alphaOSInvFullSM
        rw [hAEM x1U x2U t_1 t_hc t_3', hAEM x1U x2U t_1 t_hc t_3]
        ring
      refine ⟨t_3 + (6 * Real.pi / 11) * ΔA, ?_, ?_⟩
      · dsimp only
        rw [hdiff_eq]
        field_simp [hpi.ne']
        ring
      · intro t_3' ht'
        rw [hdiff_eq] at ht'
        have hc : (11 / (6 * Real.pi)) ≠ 0 := by positivity
        have hsub : t_3' - t_3 = (6 * Real.pi / 11) * ΔA := by
          field_simp [hpi.ne'] at ht' ⊢
          linarith
        linarith

end ConditionalTopDownGaugeAndMatching

/-! ##########################################################################################
    PART 2 — SHARPER KS RESPONSE LIPSCHITZ LAW, POINTWISE/PAIRWISE NUCLEAR POTENTIAL CONTINUITY
    AND ACTUAL FINITE-MESH MANY-ELECTRON VARIATIONAL `u_*`-PLATEAU BOUND
    ########################################################################################## -/

section SharperKSLipschitzAndFiniteMeshPlateau

/-- Vacuum response elasticity constant `γ(r) = 1 - K_vac(r) R'_+(K_vac(r)) / R_+(K_vac(r)) ∈ (0, 1)`. -/
def ksGamma (r : ℝ) : ℝ :=
  1 - K_vac r * R_plus_deriv (K_vac r) / R_plus (K_vac r)

/-- Normalized KS permittivity softening fraction `f(s) = 1 - K_vac(r) / K_ks(r, s) ∈ [0, 1)`. -/
def ksFrac (r s : ℝ) : ℝ :=
  1 - K_vac r / K_ks r s

/-- Infinite-domain KS nuclear softening potential on `(R, ∞)`:
`ΔV_u(R) = ∫_{ρ > R} (Z / ρ² - E_ks(r, u, Z / ρ²)) dρ ≥ 0` (the positive softening relative to `-Z/R`). -/
def ksSofteningPot (r uStar Z R : ℝ) : ℝ :=
  ∫ ρ in Ioi R, (Z / ρ ^ 2 - E_ks_field r uStar (Z / ρ ^ 2))

/-- Actual finite-mesh nonlinear KS polarization energy matching `EXP-LP-098C / 099B / 099C`,
including optional point-mode discrete bare-nucleus linearization subtraction (`subBare = true`
corresponds to `living_on == 2`; `subBare = false` corresponds to `living_on == 1`):
`U_pol(u, ρ; subBare) = ∑_j w_j (L(u, R_j, Q_{n,j}) - L(u, R_j, Q_{n,j} - Q_{e,j}))
                        - (if subBare then ∑_j w_j Q_{e,j} (D_{n,j} - E_ks(u, D_{n,j})) else 0)`. -/
def ksFiniteMeshPolEnergy {I J : ℕ} (r uStar : ℝ) (subBare : Bool)
    (w R Q_n : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ) (ρ : Fin I → ℝ) : ℝ :=
  let Q_e : Fin J → ℝ := fun j => ∑ i : Fin I, C j i * ρ i
  ∑ j : Fin J, w j *
    (quadPolTerm r uStar (R j) (Q_n j) - quadPolTerm r uStar (R j) (Q_n j - Q_e j)) -
  if subBare then
    ∑ j : Fin J, w j * Q_e j *
      (Q_n j / (R j) ^ 2 - E_ks_field r uStar (Q_n j / (R j) ^ 2))
  else 0

lemma ksGamma_bounds {r : ℝ} (hr : 4 < r) : 0 < ksGamma r ∧ ksGamma r < 1 := by
  have hk : 0 < K_vac r := K_vac_pos hr
  have hRpos : 0 < R_plus (K_vac r) := (R_plus_bounds hk).1
  obtain ⟨_, hdpos, hrat, _, _, _, _⟩ := R_plus_deriv_and_curvature_bounds hk
  unfold ksGamma
  have h1 : 0 < K_vac r * R_plus_deriv (K_vac r) / R_plus (K_vac r) := by positivity
  have h2 : K_vac r * R_plus_deriv (K_vac r) / R_plus (K_vac r) < 1 := by
    rw [div_lt_one hRpos]
    have := (lt_div_iff₀ hk).mp hrat
    linarith
  exact ⟨by linarith, by linarith⟩

lemma R_plus_sub_mul_deriv_mono {K₁ K₂ : ℝ} (hK₁ : 0 < K₁) (h12 : K₁ ≤ K₂) :
    R_plus K₁ - K₁ * R_plus_deriv K₁ ≤ R_plus K₂ - K₂ * R_plus_deriv K₂ := by
  let h : ℝ → ℝ := fun K => R_plus K - K * R_plus_deriv K
  have hd : ∀ K ∈ Icc K₁ K₂, HasDerivAt h (-K * R_plus_deriv2 K) K := by
    intro K hK
    have hKpos : 0 < K := lt_of_lt_of_le hK₁ hK.1
    obtain ⟨hdR, _, _, _, hd2, _, _⟩ := R_plus_deriv_and_curvature_bounds hKpos
    have hmul : HasDerivAt (fun t => t * R_plus_deriv t)
        (1 * R_plus_deriv K + K * R_plus_deriv2 K) K :=
      (hasDerivAt_id' K).mul hd2
    have hsub := hdR.sub hmul
    convert hsub using 1; ring
  have hmono : MonotoneOn h (Icc K₁ K₂) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc K₁ K₂)
      (fun K hK => (hd K hK).continuousAt.continuousWithinAt)
      (fun K hK => (hd K (interior_subset hK)).differentiableAt.differentiableWithinAt) ?_
    intro K hK
    have hIcc := interior_subset hK
    have hKpos : 0 < K := lt_of_lt_of_le hK₁ hIcc.1
    rw [(hd K hIcc).deriv]
    have hneg := (R_plus_deriv_and_curvature_bounds hKpos).2.2.2.2.2.2
    nlinarith
  exact hmono ⟨le_rfl, h12⟩ ⟨h12, le_rfl⟩ h12

lemma phiPlusSlopeDeriv_ge_gamma_inv_sq {r K : ℝ} (hr : 4 < r) (hK : K_vac r ≤ K) :
    ksGamma r * K_vac r / K ^ 2 ≤ phiPlusSlopeDeriv r K := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  have hKpos : 0 < K := lt_of_lt_of_le hk hK
  have hRk : 0 < R_plus (K_vac r) := (R_plus_bounds hk).1
  have hRK : 0 < R_plus K := (R_plus_bounds hKpos).1
  have hslope_k : phiPlusSlope r (K_vac r) = 1 :=
    (K_eq_spec hr0 (by rw [div_lt_one hr0]; exact hr)).2.1
  have h2r : 2 / r = R_plus (K_vac r) / K_vac r := by
    rw [phiPlusSlope_pos_eq r hk] at hslope_k
    have h1 : 2 * K_vac r = r * R_plus (K_vac r) :=
      (div_eq_one_iff_eq (mul_pos hr0 hRk).ne').mp hslope_k
    field_simp [hr0.ne', hk.ne']
    linarith
  have hnum_ge : ksGamma r * R_plus (K_vac r) ≤ R_plus K - K * R_plus_deriv K := by
    have h0 := R_plus_sub_mul_deriv_mono hk hK
    have heq : ksGamma r * R_plus (K_vac r) = R_plus (K_vac r) - K_vac r * R_plus_deriv (K_vac r) := by
      unfold ksGamma; field_simp [hRk.ne']
    linarith
  have hRK_le : R_plus K ≤ (R_plus (K_vac r) / K_vac r) * K := by
    have hanti : R_plus K / K ≤ R_plus (K_vac r) / K_vac r :=
      R_plus_div_id_strictAntiOn.antitoneOn hk hKpos hK
    exact (div_le_iff₀ hKpos).mp hanti
  have hRK_sq_le : (R_plus K) ^ 2 ≤ (R_plus (K_vac r) / K_vac r * K) ^ 2 :=
    sq_le_sq' (by linarith [hRK]) hRK_le
  have hgam_pos : 0 < ksGamma r := (ksGamma_bounds hr).1
  unfold phiPlusSlopeDeriv
  rw [h2r]
  have hnum_lhs : 0 ≤ (R_plus (K_vac r) / K_vac r) * (ksGamma r * R_plus (K_vac r)) := by positivity
  have hstep1 : (R_plus (K_vac r) / K_vac r) * (ksGamma r * R_plus (K_vac r)) /
        ((R_plus (K_vac r) / K_vac r) * K) ^ 2 ≤
      (R_plus (K_vac r) / K_vac r) * (R_plus K - K * R_plus_deriv K) / (R_plus K) ^ 2 := by
    have h1 : (R_plus (K_vac r) / K_vac r) * (ksGamma r * R_plus (K_vac r)) /
          ((R_plus (K_vac r) / K_vac r) * K) ^ 2 ≤
        (R_plus (K_vac r) / K_vac r) * (ksGamma r * R_plus (K_vac r)) / (R_plus K) ^ 2 :=
      div_le_div_of_nonneg_left hnum_lhs (sq_pos_of_pos hRK) hRK_sq_le
    have h2 : (R_plus (K_vac r) / K_vac r) * (ksGamma r * R_plus (K_vac r)) / (R_plus K) ^ 2 ≤
        (R_plus (K_vac r) / K_vac r) * (R_plus K - K * R_plus_deriv K) / (R_plus K) ^ 2 :=
      div_le_div_of_nonneg_right
        (mul_le_mul_of_nonneg_left hnum_ge (div_nonneg hRk.le hk.le)) (sq_nonneg _)
    exact le_trans h1 h2
  have heq_lhs : (R_plus (K_vac r) / K_vac r) * (ksGamma r * R_plus (K_vac r)) /
        ((R_plus (K_vac r) / K_vac r) * K) ^ 2 = ksGamma r * K_vac r / K ^ 2 := by
    field_simp [hRk.ne', hk.ne', hKpos.ne']
  rwa [heq_lhs] at hstep1

lemma phiPlusSlope_diff_ge_gamma {r K₁ K₂ : ℝ} (hr : 4 < r) (hK₁ : K_vac r ≤ K₁) (h12 : K₁ ≤ K₂) :
    ksGamma r * K_vac r * (1 / K₁ - 1 / K₂) ≤ phiPlusSlope r K₂ - phiPlusSlope r K₁ := by
  have hr0 : 0 < r := by linarith
  have hk : 0 < K_vac r := K_vac_pos hr
  let g : ℝ → ℝ := fun K => phiPlusSlope r K + ksGamma r * K_vac r / K
  have hd : ∀ K ∈ Icc K₁ K₂, HasDerivAt g (phiPlusSlopeDeriv r K - ksGamma r * K_vac r / K ^ 2) K := by
    intro K hK
    have hKge : K_vac r ≤ K := le_trans hK₁ hK.1
    have hKpos : 0 < K := lt_of_lt_of_le hk hKge
    have hd1 := (phiPlusSlope_hasDerivAt hr0 hKpos).1
    have hd2 : HasDerivAt (fun t => ksGamma r * K_vac r / t) (-(ksGamma r * K_vac r) / K ^ 2) K := by
      have h := (hasDerivAt_const K (ksGamma r * K_vac r)).div (hasDerivAt_id' K) hKpos.ne'
      convert h using 1; ring
    convert hd1.add hd2 using 1; ring
  have hmono : MonotoneOn g (Icc K₁ K₂) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc K₁ K₂)
      (fun K hK => (hd K hK).continuousAt.continuousWithinAt)
      (fun K hK => (hd K (interior_subset hK)).differentiableAt.differentiableWithinAt) ?_
    intro K hK
    have hIcc := interior_subset hK
    rw [(hd K hIcc).deriv]
    linarith [phiPlusSlopeDeriv_ge_gamma_inv_sq hr (le_trans hK₁ hIcc.1)]
  have hle := hmono ⟨le_rfl, h12⟩ ⟨h12, le_rfl⟩ h12
  dsimp [g] at hle
  have hrew : ksGamma r * K_vac r * (1 / K₁ - 1 / K₂) =
      ksGamma r * K_vac r / K₁ - ksGamma r * K_vac r / K₂ := by ring
  linarith

/-- **Sharper KS Response Lipschitz Law:**
for `r > 4` and `0 ≤ s₁ ≤ s₂`,
`0 ≤ ksFrac r s₂ - ksFrac r s₁ ≤ (s₂ - s₁) / ksGamma r`, and `0 ≤ ksFrac r s ≤ min 1 (s / ksGamma r)`. -/
theorem ksFrac_sharper_lipschitz {r s₁ s₂ : ℝ} (hr : 4 < r) (hs₁ : 0 ≤ s₁) (h12 : s₁ ≤ s₂) :
    0 ≤ ksFrac r s₂ - ksFrac r s₁ ∧
    ksFrac r s₂ - ksFrac r s₁ ≤ (s₂ - s₁) / ksGamma r := by
  have hk : 0 < K_vac r := K_vac_pos hr
  have hgam : 0 < ksGamma r := (ksGamma_bounds hr).1
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  have hs₂ : 0 ≤ s₂ := le_trans hs₁ h12
  have hK1_pos : 0 < K_ks r s₁ := (hspec.1 s₁ hs₁).1
  have hK2_pos : 0 < K_ks r s₂ := (hspec.1 s₂ hs₂).1
  have hK1_ge : K_vac r ≤ K_ks r s₁ := (hspec.1 s₁ hs₁).2.2.1
  have hK12 : K_ks r s₁ ≤ K_ks r s₂ := hspec.2.2.2.monotoneOn hs₁ hs₂ h12
  have hK2_ge : K_vac r ≤ K_ks r s₂ := le_trans hK1_ge hK12
  have hst1 : phiPlusSlope r (K_ks r s₁) - 1 = (K_vac r) ^ 2 * s₁ / (K_ks r s₁) ^ 2 := by
    have h := (hspec.1 s₁ hs₁).2.1; unfold ksStatFunc at h; linarith
  have hst2 : phiPlusSlope r (K_ks r s₂) - 1 = (K_vac r) ^ 2 * s₂ / (K_ks r s₂) ^ 2 := by
    have h := (hspec.1 s₂ hs₂).2.1; unfold ksStatFunc at h; linarith
  have hslope_le : phiPlusSlope r (K_ks r s₂) - phiPlusSlope r (K_ks r s₁) ≤ s₂ - s₁ := by
    have hsub : phiPlusSlope r (K_ks r s₂) - phiPlusSlope r (K_ks r s₁) =
        (K_vac r) ^ 2 / (K_ks r s₂) ^ 2 * (s₂ - s₁) -
        s₁ * ((K_vac r) ^ 2 / (K_ks r s₁) ^ 2 - (K_vac r) ^ 2 / (K_ks r s₂) ^ 2) := by
      rw [show phiPlusSlope r (K_ks r s₂) - phiPlusSlope r (K_ks r s₁) =
        (phiPlusSlope r (K_ks r s₂) - 1) - (phiPlusSlope r (K_ks r s₁) - 1) by ring, hst2, hst1]
      ring
    have hrat2_le : (K_vac r) ^ 2 / (K_ks r s₂) ^ 2 ≤ 1 := by
      rw [div_le_one (sq_pos_of_pos hK2_pos)]
      exact sq_le_sq' (by linarith) hK2_ge
    have hrat_diff : 0 ≤ (K_vac r) ^ 2 / (K_ks r s₁) ^ 2 - (K_vac r) ^ 2 / (K_ks r s₂) ^ 2 := by
      have hsq : (K_ks r s₁) ^ 2 ≤ (K_ks r s₂) ^ 2 := sq_le_sq' (by linarith) hK12
      have hdiv := div_le_div_of_nonneg_left (sq_nonneg (K_vac r)) (sq_pos_of_pos hK1_pos) hsq
      linarith
    have hterm1 : (K_vac r) ^ 2 / (K_ks r s₂) ^ 2 * (s₂ - s₁) ≤ s₂ - s₁ := by nlinarith
    have hterm2 : 0 ≤ s₁ * ((K_vac r) ^ 2 / (K_ks r s₁) ^ 2 - (K_vac r) ^ 2 / (K_ks r s₂) ^ 2) :=
      mul_nonneg hs₁ hrat_diff
    linarith
  have hdiff_eq : ksFrac r s₂ - ksFrac r s₁ = K_vac r * (1 / K_ks r s₁ - 1 / K_ks r s₂) := by
    unfold ksFrac; ring
  have hnonneg : 0 ≤ ksFrac r s₂ - ksFrac r s₁ := by
    rw [hdiff_eq]
    have hinv : 1 / K_ks r s₂ ≤ 1 / K_ks r s₁ :=
      one_div_le_one_div_of_le hK1_pos hK12
    nlinarith
  have hlip : ksFrac r s₂ - ksFrac r s₁ ≤ (s₂ - s₁) / ksGamma r := by
    rw [le_div_iff₀ hgam, mul_comm, hdiff_eq]
    have hlow := phiPlusSlope_diff_ge_gamma hr hK1_ge hK12
    linarith
  exact ⟨hnonneg, hlip⟩

lemma ksFrac_bounds {r s : ℝ} (hr : 4 < r) (hs : 0 ≤ s) :
    0 ≤ ksFrac r s ∧ ksFrac r s < 1 ∧ ksFrac r s ≤ s / ksGamma r := by
  have hk : 0 < K_vac r := K_vac_pos hr
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  have hKpos : 0 < K_ks r s := (hspec.1 s hs).1
  have h0 : ksFrac r 0 = 0 := by
    unfold ksFrac; rw [hspec.2.1, div_self hk.ne', sub_self]
  have hlip := ksFrac_sharper_lipschitz hr le_rfl hs
  rw [h0, sub_zero, sub_zero] at hlip
  refine ⟨hlip.1, ?_, hlip.2⟩
  unfold ksFrac
  have : 0 < K_vac r / K_ks r s := div_pos hk hKpos
  linarith

lemma ksFrac_continuousOn {r : ℝ} (hr : 4 < r) : ContinuousOn (ksFrac r) (Ici 0) := by
  have hgam : 0 < ksGamma r := (ksGamma_bounds hr).1
  rw [Metric.continuousOn_iff]
  intro s hs ε hε
  refine ⟨ε * ksGamma r, mul_pos hε hgam, ?_⟩
  intro s' hs' hdist
  rw [Real.dist_eq] at hdist ⊢
  rcases le_total s s' with hle | hle
  · have h := ksFrac_sharper_lipschitz hr hs hle
    rw [abs_of_nonneg h.1]
    have h1 : s' - s < ε * ksGamma r := by
      rw [abs_of_nonneg (sub_nonneg.mpr hle)] at hdist; exact hdist
    calc ksFrac r s' - ksFrac r s ≤ (s' - s) / ksGamma r := h.2
      _ < (ε * ksGamma r) / ksGamma r := div_lt_div_of_pos_right h1 hgam
      _ = ε := mul_div_cancel_right₀ ε hgam.ne'
  · have h := ksFrac_sharper_lipschitz hr hs' hle
    rw [abs_sub_comm, abs_of_nonneg h.1]
    have h1 : s - s' < ε * ksGamma r := by
      rw [abs_sub_comm, abs_of_nonneg (sub_nonneg.mpr hle)] at hdist; exact hdist
    calc ksFrac r s - ksFrac r s' ≤ (s - s') / ksGamma r := h.2
      _ < (ε * ksGamma r) / ksGamma r := div_lt_div_of_pos_right h1 hgam
      _ = ε := mul_div_cancel_right₀ ε hgam.ne'

/-- Exact pairwise field continuity in `u_*`:
`|E_ks_field r u₂ D - E_ks_field r u₁ D| ≤ |D|³ / (8π K_vac r ksGamma r) * |u₁⁻¹ - u₂⁻¹|`. -/
theorem E_ks_field_pairwise_u_bound {r u₁ u₂ D : ℝ} (hr : 4 < r) (hu₁ : 0 < u₁) (hu₂ : 0 < u₂) :
    |E_ks_field r u₂ D - E_ks_field r u₁ D| ≤
      |D| ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * |u₁⁻¹ - u₂⁻¹| := by
  have hk : 0 < K_vac r := K_vac_pos hr
  have hgam : 0 < ksGamma r := (ksGamma_bounds hr).1
  set s₁ := D ^ 2 / (8 * Real.pi * u₁ * K_vac r)
  set s₂ := D ^ 2 / (8 * Real.pi * u₂ * K_vac r)
  have hs₁ : 0 ≤ s₁ := by dsimp [s₁]; positivity [Real.pi_pos]
  have hs₂ : 0 ≤ s₂ := by dsimp [s₂]; positivity [Real.pi_pos]
  have hrew : E_ks_field r u₂ D - E_ks_field r u₁ D = D * (ksFrac r s₁ - ksFrac r s₂) := by
    unfold E_ks_field ksFrac; dsimp [s₁, s₂]; ring
  rw [hrew, abs_mul]
  have hfrac_abs : |ksFrac r s₁ - ksFrac r s₂| ≤ |s₁ - s₂| / ksGamma r := by
    rcases le_total s₁ s₂ with hle | hle
    · have h := ksFrac_sharper_lipschitz hr hs₁ hle
      rw [abs_sub_comm, abs_of_nonneg h.1, abs_sub_comm, abs_of_nonneg (sub_nonneg.mpr hle)]
      exact h.2
    · have h := ksFrac_sharper_lipschitz hr hs₂ hle
      rw [abs_of_nonneg h.1, abs_of_nonneg (sub_nonneg.mpr hle)]
      exact h.2
  have hs_diff : |s₁ - s₂| = D ^ 2 / (8 * Real.pi * K_vac r) * |u₁⁻¹ - u₂⁻¹| := by
    have h1 : s₁ - s₂ = D ^ 2 / (8 * Real.pi * K_vac r) * (u₁⁻¹ - u₂⁻¹) := by
      dsimp [s₁, s₂]; field_simp [hu₁.ne', hu₂.ne', hk.ne', Real.pi_ne_zero]
    rw [h1, abs_mul, abs_of_nonneg (by positivity [Real.pi_pos])]
  calc |D| * |ksFrac r s₁ - ksFrac r s₂|
      ≤ |D| * (|s₁ - s₂| / ksGamma r) := mul_le_mul_of_nonneg_left hfrac_abs (abs_nonneg D)
    _ = |D| * (D ^ 2 / (8 * Real.pi * K_vac r) * |u₁⁻¹ - u₂⁻¹| / ksGamma r) := by rw [hs_diff]
    _ = |D| ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * |u₁⁻¹ - u₂⁻¹| := by
        rw [← sq_abs D]; ring

/-- Certified integrability and exact pointwise + pairwise `u_*`-continuity of the infinite-domain
KS nuclear softening potential `ksSofteningPot r u Z R` on `(R, ∞)`. -/
lemma ksSofteningPot_integrable_and_bounds {r uStar Z R : ℝ}
    (hr : 4 < r) (hu : 0 < uStar) (hZ : 0 ≤ Z) (hR : 0 < R) :
    IntegrableOn (fun ρ => Z / ρ ^ 2 - E_ks_field r uStar (Z / ρ ^ 2)) (Ioi R) ∧
    0 ≤ ksSofteningPot r uStar Z R ∧
    ksSofteningPot r uStar Z R ≤ Z / R ∧
    ksSofteningPot r uStar Z R ≤ Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * uStar * R ^ 5) := by
  have hk : 0 < K_vac r := K_vac_pos hr
  have hgam : 0 < ksGamma r := (ksGamma_bounds hr).1
  set f_int : ℝ → ℝ := fun ρ => Z / ρ ^ 2 - E_ks_field r uStar (Z / ρ ^ 2)
  have hf_eq : ∀ ρ : ℝ, 0 < ρ →
      f_int ρ = (Z / ρ ^ 2) * ksFrac r (Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4)) := by
    intro ρ hρ
    dsimp [f_int]; unfold E_ks_field ksFrac
    have hs_eq : (Z / ρ ^ 2) ^ 2 / (8 * Real.pi * uStar * K_vac r) =
        Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4) := by
      field_simp [hρ.ne', hu.ne', hk.ne', Real.pi_ne_zero]
    rw [hs_eq]; ring
  have hf_cont : ContinuousOn f_int (Ioi R) := by
    have h1 : ContinuousOn (fun ρ : ℝ =>
        (Z / ρ ^ 2) * ksFrac r (Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4))) (Ioi R) := by
      refine (continuousOn_const.div (continuousOn_pow 2) (fun ρ hρ => (pow_pos (lt_trans hR hρ) 2).ne')).mul ?_
      refine (ksFrac_continuousOn hr).comp
        (continuousOn_const.div (continuousOn_const.mul (continuousOn_pow 4))
          (fun ρ hρ => by have hρ0 := lt_trans hR hρ; positivity [Real.pi_pos]))
        (fun ρ hρ => by have hρ0 := lt_trans hR hρ; exact mem_Ici.mpr (by positivity [Real.pi_pos]))
    exact h1.congr (fun ρ hρ => hf_eq ρ (lt_trans hR hρ))
  have hf_nn : ∀ ρ ∈ Ioi R, 0 ≤ f_int ρ := by
    intro ρ hρ
    have hρ0 : 0 < ρ := lt_trans hR hρ
    rw [hf_eq ρ hρ0]
    exact mul_nonneg (by positivity) (ksFrac_bounds hr (by positivity [Real.pi_pos])).1
  have hf_le_r2 : ∀ ρ ∈ Ioi R, f_int ρ ≤ Z * ρ ^ (-(2 : ℝ)) := by
    intro ρ hρ
    have hρ0 : 0 < ρ := lt_trans hR hρ
    rw [hf_eq ρ hρ0]
    have hfb := (ksFrac_bounds hr (s := Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4))
      (by positivity [Real.pi_pos])).2.1
    have hpow : ρ ^ (-(2 : ℝ)) = 1 / ρ ^ 2 := by
      rw [Real.rpow_neg hρ0.le, show (2 : ℝ) = ((2 : ℕ) : ℝ) by norm_num, Real.rpow_natCast, one_div]
    rw [hpow]
    have hmul : (Z / ρ ^ 2) * ksFrac r (Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4)) ≤
        (Z / ρ ^ 2) * 1 :=
      mul_le_mul_of_nonneg_left hfb.le (by positivity)
    linarith [show (Z / ρ ^ 2) * 1 = Z * (1 / ρ ^ 2) by ring]
  have hf_le_r6 : ∀ ρ ∈ Ioi R,
      f_int ρ ≤ (Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * uStar)) * ρ ^ (-(6 : ℝ)) := by
    intro ρ hρ
    have hρ0 : 0 < ρ := lt_trans hR hρ
    rw [hf_eq ρ hρ0]
    have hfb := (ksFrac_bounds hr (s := Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4))
      (by positivity [Real.pi_pos])).2.2
    have hpow : ρ ^ (-(6 : ℝ)) = 1 / ρ ^ 6 := by
      rw [Real.rpow_neg hρ0.le, show (6 : ℝ) = ((6 : ℕ) : ℝ) by norm_num, Real.rpow_natCast, one_div]
    rw [hpow]
    calc (Z / ρ ^ 2) * ksFrac r (Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4))
        ≤ (Z / ρ ^ 2) * ((Z ^ 2 / (8 * Real.pi * uStar * K_vac r * ρ ^ 4)) / ksGamma r) :=
          mul_le_mul_of_nonneg_left hfb (by positivity)
      _ = (Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * uStar)) * (1 / ρ ^ 6) := by
          field_simp [hρ0.ne', hu.ne', hk.ne', hgam.ne', Real.pi_ne_zero]
  have hint_r2 : IntegrableOn (fun ρ : ℝ => Z * ρ ^ (-(2 : ℝ))) (Ioi R) :=
    (integrableOn_Ioi_rpow_of_lt (by norm_num : (-(2 : ℝ)) < -1) hR).const_mul Z
  have hint_r6 : IntegrableOn (fun ρ : ℝ =>
      (Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * uStar)) * ρ ^ (-(6 : ℝ))) (Ioi R) :=
    (integrableOn_Ioi_rpow_of_lt (by norm_num : (-(6 : ℝ)) < -1) hR).const_mul _
  have hint_f : IntegrableOn f_int (Ioi R) := by
    refine hint_r6.mono' (hf_cont.aestronglyMeasurable measurableSet_Ioi) ?_
    filter_upwards [ae_restrict_mem measurableSet_Ioi] with ρ hρ
    rw [Real.norm_of_nonneg (hf_nn ρ hρ)]
    exact hf_le_r6 ρ hρ
  have hval_r2 : ∫ ρ in Ioi R, (Z * ρ ^ (-(2 : ℝ))) = Z / R := by
    rw [MeasureTheory.integral_const_mul, integral_Ioi_rpow_of_lt (by norm_num : (-(2 : ℝ)) < -1) hR]
    have hpow : R ^ (-(2 : ℝ) + 1) = 1 / R := by
      have : -(2 : ℝ) + 1 = -(1 : ℝ) := by norm_num
      rw [this, Real.rpow_neg hR.le, Real.rpow_one, one_div]
    rw [hpow]; ring
  have hval_r6 : ∫ ρ in Ioi R,
      ((Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * uStar)) * ρ ^ (-(6 : ℝ))) =
      Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * uStar * R ^ 5) := by
    rw [MeasureTheory.integral_const_mul, integral_Ioi_rpow_of_lt (by norm_num : (-(6 : ℝ)) < -1) hR]
    have hpow : R ^ (-(6 : ℝ) + 1) = 1 / R ^ 5 := by
      have : -(6 : ℝ) + 1 = -((5 : ℕ) : ℝ) := by norm_num
      rw [this, Real.rpow_neg hR.le, Real.rpow_natCast, one_div]
    rw [hpow]
    field_simp [hR.ne', hu.ne', hk.ne', hgam.ne', Real.pi_ne_zero]; ring
  have hpot_nn : 0 ≤ ksSofteningPot r uStar Z R :=
    MeasureTheory.setIntegral_nonneg measurableSet_Ioi hf_nn
  have hpot_le_r2 : ksSofteningPot r uStar Z R ≤ Z / R := by
    rw [← hval_r2]
    exact MeasureTheory.setIntegral_mono_on hint_f hint_r2 measurableSet_Ioi hf_le_r2
  have hpot_le_r6 : ksSofteningPot r uStar Z R ≤
      Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * uStar * R ^ 5) := by
    rw [← hval_r6]
    exact MeasureTheory.setIntegral_mono_on hint_f hint_r6 measurableSet_Ioi hf_le_r6
  exact ⟨hint_f, hpot_nn, hpot_le_r2, hpot_le_r6⟩

/-- Exact pairwise `u_*`-continuity and strict separation of `ksSofteningPot` for `0 < u₁ < u₂`. -/
lemma ksSofteningPot_pairwise_diff_bounds {r u₁ u₂ Z R : ℝ}
    (hr : 4 < r) (hu₁ : 0 < u₁) (hu12 : u₁ < u₂) (hZ : 0 < Z) (hR : 0 < R) :
    0 < ksSofteningPot r u₁ Z R - ksSofteningPot r u₂ Z R ∧
    ksSofteningPot r u₁ Z R - ksSofteningPot r u₂ Z R ≤
      Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * R ^ 5) * (u₁⁻¹ - u₂⁻¹) := by
  have hu₂ : 0 < u₂ := lt_trans hu₁ hu12
  have hk : 0 < K_vac r := K_vac_pos hr
  have hgam : 0 < ksGamma r := (ksGamma_bounds hr).1
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  have hint1 := (ksSofteningPot_integrable_and_bounds hr hu₁ hZ.le hR).1
  have hint2 := (ksSofteningPot_integrable_and_bounds hr hu₂ hZ.le hR).1
  set g : ℝ → ℝ := fun ρ => E_ks_field r u₂ (Z / ρ ^ 2) - E_ks_field r u₁ (Z / ρ ^ 2)
  have hsub : ksSofteningPot r u₁ Z R - ksSofteningPot r u₂ Z R = ∫ ρ in Ioi R, g ρ := by
    unfold ksSofteningPot
    rw [← MeasureTheory.integral_sub hint1 hint2]
    refine MeasureTheory.setIntegral_congr_fun measurableSet_Ioi fun ρ _ => ?_
    dsimp [g]; ring
  have hg_pos : ∀ ρ ∈ Ioi R, 0 < g ρ := by
    intro ρ hρ
    have hρ0 : 0 < ρ := lt_trans hR hρ
    set D := Z / ρ ^ 2
    have hD : 0 < D := div_pos hZ (sq_pos_of_pos hρ0)
    set s₁ := D ^ 2 / (8 * Real.pi * u₁ * K_vac r)
    set s₂ := D ^ 2 / (8 * Real.pi * u₂ * K_vac r)
    have hs₂_nn : 0 ≤ s₂ := by dsimp [s₂]; positivity [Real.pi_pos]
    have hs_lt : s₂ < s₁ := by
      dsimp [s₁, s₂]
      have h8pk : 0 < 8 * Real.pi * K_vac r := by positivity [Real.pi_pos]
      exact div_lt_div_of_pos_left (sq_pos_of_pos hD) (by positivity [Real.pi_pos])
        (by nlinarith)
    have hK_lt : K_ks r s₂ < K_ks r s₁ := hspec.2.2.2 hs₂_nn (le_trans hs₂_nn hs_lt.le) hs_lt
    have hK2_pos : 0 < K_ks r s₂ := (hspec.1 s₂ hs₂_nn).1
    have hinv_lt : K_vac r / K_ks r s₁ < K_vac r / K_ks r s₂ :=
      div_lt_div_of_pos_left hk hK2_pos hK_lt
    dsimp [g]; unfold E_ks_field
    change (K_vac r / K_ks r s₂) * D - (K_vac r / K_ks r s₁) * D > 0
    nlinarith
  have hg_le : ∀ ρ ∈ Ioi R,
      g ρ ≤ (Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * (u₁⁻¹ - u₂⁻¹)) * ρ ^ (-(6 : ℝ)) := by
    intro ρ hρ
    have hρ0 : 0 < ρ := lt_trans hR hρ
    have hpb := E_ks_field_pairwise_u_bound hr hu₁ hu₂ (D := Z / ρ ^ 2)
    have hinv_pos : 0 < u₁⁻¹ - u₂⁻¹ := by
      have : u₂⁻¹ < u₁⁻¹ := inv_strictAnti₀ hu₁ hu12
      linarith
    have hD_nn : 0 ≤ Z / ρ ^ 2 := by positivity
    rw [abs_of_pos (hg_pos ρ hρ), abs_of_nonneg hD_nn, abs_of_pos hinv_pos] at hpb
    have hpow : ρ ^ (-(6 : ℝ)) = 1 / ρ ^ 6 := by
      rw [Real.rpow_neg hρ0.le, show (6 : ℝ) = ((6 : ℕ) : ℝ) by norm_num, Real.rpow_natCast, one_div]
    rw [hpow]
    calc g ρ ≤ (Z / ρ ^ 2) ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * (u₁⁻¹ - u₂⁻¹) := hpb
      _ = (Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * (u₁⁻¹ - u₂⁻¹)) * (1 / ρ ^ 6) := by
          field_simp [hρ0.ne', hk.ne', hgam.ne', Real.pi_ne_zero]
  have hint_g : IntegrableOn g (Ioi R) := by
    have h1 := hint1.sub hint2
    refine h1.congr_fun (fun ρ _ => ?_) measurableSet_Ioi
    dsimp [g]; ring
  have hint_ub : IntegrableOn (fun ρ : ℝ =>
      (Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * (u₁⁻¹ - u₂⁻¹)) * ρ ^ (-(6 : ℝ))) (Ioi R) :=
    (integrableOn_Ioi_rpow_of_lt (by norm_num : (-(6 : ℝ)) < -1) hR).const_mul _
  have hupper : ∫ ρ in Ioi R, g ρ ≤
      Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * R ^ 5) * (u₁⁻¹ - u₂⁻¹) := by
    have hmono := MeasureTheory.setIntegral_mono_on hint_g hint_ub measurableSet_Ioi hg_le
    have hval : ∫ ρ in Ioi R,
        ((Z ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * (u₁⁻¹ - u₂⁻¹)) * ρ ^ (-(6 : ℝ))) =
        Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * R ^ 5) * (u₁⁻¹ - u₂⁻¹) := by
      rw [MeasureTheory.integral_const_mul, integral_Ioi_rpow_of_lt (by norm_num : (-(6 : ℝ)) < -1) hR]
      have hpow : R ^ (-(6 : ℝ) + 1) = 1 / R ^ 5 := by
        have : -(6 : ℝ) + 1 = -((5 : ℕ) : ℝ) := by norm_num
        rw [this, Real.rpow_neg hR.le, Real.rpow_natCast, one_div]
      rw [hpow]
      field_simp [hR.ne', hk.ne', hgam.ne', Real.pi_ne_zero]; ring
    linarith
  -- Strict positivity by lower-bounding on the compact subinterval [R + 1, R + 2] ⊂ (R, ∞)
  have hpos : 0 < ∫ ρ in Ioi R, g ρ := by
    have hsub_set : Icc (R + 1) (R + 2) ⊆ Ioi R := fun ρ hρ =>
      Set.mem_Ioi.mpr (by linarith [(Set.mem_Icc.mp hρ).1])
    have hg_cont : ContinuousOn g (Icc (R + 1) (R + 2)) := by
      have h1 : ContinuousOn (fun ρ : ℝ =>
          (Z / ρ ^ 2) * (ksFrac r (Z ^ 2 / (8 * Real.pi * u₁ * K_vac r * ρ ^ 4)) -
            ksFrac r (Z ^ 2 / (8 * Real.pi * u₂ * K_vac r * ρ ^ 4)))) (Ioi R) := by
        refine (continuousOn_const.div (continuousOn_pow 2)
          (fun ρ hρ => (pow_pos (lt_trans hR (Set.mem_Ioi.mp hρ)) 2).ne')).mul ?_
        have hcomp_u : ∀ u : ℝ, 0 < u →
            ContinuousOn (fun ρ : ℝ => ksFrac r (Z ^ 2 / (8 * Real.pi * u * K_vac r * ρ ^ 4))) (Ioi R) := by
          intro u hu
          refine (ksFrac_continuousOn hr).comp
            (continuousOn_const.div (continuousOn_const.mul (continuousOn_pow 4))
              (fun ρ hρ => by have hρ0 : 0 < ρ := lt_trans hR (Set.mem_Ioi.mp hρ); positivity [Real.pi_pos]))
            (fun ρ hρ => by have hρ0 : 0 < ρ := lt_trans hR (Set.mem_Ioi.mp hρ); exact Set.mem_Ici.mpr (by positivity [Real.pi_pos]))
        exact (hcomp_u u₁ hu₁).sub (hcomp_u u₂ hu₂)
      refine (h1.mono hsub_set).congr fun ρ hρ => ?_
      have hρ0 : 0 < ρ := lt_trans hR (Set.mem_Ioi.mp (hsub_set hρ))
      dsimp [g]; unfold E_ks_field ksFrac
      have hs1 : (Z / ρ ^ 2) ^ 2 / (8 * Real.pi * u₁ * K_vac r) =
          Z ^ 2 / (8 * Real.pi * u₁ * K_vac r * ρ ^ 4) := by
        field_simp [hρ0.ne', hu₁.ne', hk.ne', Real.pi_ne_zero]
      have hs2 : (Z / ρ ^ 2) ^ 2 / (8 * Real.pi * u₂ * K_vac r) =
          Z ^ 2 / (8 * Real.pi * u₂ * K_vac r * ρ ^ 4) := by
        field_simp [hρ0.ne', hu₂.ne', hk.ne', Real.pi_ne_zero]
      rw [hs1, hs2]; ring
    obtain ⟨ρ₀, hρ₀mem, hρ₀min⟩ :=
      isCompact_Icc.exists_isMinOn (nonempty_Icc.mpr (by linarith : R + 1 ≤ R + 2)) hg_cont
    have hm_pos : 0 < g ρ₀ := hg_pos ρ₀ (hsub_set hρ₀mem)
    have hle1 : ∫ ρ in Icc (R + 1) (R + 2), g ρ ≤ ∫ ρ in Ioi R, g ρ :=
      MeasureTheory.setIntegral_mono_set hint_g
        (ae_restrict_of_forall_mem measurableSet_Ioi (fun ρ hρ => (hg_pos ρ hρ).le))
        (Eventually.of_forall hsub_set)
    have hle2 : ∫ _ρ in Icc (R + 1) (R + 2), g ρ₀ ≤ ∫ ρ in Icc (R + 1) (R + 2), g ρ :=
      MeasureTheory.setIntegral_mono_on
        (integrableOn_const (hs := measure_Icc_lt_top.ne))
        (hint_g.mono_set hsub_set) measurableSet_Icc (fun ρ hρ => hρ₀min hρ)
    have hconst : ∫ _ρ in Icc (R + 1) (R + 2), g ρ₀ = g ρ₀ := by
      rw [MeasureTheory.setIntegral_const, Measure.real, Real.volume_Icc]
      have hdiff : R + 2 - (R + 1) = 1 := by ring
      rw [hdiff, ENNReal.toReal_ofReal (by norm_num : (0 : ℝ) ≤ 1), one_smul]
    linarith
  rw [hsub]
  exact ⟨hpos, hupper⟩

/-- Exact `Q`-derivative of `quadPolTerm` (exported locally for Part 2b). -/
private lemma quadPolTerm_hasDerivAt_Q {r uStar Rj Q : ℝ} (hr : 4 < r) (hu : 0 < uStar) (hRj : 0 < Rj) :
    HasDerivAt (quadPolTerm r uStar Rj) (Q / Rj ^ 2 - E_ks_field r uStar (Q / Rj ^ 2)) Q := by
  have hk : 0 < K_vac r := K_vac_pos hr
  have hspec := K_ks_and_F_ks_spec_and_sandwich hr
  have henv := ks_envelope_deriv_concavity_convexity_and_screening hr hu
  set cR := 8 * Real.pi * Rj ^ 4 * uStar * K_vac r
  have hcR : 0 < cR := by dsimp [cR]; positivity [Real.pi_pos]
  have hs_fn : HasDerivAt (fun x : ℝ => x ^ 2 / cR) (2 * Q / cR) Q := by
    have h1 : HasDerivAt (fun x : ℝ => x ^ 2) (2 * Q) Q := by
      convert (hasDerivAt_id' Q).pow 2 using 1; ring
    exact h1.div_const cR
  have hG_comp : HasDerivAt (fun x : ℝ => ksSofteningExcess r (x ^ 2 / cR))
      (K_vac r * (1 - K_vac r / K_ks r (Q ^ 2 / cR)) * (2 * Q / cR)) Q := by
    rcases eq_or_ne Q 0 with rfl | hQ
    · have h0 : K_vac r * (1 - K_vac r / K_ks r (0 ^ 2 / cR)) * (2 * 0 / cR) = 0 := by simp
      rw [h0, hasDerivAt_iff_tendsto_slope_zero]
      have hG0 : ksSofteningExcess r (0 ^ 2 / cR) = 0 := by
        unfold ksSofteningExcess; simp [hspec.2.2.1]
      refine squeeze_zero_norm' ?_ (by
        have habs0 : Tendsto (fun t : ℝ => |t|) (nhdsWithin 0 {0}ᶜ) (nhds 0) := by
          simpa using ((continuous_abs : Continuous fun t : ℝ => |t|).continuousAt
            (x := (0 : ℝ))).tendsto.mono_left (nhdsWithin_le_nhds (s := ({0}ᶜ : Set ℝ)))
        simpa [mul_zero] using (tendsto_const_nhds (x := K_vac r / cR)).mul habs0)
      filter_upwards [self_mem_nhdsWithin] with t ht
      rw [hG0, sub_zero]
      have hs_nn : 0 ≤ t ^ 2 / cR := by positivity
      have hG_nn : 0 ≤ ksSofteningExcess r (t ^ 2 / cR) := by
        unfold ksSofteningExcess; linarith [(hspec.1 _ hs_nn).2.2.2.2.2.2.2.2.1]
      have hG_le : ksSofteningExcess r (t ^ 2 / cR) ≤ K_vac r * (t ^ 2 / cR) := by
        have hF_nn : 0 ≤ F_ks r (t ^ 2 / cR) := by
          have hlow := (hspec.1 _ hs_nn).2.2.2.2.2.2.2.1
          have := Real.rpow_nonneg hs_nn (1 / 3 : ℝ)
          have hpos_low : 0 ≤ (2 * (K_vac r) ^ 2 / r) *
              ((t ^ 2 / cR) / (1 + (t ^ 2 / cR) ^ (1 / 3 : ℝ))) := by positivity
          linarith
        unfold ksSofteningExcess; linarith
      simpa [smul_eq_mul, Real.norm_eq_abs, abs_mul, abs_inv, abs_of_nonneg hG_nn] using
        calc |t|⁻¹ * ksSofteningExcess r (t ^ 2 / cR)
            ≤ |t|⁻¹ * (K_vac r * (t ^ 2 / cR)) :=
              mul_le_mul_of_nonneg_left hG_le (inv_nonneg.mpr (abs_nonneg t))
          _ = (K_vac r / cR) * |t| := by
              rw [← sq_abs t]; field_simp [(abs_pos.mpr ht).ne']
    · have hs_pos : 0 < Q ^ 2 / cR := div_pos (sq_pos_of_ne_zero hQ) hcR
      have hF_d := henv.2.2.1 (Q ^ 2 / cR) hs_pos
      have hG_d : HasDerivAt (ksSofteningExcess r)
          (K_vac r - (K_vac r) ^ 2 / K_ks r (Q ^ 2 / cR)) (Q ^ 2 / cR) := by
        unfold ksSofteningExcess
        convert ((hasDerivAt_id' (Q ^ 2 / cR)).const_mul (K_vac r)).sub hF_d using 1; ring
      convert hG_d.comp Q hs_fn using 1; ring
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

/-- **Actual Finite-Mesh Nonlinear KS + Bare-Linearization `u_*`-Perturbation Bound:**
for BOTH `subBare = false` (finite nuclei, `living_on == 1`) and `subBare = true` (point KS nuclei
with discrete bare-nucleus linearization subtraction, `living_on == 2`),
`|U_pol(u₂, ρ) - U_pol(u₁, ρ)| ≤ N * δ_pol`, where
`δ_pol ≥ (|u₁⁻¹ - u₂⁻¹| / (8π k γ)) ∑_j (w_j |C j i| / R_j⁶) (M_j³ + |Q_{n,j}|³)` for every `i`. -/
theorem ksFiniteMeshPolEnergy_u_bound {I J : ℕ} {r u₁ u₂ : ℝ} (hr : 4 < r)
    (hu₁ : 0 < u₁) (hu₂ : 0 < u₂) (subBare : Bool)
    (w R Q_n M_bound : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ) (ρ : Fin I → ℝ) (N δ_pol : ℝ)
    (hw : ∀ j, 0 ≤ w j) (hR : ∀ j, 0 < R j)
    (hρ : ∀ i, 0 ≤ ρ i) (hρsum : ∑ i : Fin I, ρ i = N)
    (hM : ∀ j i, |Q_n j| + N * |C j i| ≤ M_bound j)
    (hM_nn : ∀ j, |Q_n j| ≤ M_bound j)
    (hδ : ∀ i : Fin I,
      |u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
        ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_bound j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) :
    |ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C ρ -
      ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C ρ| ≤ N * δ_pol := by
  have hk : 0 < K_vac r := K_vac_pos hr
  have hgam : 0 < ksGamma r := (ksGamma_bounds hr).1
  have hN_nn : 0 ≤ N := by rw [← hρsum]; exact Finset.sum_nonneg fun i _ => hρ i
  set Q_e : Fin J → ℝ := fun j => ∑ i : Fin I, C j i * ρ i
  -- Bound |Q_e j| ≤ ∑ i, |C j i| * ρ i and |Q_n j| + |Q_e j| ≤ M_bound j
  have hQe_abs : ∀ j : Fin J, |Q_e j| ≤ ∑ i : Fin I, |C j i| * ρ i := by
    intro j
    calc |∑ i : Fin I, C j i * ρ i|
        ≤ ∑ i : Fin I, |C j i * ρ i| := Finset.abs_sum_le_sum_abs _ _
      _ = ∑ i : Fin I, |C j i| * ρ i :=
          Finset.sum_congr rfl fun i _ => by rw [abs_mul, abs_of_nonneg (hρ i)]
  have hQM : ∀ j : Fin J, |Q_n j| + |Q_e j| ≤ M_bound j := by
    intro j
    by_cases hI : Nonempty (Fin I)
    · have hsum_le : ∑ i : Fin I, (|Q_n j| + N * |C j i|) * ρ i ≤ ∑ i : Fin I, M_bound j * ρ i :=
        Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (hM j i) (hρ i)
      rcases hN_nn.eq_or_lt with hN0 | hNpos
      · have hρ0 : ∀ i : Fin I, ρ i = 0 := fun i =>
          (Finset.sum_eq_zero_iff_of_nonneg (fun k _ => hρ k)).mp (hρsum.trans hN0.symm) i
            (Finset.mem_univ i)
        have hQe0 : Q_e j = 0 := by
          dsimp [Q_e]; exact Finset.sum_eq_zero fun i _ => by rw [hρ0 i, mul_zero]
        rw [hQe0, abs_zero, add_zero]
        exact hM_nn j
      · have hlhs : ∑ i : Fin I, (|Q_n j| + N * |C j i|) * ρ i =
            N * (|Q_n j| + ∑ i : Fin I, |C j i| * ρ i) := by
          have h1 : ∀ i : Fin I, (|Q_n j| + N * |C j i|) * ρ i =
              |Q_n j| * ρ i + N * (|C j i| * ρ i) := fun i => by ring
          simp_rw [h1, Finset.sum_add_distrib, ← Finset.mul_sum, hρsum]
          ring
        have hrhs : ∑ i : Fin I, M_bound j * ρ i = N * M_bound j := by
          rw [← Finset.mul_sum, hρsum]; ring
        rw [hlhs, hrhs] at hsum_le
        have hbase : |Q_n j| + ∑ i : Fin I, |C j i| * ρ i ≤ M_bound j :=
          le_of_mul_le_mul_left hsum_le hNpos
        linarith [hQe_abs j]
    · have hQe0 : Q_e j = 0 := by
        dsimp [Q_e]; exact Finset.sum_eq_zero fun i _ => (hI ⟨i⟩).elim
      rw [hQe0, abs_zero, add_zero]
      exact hM_nn j
  -- Nodewise bound for U_corr part using 1D MVT on t ∈ [0, 1]
  have hcorr_node : ∀ j : Fin J,
      |(quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₂ (R j) (Q_n j - Q_e j)) -
       (quadPolTerm r u₁ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j - Q_e j))| ≤
        |Q_e j| * (M_bound j) ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
    intro j
    let φ : ℝ → ℝ := fun t =>
      quadPolTerm r u₂ (R j) (Q_n j - (1 - t) * Q_e j) -
      quadPolTerm r u₁ (R j) (Q_n j - (1 - t) * Q_e j)
    let φ' : ℝ → ℝ := fun t =>
      Q_e j * (E_ks_field r u₁ ((Q_n j - (1 - t) * Q_e j) / (R j) ^ 2) -
               E_ks_field r u₂ ((Q_n j - (1 - t) * Q_e j) / (R j) ^ 2))
    have hφ_d : ∀ t : ℝ, HasDerivAt φ (φ' t) t := by
      intro t
      have ha : HasDerivAt (fun s => Q_n j - (1 - s) * Q_e j) (Q_e j) t := by
        have h1 : (fun s => Q_n j - (1 - s) * Q_e j) = fun s => (Q_n j - Q_e j) + Q_e j * s := by
          ext s; ring
        rw [h1]
        convert (hasDerivAt_const t (Q_n j - Q_e j)).add ((hasDerivAt_id' t).const_mul (Q_e j)) using 1
        ring
      have hd2 := (quadPolTerm_hasDerivAt_Q hr hu₂ (hR j)).comp t ha
      have hd1 := (quadPolTerm_hasDerivAt_Q hr hu₁ (hR j)).comp t ha
      convert hd2.sub hd1 using 1
      dsimp [φ']; ring
    obtain ⟨c, hc, hmvt⟩ := exists_hasDerivAt_eq_slope φ φ' zero_lt_one
      (fun t _ => (hφ_d t).continuousAt.continuousWithinAt)
      (fun t _ => hφ_d t)
    have hdiff : (quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₂ (R j) (Q_n j - Q_e j)) -
        (quadPolTerm r u₁ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j - Q_e j)) = φ' c := by
      have h1 : φ 1 - φ 0 = φ' c := by simpa using hmvt.symm
      have hφ1 : φ 1 = quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j) := by
        dsimp [φ]; ring_nf
      have hφ0 : φ 0 = quadPolTerm r u₂ (R j) (Q_n j - Q_e j) -
          quadPolTerm r u₁ (R j) (Q_n j - Q_e j) := by dsimp [φ]; ring_nf
      rw [hφ1, hφ0] at h1; linarith
    rw [hdiff]
    dsimp [φ']
    rw [abs_mul, abs_sub_comm]
    set Qc := Q_n j - (1 - c) * Q_e j
    have hQc_le : |Qc| ≤ M_bound j := by
      have h1c_nn : 0 ≤ 1 - c := by linarith [hc.2]
      have h1c_le : 1 - c ≤ 1 := by linarith [hc.1]
      calc |Q_n j - (1 - c) * Q_e j|
          ≤ |Q_n j| + |(1 - c) * Q_e j| := abs_sub _ _
        _ = |Q_n j| + (1 - c) * |Q_e j| := by rw [abs_mul, abs_of_nonneg h1c_nn]
        _ ≤ |Q_n j| + |Q_e j| := by nlinarith [abs_nonneg (Q_e j)]
        _ ≤ M_bound j := hQM j
    have hpb := E_ks_field_pairwise_u_bound hr hu₁ hu₂ (D := Qc / (R j) ^ 2)
    have hD3_le : |Qc / (R j) ^ 2| ^ 3 ≤ (M_bound j) ^ 3 / (R j) ^ 6 := by
      rw [abs_div, abs_of_pos (sq_pos_of_pos (hR j)), div_pow]
      have hpow6 : ((R j) ^ 2) ^ 3 = (R j) ^ 6 := by ring
      rw [hpow6]
      exact div_le_div_of_nonneg_right (pow_le_pow_left₀ (abs_nonneg Qc) hQc_le 3) (by positivity)
    have hE_le : |E_ks_field r u₂ (Qc / (R j) ^ 2) - E_ks_field r u₁ (Qc / (R j) ^ 2)| ≤
        (M_bound j) ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
      calc |E_ks_field r u₂ (Qc / (R j) ^ 2) - E_ks_field r u₁ (Qc / (R j) ^ 2)|
          ≤ |Qc / (R j) ^ 2| ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * |u₁⁻¹ - u₂⁻¹| := hpb
        _ ≤ ((M_bound j) ^ 3 / (R j) ^ 6) / (8 * Real.pi * K_vac r * ksGamma r) * |u₁⁻¹ - u₂⁻¹| :=
            mul_le_mul_of_nonneg_right
              (div_le_div_of_nonneg_right hD3_le (by positivity [Real.pi_pos])) (abs_nonneg _)
        _ = (M_bound j) ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
            ring
    calc |Q_e j| * |E_ks_field r u₂ (Qc / (R j) ^ 2) - E_ks_field r u₁ (Qc / (R j) ^ 2)|
        ≤ |Q_e j| * ((M_bound j) ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) *
            |u₁⁻¹ - u₂⁻¹|) := mul_le_mul_of_nonneg_left hE_le (abs_nonneg _)
      _ = |Q_e j| * (M_bound j) ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) *
            |u₁⁻¹ - u₂⁻¹| := by ring
  -- Nodewise bound for bare-linearization subtraction term (when subBare = true)
  have hbare_node : ∀ j : Fin J,
      |Q_e j * ((Q_n j / (R j) ^ 2 - E_ks_field r u₂ (Q_n j / (R j) ^ 2)) -
                (Q_n j / (R j) ^ 2 - E_ks_field r u₁ (Q_n j / (R j) ^ 2)))| ≤
        |Q_e j| * |Q_n j| ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
    intro j
    have hrew : (Q_n j / (R j) ^ 2 - E_ks_field r u₂ (Q_n j / (R j) ^ 2)) -
        (Q_n j / (R j) ^ 2 - E_ks_field r u₁ (Q_n j / (R j) ^ 2)) =
        E_ks_field r u₁ (Q_n j / (R j) ^ 2) - E_ks_field r u₂ (Q_n j / (R j) ^ 2) := by ring
    rw [hrew, abs_mul, abs_sub_comm]
    have hpb := E_ks_field_pairwise_u_bound hr hu₁ hu₂ (D := Q_n j / (R j) ^ 2)
    have hD3 : |Q_n j / (R j) ^ 2| ^ 3 = |Q_n j| ^ 3 / (R j) ^ 6 := by
      rw [abs_div, abs_of_pos (sq_pos_of_pos (hR j)), div_pow]; ring
    rw [hD3] at hpb
    calc |Q_e j| * |E_ks_field r u₂ (Q_n j / (R j) ^ 2) - E_ks_field r u₁ (Q_n j / (R j) ^ 2)|
        ≤ |Q_e j| * (|Q_n j| ^ 3 / (R j) ^ 6 / (8 * Real.pi * K_vac r * ksGamma r) * |u₁⁻¹ - u₂⁻¹|) :=
          mul_le_mul_of_nonneg_left hpb (abs_nonneg _)
      _ = |Q_e j| * |Q_n j| ^ 3 / (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
          ring
  -- Combine both terms and exchange sums over j and i
  have hsum_bound : |ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C ρ -
      ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C ρ| ≤
      ∑ j : Fin J, w j * |Q_e j| * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
        (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
    unfold ksFiniteMeshPolEnergy
    cases subBare
    · simp only [Bool.false_eq_true, ↓reduceIte, sub_zero]
      rw [← Finset.sum_sub_distrib]
      calc |∑ j : Fin J, (w j * (quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₂ (R j) (Q_n j - Q_e j)) -
              w j * (quadPolTerm r u₁ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j - Q_e j)))|
          ≤ ∑ j : Fin J, |w j * (quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₂ (R j) (Q_n j - Q_e j)) -
              w j * (quadPolTerm r u₁ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j - Q_e j))| :=
            Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ j : Fin J, w j * |Q_e j| * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
              (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
            refine Finset.sum_le_sum fun j _ => ?_
            rw [← mul_sub, abs_mul, abs_of_nonneg (hw j)]
            have h1 := mul_le_mul_of_nonneg_left (hcorr_node j) (hw j)
            have h2 : 0 ≤ w j * |Q_e j| * |Q_n j| ^ 3 /
                (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
              have hhw := hw j; have hRj := hR j; positivity [Real.pi_pos]
            have hadd : w j * (|Q_e j| * (M_bound j) ^ 3 /
                  (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹|) +
                w j * |Q_e j| * |Q_n j| ^ 3 /
                  (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| =
                w j * |Q_e j| * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
                  (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by ring
            linarith
    · simp only [↓reduceIte]
      have hreorg :
          (∑ j : Fin J, w j * (quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₂ (R j) (Q_n j - Q_e j)) -
           ∑ j : Fin J, w j * Q_e j * (Q_n j / (R j) ^ 2 - E_ks_field r u₂ (Q_n j / (R j) ^ 2))) -
          (∑ j : Fin J, w j * (quadPolTerm r u₁ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j - Q_e j)) -
           ∑ j : Fin J, w j * Q_e j * (Q_n j / (R j) ^ 2 - E_ks_field r u₁ (Q_n j / (R j) ^ 2))) =
          ∑ j : Fin J,
            (w j * ((quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₂ (R j) (Q_n j - Q_e j)) -
                    (quadPolTerm r u₁ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j - Q_e j))) -
             w j * (Q_e j * ((Q_n j / (R j) ^ 2 - E_ks_field r u₂ (Q_n j / (R j) ^ 2)) -
                             (Q_n j / (R j) ^ 2 - E_ks_field r u₁ (Q_n j / (R j) ^ 2))))) := by
        simp only [mul_sub, mul_assoc, Finset.sum_sub_distrib]
        ring
      rw [hreorg]
      calc |∑ j : Fin J, _|
          ≤ ∑ j : Fin J, |_| := Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ j : Fin J, w j * |Q_e j| * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
              (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
            refine Finset.sum_le_sum fun j _ => ?_
            have htri := abs_sub
              (w j * ((quadPolTerm r u₂ (R j) (Q_n j) - quadPolTerm r u₂ (R j) (Q_n j - Q_e j)) -
                      (quadPolTerm r u₁ (R j) (Q_n j) - quadPolTerm r u₁ (R j) (Q_n j - Q_e j))))
              (w j * (Q_e j * ((Q_n j / (R j) ^ 2 - E_ks_field r u₂ (Q_n j / (R j) ^ 2)) -
                               (Q_n j / (R j) ^ 2 - E_ks_field r u₁ (Q_n j / (R j) ^ 2)))))
            rw [abs_mul, abs_of_nonneg (hw j), abs_mul, abs_of_nonneg (hw j)] at htri
            have h1 := mul_le_mul_of_nonneg_left (hcorr_node j) (hw j)
            have h2 := mul_le_mul_of_nonneg_left (hbare_node j) (hw j)
            have hsum_eq :
                w j * (|Q_e j| * (M_bound j) ^ 3 /
                  (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹|) +
                w j * (|Q_e j| * |Q_n j| ^ 3 /
                  (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹|) =
                w j * |Q_e j| * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
                  (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by ring
            linarith
  calc |ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C ρ -
        ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C ρ|
      ≤ ∑ j : Fin J, w j * |Q_e j| * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
          (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := hsum_bound
    _ ≤ ∑ j : Fin J, w j * (∑ i : Fin I, |C j i| * ρ i) * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
          (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
        refine Finset.sum_le_sum fun j _ => ?_
        have hM_nonneg : 0 ≤ M_bound j := le_trans (abs_nonneg _) (hM_nn j)
        have hcoeff : 0 ≤ w j * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
            (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| := by
          have hhw := hw j; have hRj := hR j; positivity [Real.pi_pos]
        have h1 : w j * |Q_e j| * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
              (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| =
            |Q_e j| * (w j * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
              (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹|) := by ring
        have h2 : w j * (∑ i : Fin I, |C j i| * ρ i) * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
              (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| =
            (∑ i : Fin I, |C j i| * ρ i) * (w j * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
              (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹|) := by ring
        rw [h1, h2]
        exact mul_le_mul_of_nonneg_right (hQe_abs j) hcoeff
    _ = ∑ i : Fin I, ρ i *
          (|u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
            ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_bound j) ^ 3 + |Q_n j| ^ 3)) := by
        have h1 : ∀ j : Fin J,
            w j * (∑ i : Fin I, |C j i| * ρ i) * ((M_bound j) ^ 3 + |Q_n j| ^ 3) /
              (8 * Real.pi * K_vac r * ksGamma r * (R j) ^ 6) * |u₁⁻¹ - u₂⁻¹| =
            ∑ i : Fin I, ρ i * (|u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
              (w j * |C j i| / (R j) ^ 6 * ((M_bound j) ^ 3 + |Q_n j| ^ 3))) := by
          intro j
          rw [Finset.mul_sum, Finset.sum_mul, Finset.sum_div, Finset.sum_mul]
          refine Finset.sum_congr rfl fun i _ => by ring
        simp_rw [h1]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.mul_sum, ← Finset.mul_sum]
    _ ≤ ∑ i : Fin I, ρ i * δ_pol :=
        Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (hδ i) (hρ i)
    _ = N * δ_pol := by rw [← Finset.sum_mul, hρsum]

/-- Exact one-electron Hermitian X2C trace perturbation bound on the complex Stiefel manifold:
if `|(vᴴ *ᵥ (h₂ - h₁) *ᵥ v).re| ≤ δ_h * ∑_a ‖v_a‖²` for every `v` and `Xᴴ * X = 1`, then
`|Re Tr(Xᴴ h₂ X) - Re Tr(Xᴴ h₁ X)| ≤ N * δ_h`. -/
theorem stiefel_one_electron_trace_perturbation {M N : ℕ}
    (h₁ h₂ : Matrix (Fin M) (Fin M) ℂ) (X : Matrix (Fin M) (Fin N) ℂ) (δ_h : ℝ)
    (hX : Xᴴ * X = 1)
    (hop : ∀ v : Fin M → ℂ,
      |(dotProduct (star v) ((h₂ - h₁) *ᵥ v)).re| ≤ δ_h * ∑ a : Fin M, Complex.normSq (v a)) :
    |((Xᴴ * h₂ * X).trace).re - ((Xᴴ * h₁ * X).trace).re| ≤ (N : ℝ) * δ_h := by
  have hdiff : ((Xᴴ * h₂ * X).trace).re - ((Xᴴ * h₁ * X).trace).re =
      ∑ j : Fin N, (dotProduct (star (fun a => X a j)) ((h₂ - h₁) *ᵥ (fun a => X a j))).re := by
    have hmat : Xᴴ * h₂ * X - Xᴴ * h₁ * X = Xᴴ * (h₂ - h₁) * X := by
      rw [Matrix.mul_sub, Matrix.sub_mul]
    rw [← Complex.sub_re, ← Matrix.trace_sub, hmat]
    simp only [Matrix.trace, Matrix.diag, Complex.re_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    congr 1
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, dotProduct, Matrix.mulVec, Pi.star_apply]
    trans ∑ k : Fin M, ∑ l : Fin M, star (X k j) * ((h₂ - h₁) k l * X l j)
    · rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun k _ => ?_
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun l _ => by ring
    · refine Finset.sum_congr rfl fun k _ => by rw [Finset.mul_sum]
  have hcol_norm : ∀ j : Fin N, ∑ a : Fin M, Complex.normSq (X a j) = 1 := by
    intro j
    have hij := congrArg (fun A : Matrix (Fin N) (Fin N) ℂ => (A j j).re) hX
    simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Matrix.one_apply_eq,
      Complex.one_re, Complex.re_sum] at hij
    have hterm : ∀ a : Fin M, (star (X a j) * X a j).re = Complex.normSq (X a j) := by
      intro a
      simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
      ring
    simp_rw [hterm] at hij
    exact hij
  rw [hdiff]
  calc |∑ j : Fin N, (dotProduct (star (fun a => X a j)) ((h₂ - h₁) *ᵥ (fun a => X a j))).re|
      ≤ ∑ j : Fin N, |(dotProduct (star (fun a => X a j)) ((h₂ - h₁) *ᵥ (fun a => X a j))).re| :=
        Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ j : Fin N, δ_h * ∑ a : Fin M, Complex.normSq (X a j) :=
        Finset.sum_le_sum fun j _ => hop (fun a => X a j)
    _ = ∑ _j : Fin N, δ_h := Finset.sum_congr rfl fun j _ => by rw [hcol_norm j, mul_one]
    _ = (N : ℝ) * δ_h := by simp

/-- General infimum stability on a nonempty bounded-below domain under a uniform pointwise bound. -/
lemma abs_sInf_range_sub_le {α : Type*} [Nonempty α] (f₁ f₂ : α → ℝ) (ε : ℝ)
    (hb₁ : BddBelow (Set.range f₁)) (hb₂ : BddBelow (Set.range f₂))
    (hbound : ∀ x : α, |f₂ x - f₁ x| ≤ ε) :
    |sInf (Set.range f₂) - sInf (Set.range f₁)| ≤ ε := by
  have h1 : sInf (Set.range f₂) - sInf (Set.range f₁) ≤ ε := by
    have hle : sInf (Set.range f₂) - ε ≤ sInf (Set.range f₁) := by
      refine le_csInf (Set.range_nonempty f₁) ?_
      rintro _ ⟨x, rfl⟩
      have h2 : sInf (Set.range f₂) ≤ f₂ x := csInf_le hb₂ ⟨x, rfl⟩
      have hbx := (abs_le.mp (hbound x)).2
      linarith
    linarith
  have h2 : sInf (Set.range f₁) - sInf (Set.range f₂) ≤ ε := by
    have hle : sInf (Set.range f₁) - ε ≤ sInf (Set.range f₂) := by
      refine le_csInf (Set.range_nonempty f₂) ?_
      rintro _ ⟨x, rfl⟩
      have h1' : sInf (Set.range f₁) ≤ f₁ x := csInf_le hb₁ ⟨x, rfl⟩
      have hbx := (abs_le.mp (hbound x)).1
      linarith
    linarith
  exact abs_le.mpr ⟨by linarith, h1⟩

/-- **HEADLINE PART 2 (`.mathematics`) — SHARPER KS RESPONSE LIPSCHITZ LAW, POINTWISE/PAIRWISE
NUCLEAR POTENTIAL `u_*`-CONTINUITY & ACTUAL FINITE-MESH MANY-ELECTRON VARIATIONAL `u_*`-PLATEAU:**
1. `0 < ksGamma r < 1` and sharper KS Lipschitz `0 ≤ ksFrac r s₂ - ksFrac r s₁ ≤ (s₂ - s₁) / ksGamma r`;
2. Exact pairwise field continuity `|E_ks(u₂, D) - E_ks(u₁, D)| ≤ |D|³ / (8π k γ) * |u₁⁻¹ - u₂⁻¹|`,
   integrable infinite-domain nuclear softening potential `0 ≤ ΔV_u(R) ≤ min(Z/R, Z³/(40π k γ u R⁵))`,
   and strict pairwise potential continuity `0 < ΔV_{u₁}(R) - ΔV_{u₂}(R) ≤ Z³/(40π k γ R⁵) (u₁⁻¹ - u₂⁻¹)`;
3. Exact Hermitian Stiefel 1-electron X2C trace perturbation bound `|Re Tr(Xᴴ h₂ X) - Re Tr(Xᴴ h₁ X)| ≤ N δ_h`;
4. **Actual Finite-Mesh Many-Electron Functional Bound** (derived from the constituent X2C,
   `u`-independent two-electron `E_2e`, nonlinear KS `U_corr`, and optional point-mode discrete
   bare-linearization subtraction `subBare` terms — NOT assumed as a uniform premise!):
   - `|sInf (Set.range E_tot2) - sInf (Set.range E_tot1)| ≤ N (δ_h + δ_pol)`,
   - attained global minimizers obey `|E_tot2 x₂ - E_tot1 x₁| ≤ N (δ_h + δ_pol)`,
   - neutral–cation ionization energies obey `|IE₂ - IE₁| ≤ (2 N - 1) (δ_h + δ_pol)`. -/
theorem ks_sharper_lipschitz_pairwise_potential_and_finite_mesh_plateau_law {r : ℝ} (hr : 4 < r) :
    (0 < ksGamma r ∧ ksGamma r < 1 ∧
      (∀ K : ℝ, K_vac r ≤ K → ksGamma r * K_vac r / K ^ 2 ≤ phiPlusSlopeDeriv r K) ∧
      ∀ s₁ s₂ : ℝ, 0 ≤ s₁ → s₁ ≤ s₂ →
        0 ≤ ksFrac r s₂ - ksFrac r s₁ ∧
        ksFrac r s₂ - ksFrac r s₁ ≤ (s₂ - s₁) / ksGamma r) ∧
    ((∀ u₁ u₂ D : ℝ, 0 < u₁ → 0 < u₂ →
        |E_ks_field r u₂ D - E_ks_field r u₁ D| ≤
          |D| ^ 3 / (8 * Real.pi * K_vac r * ksGamma r) * |u₁⁻¹ - u₂⁻¹|) ∧
      (∀ u Z R : ℝ, 0 < u → 0 ≤ Z → 0 < R →
        IntegrableOn (fun ρ => Z / ρ ^ 2 - E_ks_field r u (Z / ρ ^ 2)) (Ioi R) ∧
        0 ≤ ksSofteningPot r u Z R ∧
        ksSofteningPot r u Z R ≤ Z / R ∧
        ksSofteningPot r u Z R ≤ Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * u * R ^ 5)) ∧
      (∀ u₁ u₂ Z R : ℝ, 0 < u₁ → u₁ < u₂ → 0 < Z → 0 < R →
        0 < ksSofteningPot r u₁ Z R - ksSofteningPot r u₂ Z R ∧
        ksSofteningPot r u₁ Z R - ksSofteningPot r u₂ Z R ≤
          Z ^ 3 / (40 * Real.pi * K_vac r * ksGamma r * R ^ 5) * (u₁⁻¹ - u₂⁻¹))) ∧
    (∀ {M N : ℕ} (h₁ h₂ : Matrix (Fin M) (Fin M) ℂ) (X : Matrix (Fin M) (Fin N) ℂ) (δ_h : ℝ),
      Xᴴ * X = 1 →
      (∀ v : Fin M → ℂ,
        |(dotProduct (star v) ((h₂ - h₁) *ᵥ v)).re| ≤ δ_h * ∑ a : Fin M, Complex.normSq (v a)) →
      |((Xᴴ * h₂ * X).trace).re - ((Xᴴ * h₁ * X).trace).re| ≤ (N : ℝ) * δ_h) ∧
    (∀ {α β : Type} [Nonempty α] [Nonempty β] {I J : ℕ} {u₁ u₂ : ℝ} (subBare : Bool)
      (w R Q_n M_N M_cat : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
      (N δ_h δ_pol : ℝ)
      (ρ_N : α → Fin I → ℝ) (E_x2c1 E_x2c2 E_2e_N : α → ℝ)
      (ρ_cat : β → Fin I → ℝ) (E_cat_x2c1 E_cat_x2c2 E_2e_cat : β → ℝ),
      0 < u₁ → 0 < u₂ →
      (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
      (∀ x i, 0 ≤ ρ_N x i) → (∀ x, ∑ i : Fin I, ρ_N x i = N) →
      (∀ j i, |Q_n j| + N * |C j i| ≤ M_N j) → (∀ j, |Q_n j| ≤ M_N j) →
      (∀ x, |E_x2c2 x - E_x2c1 x| ≤ N * δ_h) →
      (∀ y i, 0 ≤ ρ_cat y i) → (∀ y, ∑ i : Fin I, ρ_cat y i = N - 1) →
      (∀ j i, |Q_n j| + (N - 1) * |C j i| ≤ M_cat j) → (∀ j, |Q_n j| ≤ M_cat j) →
      (∀ y, |E_cat_x2c2 y - E_cat_x2c1 y| ≤ (N - 1) * δ_h) →
      (∀ i : Fin I,
        |u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_N j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      (∀ i : Fin I,
        |u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_cat j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      let E_tot1 := fun x => E_x2c1 x + E_2e_N x + ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_N x)
      let E_tot2 := fun x => E_x2c2 x + E_2e_N x + ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_N x)
      let E_cat1 := fun y => E_cat_x2c1 y + E_2e_cat y + ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_cat y)
      let E_cat2 := fun y => E_cat_x2c2 y + E_2e_cat y + ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_cat y)
      (∀ x, |E_tot2 x - E_tot1 x| ≤ N * (δ_h + δ_pol)) ∧
      (BddBelow (Set.range E_tot1) → BddBelow (Set.range E_tot2) →
        |sInf (Set.range E_tot2) - sInf (Set.range E_tot1)| ≤ N * (δ_h + δ_pol)) ∧
      (∀ x₁ x₂ y₁ y₂,
        (∀ x, E_tot1 x₁ ≤ E_tot1 x) → (∀ x, E_tot2 x₂ ≤ E_tot2 x) →
        (∀ y, E_cat1 y₁ ≤ E_cat1 y) → (∀ y, E_cat2 y₂ ≤ E_cat2 y) →
        |E_tot2 x₂ - E_tot1 x₁| ≤ N * (δ_h + δ_pol) ∧
        |(E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁)| ≤ (2 * N - 1) * (δ_h + δ_pol))) ∧
    (∀ {M N : ℕ} {α β : Type} [Nonempty α] [Nonempty β] {I J : ℕ} {u₁ u₂ : ℝ} (subBare : Bool)
      (h₁ h₂ : Matrix (Fin M) (Fin M) ℂ) (w R Q_n M_N M_cat : Fin J → ℝ)
      (C : Matrix (Fin J) (Fin I) ℝ) (δ_h δ_pol : ℝ)
      (frame_N : α → Matrix (Fin M) (Fin N) ℂ) (ρ_N : α → Fin I → ℝ) (E_2e_N : α → ℝ)
      (frame_cat : β → Matrix (Fin M) (Fin (N - 1)) ℂ) (ρ_cat : β → Fin I → ℝ) (E_2e_cat : β → ℝ),
      1 ≤ N → 0 < u₁ → 0 < u₂ →
      (∀ x, (frame_N x)ᴴ * frame_N x = 1) →
      (∀ y, (frame_cat y)ᴴ * frame_cat y = 1) →
      (∀ v : Fin M → ℂ,
        |(dotProduct (star v) ((h₂ - h₁) *ᵥ v)).re| ≤ δ_h * ∑ a : Fin M, Complex.normSq (v a)) →
      (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
      (∀ x i, 0 ≤ ρ_N x i) → (∀ x, ∑ i : Fin I, ρ_N x i = (N : ℝ)) →
      (∀ j i, |Q_n j| + (N : ℝ) * |C j i| ≤ M_N j) → (∀ j, |Q_n j| ≤ M_N j) →
      (∀ y i, 0 ≤ ρ_cat y i) → (∀ y, ∑ i : Fin I, ρ_cat y i = ((N : ℝ) - 1)) →
      (∀ j i, |Q_n j| + ((N : ℝ) - 1) * |C j i| ≤ M_cat j) → (∀ j, |Q_n j| ≤ M_cat j) →
      (∀ i : Fin I,
        |u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_N j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      (∀ i : Fin I,
        |u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_cat j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      let E_tot1 := fun x => (((frame_N x)ᴴ * h₁ * frame_N x).trace).re + E_2e_N x +
        ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_N x)
      let E_tot2 := fun x => (((frame_N x)ᴴ * h₂ * frame_N x).trace).re + E_2e_N x +
        ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_N x)
      let E_cat1 := fun y => (((frame_cat y)ᴴ * h₁ * frame_cat y).trace).re + E_2e_cat y +
        ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_cat y)
      let E_cat2 := fun y => (((frame_cat y)ᴴ * h₂ * frame_cat y).trace).re + E_2e_cat y +
        ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_cat y)
      (BddBelow (Set.range E_tot1) → BddBelow (Set.range E_tot2) →
        |sInf (Set.range E_tot2) - sInf (Set.range E_tot1)| ≤ (N : ℝ) * (δ_h + δ_pol)) ∧
      (∀ x₁ x₂ y₁ y₂,
        (∀ x, E_tot1 x₁ ≤ E_tot1 x) → (∀ x, E_tot2 x₂ ≤ E_tot2 x) →
        (∀ y, E_cat1 y₁ ≤ E_cat1 y) → (∀ y, E_cat2 y₂ ≤ E_cat2 y) →
        |E_tot2 x₂ - E_tot1 x₁| ≤ (N : ℝ) * (δ_h + δ_pol) ∧
        |(E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁)| ≤ (2 * (N : ℝ) - 1) * (δ_h + δ_pol))) := by
  have hvar : ∀ {α β : Type} [Nonempty α] [Nonempty β] {I J : ℕ} {u₁ u₂ : ℝ} (subBare : Bool)
      (w R Q_n M_N M_cat : Fin J → ℝ) (C : Matrix (Fin J) (Fin I) ℝ)
      (N δ_h δ_pol : ℝ)
      (ρ_N : α → Fin I → ℝ) (E_x2c1 E_x2c2 E_2e_N : α → ℝ)
      (ρ_cat : β → Fin I → ℝ) (E_cat_x2c1 E_cat_x2c2 E_2e_cat : β → ℝ),
      0 < u₁ → 0 < u₂ →
      (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
      (∀ x i, 0 ≤ ρ_N x i) → (∀ x, ∑ i : Fin I, ρ_N x i = N) →
      (∀ j i, |Q_n j| + N * |C j i| ≤ M_N j) → (∀ j, |Q_n j| ≤ M_N j) →
      (∀ x, |E_x2c2 x - E_x2c1 x| ≤ N * δ_h) →
      (∀ y i, 0 ≤ ρ_cat y i) → (∀ y, ∑ i : Fin I, ρ_cat y i = N - 1) →
      (∀ j i, |Q_n j| + (N - 1) * |C j i| ≤ M_cat j) → (∀ j, |Q_n j| ≤ M_cat j) →
      (∀ y, |E_cat_x2c2 y - E_cat_x2c1 y| ≤ (N - 1) * δ_h) →
      (∀ i : Fin I,
        |u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_N j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      (∀ i : Fin I,
        |u₁⁻¹ - u₂⁻¹| / (8 * Real.pi * K_vac r * ksGamma r) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_cat j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      let E_tot1 := fun x => E_x2c1 x + E_2e_N x + ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_N x)
      let E_tot2 := fun x => E_x2c2 x + E_2e_N x + ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_N x)
      let E_cat1 := fun y => E_cat_x2c1 y + E_2e_cat y + ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_cat y)
      let E_cat2 := fun y => E_cat_x2c2 y + E_2e_cat y + ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_cat y)
      (∀ x, |E_tot2 x - E_tot1 x| ≤ N * (δ_h + δ_pol)) ∧
      (BddBelow (Set.range E_tot1) → BddBelow (Set.range E_tot2) →
        |sInf (Set.range E_tot2) - sInf (Set.range E_tot1)| ≤ N * (δ_h + δ_pol)) ∧
      (∀ x₁ x₂ y₁ y₂,
        (∀ x, E_tot1 x₁ ≤ E_tot1 x) → (∀ x, E_tot2 x₂ ≤ E_tot2 x) →
        (∀ y, E_cat1 y₁ ≤ E_cat1 y) → (∀ y, E_cat2 y₂ ≤ E_cat2 y) →
        |E_tot2 x₂ - E_tot1 x₁| ≤ N * (δ_h + δ_pol) ∧
        |(E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁)| ≤ (2 * N - 1) * (δ_h + δ_pol)) := by
    intro α β _ _ I J u₁ u₂ subBare w R Q_n M_N M_cat C N δ_h δ_pol
      ρ_N E_x2c1 E_x2c2 E_2e_N ρ_cat E_cat_x2c1 E_cat_x2c2 E_2e_cat
      hu₁ hu₂ hw hR hρN hρNsum hMN hMN0 hX2CN hρcat hρcatsum hMcat hMcat0 hX2Ccat hδN hδcat
      E_tot1 E_tot2 E_cat1 E_cat2
    have hN_unif : ∀ x : α, |E_tot2 x - E_tot1 x| ≤ N * (δ_h + δ_pol) := by
      intro x
      have hpol := ksFiniteMeshPolEnergy_u_bound hr hu₁ hu₂ subBare w R Q_n M_N C (ρ_N x) N δ_pol
        hw hR (hρN x) (hρNsum x) hMN hMN0 hδN
      have hdiff : E_tot2 x - E_tot1 x = (E_x2c2 x - E_x2c1 x) +
          (ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_N x) -
           ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_N x)) := by
        dsimp [E_tot1, E_tot2]; ring
      rw [hdiff]
      calc |(E_x2c2 x - E_x2c1 x) +
              (ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_N x) -
               ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_N x))|
          ≤ |E_x2c2 x - E_x2c1 x| +
            |ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_N x) -
             ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_N x)| := abs_add_le _ _
        _ ≤ N * δ_h + N * δ_pol := add_le_add (hX2CN x) hpol
        _ = N * (δ_h + δ_pol) := by ring
    have hcat_unif : ∀ y : β, |E_cat2 y - E_cat1 y| ≤ (N - 1) * (δ_h + δ_pol) := by
      intro y
      have hpol := ksFiniteMeshPolEnergy_u_bound hr hu₁ hu₂ subBare w R Q_n M_cat C (ρ_cat y) (N - 1)
        δ_pol hw hR (hρcat y) (hρcatsum y) hMcat hMcat0 hδcat
      have hdiff : E_cat2 y - E_cat1 y = (E_cat_x2c2 y - E_cat_x2c1 y) +
          (ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_cat y) -
           ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_cat y)) := by
        dsimp [E_cat1, E_cat2]; ring
      rw [hdiff]
      calc |(E_cat_x2c2 y - E_cat_x2c1 y) +
              (ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_cat y) -
               ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_cat y))|
          ≤ |E_cat_x2c2 y - E_cat_x2c1 y| +
            |ksFiniteMeshPolEnergy r u₂ subBare w R Q_n C (ρ_cat y) -
             ksFiniteMeshPolEnergy r u₁ subBare w R Q_n C (ρ_cat y)| := abs_add_le _ _
        _ ≤ (N - 1) * δ_h + (N - 1) * δ_pol := add_le_add (hX2Ccat y) hpol
        _ = (N - 1) * (δ_h + δ_pol) := by ring
    refine ⟨hN_unif,
      fun hb1 hb2 => abs_sInf_range_sub_le E_tot1 E_tot2 (N * (δ_h + δ_pol)) hb1 hb2 hN_unif, ?_⟩
    intro x₁ x₂ y₁ y₂ hx₁ hx₂ hy₁ hy₂
    have hminN : |E_tot2 x₂ - E_tot1 x₁| ≤ N * (δ_h + δ_pol) := by
      have h1 : E_tot2 x₂ - E_tot1 x₁ ≤ E_tot2 x₁ - E_tot1 x₁ := by linarith [hx₂ x₁]
      have h2 : E_tot1 x₁ - E_tot2 x₂ ≤ E_tot1 x₂ - E_tot2 x₂ := by linarith [hx₁ x₂]
      have hb1 := (abs_le.mp (hN_unif x₁)).2
      have hb2 := (abs_le.mp (hN_unif x₂)).1
      exact abs_le.mpr ⟨by linarith, by linarith⟩
    have hminCat : |E_cat2 y₂ - E_cat1 y₁| ≤ (N - 1) * (δ_h + δ_pol) := by
      have h1 : E_cat2 y₂ - E_cat1 y₁ ≤ E_cat2 y₁ - E_cat1 y₁ := by linarith [hy₂ y₁]
      have h2 : E_cat1 y₁ - E_cat2 y₂ ≤ E_cat1 y₂ - E_cat2 y₂ := by linarith [hy₁ y₂]
      have hb1 := (abs_le.mp (hcat_unif y₁)).2
      have hb2 := (abs_le.mp (hcat_unif y₂)).1
      exact abs_le.mpr ⟨by linarith, by linarith⟩
    refine ⟨hminN, ?_⟩
    have hre : (E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁) =
        (E_cat2 y₂ - E_cat1 y₁) - (E_tot2 x₂ - E_tot1 x₁) := by ring
    rw [hre]
    calc |(E_cat2 y₂ - E_cat1 y₁) - (E_tot2 x₂ - E_tot1 x₁)|
        ≤ |E_cat2 y₂ - E_cat1 y₁| + |E_tot2 x₂ - E_tot1 x₁| := abs_sub _ _
      _ ≤ (N - 1) * (δ_h + δ_pol) + N * (δ_h + δ_pol) := add_le_add hminCat hminN
      _ = (2 * N - 1) * (δ_h + δ_pol) := by ring
  refine ⟨⟨(ksGamma_bounds hr).1, (ksGamma_bounds hr).2,
      fun K hK => phiPlusSlopeDeriv_ge_gamma_inv_sq hr hK,
      fun s₁ s₂ hs₁ h12 => ksFrac_sharper_lipschitz hr hs₁ h12⟩,
    ⟨fun u₁ u₂ D hu₁ hu₂ => E_ks_field_pairwise_u_bound hr hu₁ hu₂,
     fun u Z R hu hZ hR => ksSofteningPot_integrable_and_bounds hr hu hZ hR,
     fun u₁ u₂ Z R hu₁ hu12 hZ hR => ksSofteningPot_pairwise_diff_bounds hr hu₁ hu12 hZ hR⟩,
    fun h₁ h₂ X δ_h hX hop => stiefel_one_electron_trace_perturbation h₁ h₂ X δ_h hX hop,
    hvar, ?_⟩
  intro M N α β _ _ I J u₁ u₂ subBare h₁ h₂ w R Q_n M_N M_cat C δ_h δ_pol
    frame_N ρ_N E_2e_N frame_cat ρ_cat E_2e_cat hN1 hu₁ hu₂ hfrN hfrCat hop hw hR
    hρN hρNsum hMN hMN0 hρcat hρcatsum hMcat hMcat0 hδN hδcat
  have htrN : ∀ x : α,
      |(((frame_N x)ᴴ * h₂ * frame_N x).trace).re - (((frame_N x)ᴴ * h₁ * frame_N x).trace).re| ≤
        (N : ℝ) * δ_h :=
    fun x => stiefel_one_electron_trace_perturbation h₁ h₂ (frame_N x) δ_h (hfrN x) hop
  have htrCat : ∀ y : β,
      |(((frame_cat y)ᴴ * h₂ * frame_cat y).trace).re -
          (((frame_cat y)ᴴ * h₁ * frame_cat y).trace).re| ≤
        ((N : ℝ) - 1) * δ_h := by
    intro y
    have h := stiefel_one_electron_trace_perturbation h₁ h₂ (frame_cat y) δ_h (hfrCat y) hop
    rwa [Nat.cast_sub hN1, Nat.cast_one] at h
  have hres := hvar subBare w R Q_n M_N M_cat C (N : ℝ) δ_h δ_pol
    ρ_N (fun x => (((frame_N x)ᴴ * h₁ * frame_N x).trace).re)
    (fun x => (((frame_N x)ᴴ * h₂ * frame_N x).trace).re) E_2e_N
    ρ_cat (fun y => (((frame_cat y)ᴴ * h₁ * frame_cat y).trace).re)
    (fun y => (((frame_cat y)ᴴ * h₂ * frame_cat y).trace).re) E_2e_cat
    hu₁ hu₂ hw hR hρN hρNsum hMN hMN0 htrN hρcat hρcatsum hMcat hMcat0 htrCat hδN hδcat
  exact ⟨hres.2.1, hres.2.2⟩

end SharperKSLipschitzAndFiniteMeshPlateau

/-! ##########################################################################################
    PART 3 — BUCKINGHAM-Π SCALE INVARIANCE OF `u_*^{au}` & DIMENSIONLESS `IE_Z / IE_H` +
    DIMENSIONAL-ANCHOR NO-GO THEOREM
    ########################################################################################## -/

section BuckinghamPiAndDimensionalAnchorNoGo

/-- Dimensionless atomic-unit KS vacuum energy density constructed from an external constitutive
coefficient `C_QCD` (note: setting `C_QCD = 1` is an explicit constitutive hypothesis, not a
derived theorem), dimensionless mass ratio `Λ_QCD / m_e`, and electromagnetic coupling `α`:
`uStarAU C_QCD Lam_QCD m_phys alpha = C_QCD * (Lam_QCD / m_phys)⁴ / alpha⁵`. -/
def uStarAU (C_QCD Lam_QCD m_phys alpha : ℝ) : ℝ :=
  C_QCD * (Lam_QCD / m_phys) ^ 4 / alpha ^ 5

/-- Hartree energy scale `E_h = m_e c_phys² α² = m_phys * α²`. -/
def hartreeEnergyUnit (m_phys alpha : ℝ) : ℝ :=
  m_phys * alpha ^ 2

/-- Dimensional atomic energy reconstructed from `(m_phys, alpha, C_QCD, Lam_QCD)` and a
dimensionless atomic-unit energy functional `E_dimless alpha u_*^{au}`. -/
def atomicEnergySI (m_phys alpha C_QCD Lam_QCD : ℝ) (E_dimless : ℝ → ℝ → ℝ) : ℝ :=
  hartreeEnergyUnit m_phys alpha * E_dimless alpha (uStarAU C_QCD Lam_QCD m_phys alpha)

/-- **HEADLINE PART 3 (`.mathematics`) — BUCKINGHAM-Π SCALE INVARIANCE OF `u_*^{au}` &
DIMENSIONLESS `IE_Z / IE_H` + DIMENSIONAL-ANCHOR NO-GO THEOREM:**
1. Exact scale invariance of `uStarAU` under simultaneous positive energy rescaling
   `(m_phys, Lam_QCD) ↦ (λ m_phys, λ Lam_QCD)` (`λ > 0`);
2. Direct link to Module 97's relativistic Dirac `1s` unit-scaling law at `α = 1 / c`;
3. Exact homogeneous `λ`-scaling of `atomicEnergySI` and exact scale invariance of dimensionless
   ionization ratios `IE_Z / IE_H` whenever the denominator is nonzero;
4. **Dimensional-Anchor No-Go Theorem:** within the positive rescaling family, no function `F`
   of any scale-invariant dimensionless observable map `O` can recover any nonzero SI atomic
   energy `hartreeEnergyUnit m_phys alpha * e₀` (one external dimensional anchor — or a future
   scale-breaking mechanism — is mathematically required for absolute SI units). -/
theorem buckingham_pi_uStar_invariance_and_dimensional_anchor_nogo_law :
    (∀ {C_QCD Lam_QCD m_phys alpha lam : ℝ}, 0 < lam → m_phys ≠ 0 →
      uStarAU C_QCD (lam * Lam_QCD) (lam * m_phys) alpha =
        uStarAU C_QCD Lam_QCD m_phys alpha) ∧
    (∀ {Z c m_phys lam_C : ℝ}, 0 < Z → Z < c → 0 < m_phys → 0 < lam_C →
      hartreeEnergyUnit m_phys (1 / c) = m_phys / c ^ 2 ∧
      m_phys * dirac1sRestFrac Z c = hartreeEnergyUnit m_phys (1 / c) * dirac1sHartree Z c) ∧
    (∀ {m_phys alpha C_QCD Lam_QCD lam : ℝ} (E_dimless IE_Z IE_H : ℝ → ℝ → ℝ),
      0 < lam → 0 < m_phys → 0 < alpha →
      atomicEnergySI (lam * m_phys) alpha C_QCD (lam * Lam_QCD) E_dimless =
        lam * atomicEnergySI m_phys alpha C_QCD Lam_QCD E_dimless ∧
      (IE_H alpha (uStarAU C_QCD Lam_QCD m_phys alpha) ≠ 0 →
        atomicEnergySI (lam * m_phys) alpha C_QCD (lam * Lam_QCD) IE_Z /
          atomicEnergySI (lam * m_phys) alpha C_QCD (lam * Lam_QCD) IE_H =
        IE_Z alpha (uStarAU C_QCD Lam_QCD m_phys alpha) /
          IE_H alpha (uStarAU C_QCD Lam_QCD m_phys alpha))) ∧
    (∀ {β : Type} (O : ℝ → ℝ → ℝ → ℝ → β)
      (m_phys Lam_QCD alpha C_QCD e₀ : ℝ),
      0 < m_phys → 0 < alpha → e₀ ≠ 0 →
      (∀ lam : ℝ, 0 < lam →
        O (lam * m_phys) (lam * Lam_QCD) alpha C_QCD = O m_phys Lam_QCD alpha C_QCD) →
      ¬ ∃ F : β → ℝ, ∀ lam : ℝ, 0 < lam →
        F (O (lam * m_phys) (lam * Lam_QCD) alpha C_QCD) =
          hartreeEnergyUnit (lam * m_phys) alpha * e₀) := by
  have hu_inv : ∀ {C_QCD Lam_QCD m_phys alpha lam : ℝ}, 0 < lam → m_phys ≠ 0 →
      uStarAU C_QCD (lam * Lam_QCD) (lam * m_phys) alpha =
        uStarAU C_QCD Lam_QCD m_phys alpha := by
    intro C_QCD Lam_QCD m_phys alpha lam hlam hm
    unfold uStarAU
    rw [mul_div_mul_left Lam_QCD m_phys hlam.ne']
  refine ⟨hu_inv, ?_, ?_, ?_⟩
  · intro Z c m_phys lam_C hZ hZc hm hlamC
    have hmod97 := relativistic_dirac1s_alpha_band_and_unit_scaling_law.2.2 hZ hZc hm hlamC
    have hunit : hartreeEnergyUnit m_phys (1 / c) = m_phys / c ^ 2 := by
      unfold hartreeEnergyUnit; ring
    refine ⟨hunit, ?_⟩
    rw [hunit]
    exact hmod97.1
  · intro m_phys alpha C_QCD Lam_QCD lam E_dimless IE_Z IE_H hlam hm halpha
    have hscale : ∀ G : ℝ → ℝ → ℝ,
        atomicEnergySI (lam * m_phys) alpha C_QCD (lam * Lam_QCD) G =
          lam * atomicEnergySI m_phys alpha C_QCD Lam_QCD G := by
      intro G
      unfold atomicEnergySI hartreeEnergyUnit
      rw [hu_inv hlam hm.ne']; ring
    refine ⟨hscale E_dimless, fun hHne => ?_⟩
    rw [hscale IE_Z, hscale IE_H, mul_div_mul_left _ _ hlam.ne']
    unfold atomicEnergySI
    have hEh_pos : 0 < hartreeEnergyUnit m_phys alpha := by
      unfold hartreeEnergyUnit; positivity
    exact mul_div_mul_left _ _ hEh_pos.ne'
  · intro β O m_phys Lam_QCD alpha C_QCD e₀ hm halpha he₀ hOinv
    rintro ⟨F, hF⟩
    have h1 := hF 1 zero_lt_one
    have h2 := hF 2 (by norm_num)
    rw [hOinv 1 zero_lt_one] at h1
    rw [hOinv 2 (by norm_num)] at h2
    have heq : hartreeEnergyUnit (1 * m_phys) alpha * e₀ =
        hartreeEnergyUnit (2 * m_phys) alpha * e₀ := h1.symm.trans h2
    unfold hartreeEnergyUnit at heq
    have hbase_ne : m_phys * alpha ^ 2 * e₀ ≠ 0 :=
      mul_ne_zero (mul_pos hm (sq_pos_of_pos halpha)).ne' he₀
    have hzero : m_phys * alpha ^ 2 * e₀ = 0 := by linarith
    exact hbase_ne hzero

end BuckinghamPiAndDimensionalAnchorNoGo

/-! ##########################################################################################
    PART 4 — EXACT COMPLEX GRASSMANN HESSIAN CURVATURE FORMULA, `U(N)` GAUGE COVARIANCE,
    INEXACT NEWTON DESCENT & STEIHAUG–TOINT NEGATIVE-CURVATURE TRUST-REGION BOUNDARY LEMMA
    ########################################################################################## -/

section ComplexGrassmannHessianAndNewton

/-- Exact complex Grassmann Hessian operator acting on a horizontal tangent `D` (`Xᴴ * D = 0`)
for a smooth Euclidean gradient map `Y(X)` with directional derivative `DY_D`:
`grassmannHess X YX DY_D D = (1 - X Xᴴ) DY_D - D (Xᴴ YX)`. -/
def grassmannHess {M N : ℕ} (X YX DY_D D : Matrix (Fin M) (Fin N) ℂ) :
    Matrix (Fin M) (Fin N) ℂ :=
  (1 - stiefelProj X) * DY_D - D * (Xᴴ * YX)

/-- Quadratic trust-region model `m(p) = ⟨G, p⟩_F + (1/2) ⟨p, H p⟩_F` in the real Frobenius inner
product (Module 95 `realFrob`). -/
def grassmannQuadModel {M N : ℕ} (G p H_p : Matrix (Fin M) (Fin N) ℂ) : ℝ :=
  realFrob G p + (1 / 2 : ℝ) * realFrob p H_p

lemma realFrob_smul_left {M N : ℕ} (t : ℝ) (A B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob ((t : ℂ) • A) B = t * realFrob A B := by
  unfold realFrob
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  simp only [Matrix.smul_apply, smul_eq_mul, star_mul', Complex.star_def, Complex.conj_ofReal,
    mul_assoc, Complex.re_ofReal_mul]

lemma realFrob_smul_right {M N : ℕ} (t : ℝ) (A B : Matrix (Fin M) (Fin N) ℂ) :
    realFrob A ((t : ℂ) • B) = t * realFrob A B := by
  rw [realFrob_comm, realFrob_smul_left, realFrob_comm]

lemma frobNormSq_add_smul {M N : ℕ} (t : ℝ) (A B : Matrix (Fin M) (Fin N) ℂ) :
    frobNormSq (A + (t : ℂ) • B) =
      frobNormSq A + 2 * t * realFrob A B + t ^ 2 * frobNormSq B := by
  unfold frobNormSq
  rw [realFrob_add_left, realFrob_add_right, realFrob_add_right,
    realFrob_smul_left, realFrob_smul_right, realFrob_smul_left, realFrob_smul_right,
    realFrob_comm B A]
  ring

/-- Cauchy–Schwarz inequality for the real Frobenius inner product `realFrob`. -/
theorem realFrob_cauchy_schwarz {M N : ℕ} (A B : Matrix (Fin M) (Fin N) ℂ) :
    |realFrob A B| ≤ Real.sqrt (frobNormSq A) * Real.sqrt (frobNormSq B) := by
  have hA : 0 ≤ frobNormSq A := frobNormSq_nonneg A
  have hB : 0 ≤ frobNormSq B := frobNormSq_nonneg B
  have hsq : (realFrob A B) ^ 2 ≤ frobNormSq A * frobNormSq B := by
    rcases hB.eq_or_lt with hB0 | hBpos
    · have hBzero : B = 0 := (frobNormSq_eq_zero_iff B).mp hB0.symm
      subst hBzero
      simp [realFrob, frobNormSq]
    · have hquad := frobNormSq_nonneg (A + ((-(realFrob A B / frobNormSq B) : ℝ) : ℂ) • B)
      rw [frobNormSq_add_smul] at hquad
      have hsimp : frobNormSq A + 2 * (-(realFrob A B / frobNormSq B)) * realFrob A B +
          (-(realFrob A B / frobNormSq B)) ^ 2 * frobNormSq B =
          (frobNormSq A * frobNormSq B - (realFrob A B) ^ 2) / frobNormSq B := by
        field_simp [hBpos.ne']; ring
      rw [hsimp] at hquad
      have := (div_nonneg_iff.mp hquad).resolve_right (fun h => by linarith [h.2])
      linarith [this.1]
  have hsqrt : |realFrob A B| = Real.sqrt ((realFrob A B) ^ 2) := (Real.sqrt_sq_eq_abs _).symm
  rw [hsqrt, ← Real.sqrt_mul hA]
  exact Real.sqrt_le_sqrt hsq

/-- Exact horizontal tangency of `grassmannHess`: `Xᴴ * grassmannHess X YX DY_D D = 0`. -/
theorem grassmannHess_horizontal {M N : ℕ} {X D : Matrix (Fin M) (Fin N) ℂ}
    (hX : Xᴴ * X = 1) (hD : Xᴴ * D = 0) (YX DY_D : Matrix (Fin M) (Fin N) ℂ) :
    Xᴴ * grassmannHess X YX DY_D D = 0 := by
  unfold grassmannHess stiefelProj
  have hkill : Xᴴ * (1 - X * Xᴴ) = 0 := by
    rw [Matrix.mul_sub, Matrix.mul_one, ← Matrix.mul_assoc, hX, Matrix.one_mul, sub_self]
  rw [Matrix.mul_sub, ← Matrix.mul_assoc, hkill, Matrix.zero_mul, ← Matrix.mul_assoc, hD,
    Matrix.zero_mul, sub_self]

/-- Exact right-`U(N)` gauge covariance of `grassmannHess`. -/
theorem grassmannHess_unitary_covariant {M N : ℕ}
    (X YX DY_D D : Matrix (Fin M) (Fin N) ℂ) (Q : Matrix (Fin N) (Fin N) ℂ)
    (hQ : Q * Qᴴ = 1) :
    grassmannHess (X * Q) (YX * Q) (DY_D * Q) (D * Q) =
      grassmannHess X YX DY_D D * Q := by
  unfold grassmannHess
  rw [stiefelProj_unitary_invariant X Q hQ, Matrix.conjTranspose_mul,
    Matrix.sub_mul ((1 - stiefelProj X) * DY_D) (D * (Xᴴ * YX)) Q]
  congr 1
  · exact (Matrix.mul_assoc (1 - stiefelProj X) DY_D Q).symm
  · calc D * Q * (Qᴴ * Xᴴ * (YX * Q))
        = D * (Q * Qᴴ) * (Xᴴ * YX * Q) := by simp only [Matrix.mul_assoc]
      _ = D * (1 : Matrix (Fin N) (Fin N) ℂ) * (Xᴴ * YX * Q) := by rw [hQ]
      _ = D * (Xᴴ * YX) * Q := by rw [Matrix.mul_one]; simp only [Matrix.mul_assoc]

private lemma hasDerivAt_conj_complex {f : ℝ → ℂ} {f' : ℂ} {t₀ : ℝ} (hf : HasDerivAt f f' t₀) :
    HasDerivAt (fun t => star (f t)) (star f') t₀ := by
  have hL := Complex.conjCLE.hasFDerivAt (x := f t₀)
  simpa [Function.comp_def, Complex.conjCLE_apply, Complex.star_def] using hL.comp_hasDerivAt t₀ hf

private lemma hasDerivAt_matrix_mul_entry {M K N : ℕ}
    (A : ℝ → Matrix (Fin M) (Fin K) ℂ) (B : ℝ → Matrix (Fin K) (Fin N) ℂ)
    (dA : Matrix (Fin M) (Fin K) ℂ) (dB : Matrix (Fin K) (Fin N) ℂ) {t₀ : ℝ}
    (hA : ∀ i k, HasDerivAt (fun t => A t i k) (dA i k) t₀)
    (hB : ∀ k j, HasDerivAt (fun t => B t k j) (dB k j) t₀) (i : Fin M) (j : Fin N) :
    HasDerivAt (fun t => (A t * B t) i j) ((dA * B t₀ + A t₀ * dB) i j) t₀ := by
  have hsum : HasDerivAt (fun t => ∑ k : Fin K, A t i k * B t k j)
      (∑ k : Fin K, (dA i k * B t₀ k j + A t₀ i k * dB k j)) t₀ :=
    HasDerivAt.fun_sum fun k _ => (hA i k).mul (hB k j)
  simpa only [Matrix.mul_apply, Matrix.add_apply, Finset.sum_add_distrib] using hsum

/-- **Exact `HasDerivAt` Riemannian Connection Derivation of `grassmannHess`:**
for smooth curves `X_t`, `Y_t` with `X_t 0 = X`, `X_t'(0) = D`, `Y_t 0 = YX`, `Y_t'(0) = DY_D`,
the ambient derivative of the Grassmann gradient `G_t(t) = (1 - X_t(t) X_t(t)ᴴ) Y_t(t)` at `0` is
`dG₀ = (1 - X Xᴴ) DY_D - D (Xᴴ YX) - X (Dᴴ YX)`, and its horizontal projection `(1 - X Xᴴ) dG₀`
equals `grassmannHess X YX DY_D D = (1 - X Xᴴ) DY_D - D (Xᴴ YX)` identically (proving the
Grassmann curvature term `-D (Xᴴ YX)` is unavoidable!). -/
theorem grassmannGrad_hasDerivAt_and_projection {M N : ℕ}
    (X_t Y_t : ℝ → Matrix (Fin M) (Fin N) ℂ) (X YX DY_D D : Matrix (Fin M) (Fin N) ℂ)
    (hX0 : X_t 0 = X) (hY0 : Y_t 0 = YX) (hX : Xᴴ * X = 1) (hD : Xᴴ * D = 0)
    (hdX : ∀ i j, HasDerivAt (fun t => X_t t i j) (D i j) 0)
    (hdY : ∀ i j, HasDerivAt (fun t => Y_t t i j) (DY_D i j) 0) :
    let dG₀ : Matrix (Fin M) (Fin N) ℂ :=
      (1 - stiefelProj X) * DY_D - D * (Xᴴ * YX) - X * (Dᴴ * YX)
    (∀ i j, HasDerivAt (fun t => horizGrad (X_t t) (Y_t t) i j) (dG₀ i j) 0) ∧
    (1 - stiefelProj X) * dG₀ = grassmannHess X YX DY_D D := by
  intro dG₀
  have hdXc : ∀ j i, HasDerivAt (fun t => (X_t t)ᴴ j i) (Dᴴ j i) 0 := fun j i => by
    simpa [Matrix.conjTranspose_apply] using hasDerivAt_conj_complex (hdX i j)
  have hdP : ∀ i k, HasDerivAt (fun t => (stiefelProj (X_t t)) i k)
      ((D * Xᴴ + X * Dᴴ) i k) 0 := by
    intro i k
    have h := hasDerivAt_matrix_mul_entry X_t (fun t => (X_t t)ᴴ) D Dᴴ hdX hdXc i k
    simpa [stiefelProj, hX0] using h
  have hd1P : ∀ i k, HasDerivAt (fun t => ((1 : Matrix (Fin M) (Fin M) ℂ) - stiefelProj (X_t t)) i k)
      ((-(D * Xᴴ + X * Dᴴ)) i k) 0 := by
    intro i k
    have h := (hasDerivAt_const (0 : ℝ) ((1 : Matrix (Fin M) (Fin M) ℂ) i k)).sub (hdP i k)
    convert h using 1
    simp
  refine ⟨?_, ?_⟩
  · intro i j
    have h := hasDerivAt_matrix_mul_entry
      (fun t => (1 : Matrix (Fin M) (Fin M) ℂ) - stiefelProj (X_t t)) Y_t
      (-(D * Xᴴ + X * Dᴴ)) DY_D hd1P hdY i j
    have heq_mat : (-(D * Xᴴ + X * Dᴴ)) * Y_t 0 + (1 - stiefelProj (X_t 0)) * DY_D = dG₀ := by
      simp only [hX0, hY0, dG₀]
      rw [Matrix.neg_mul, Matrix.add_mul, Matrix.mul_assoc, Matrix.mul_assoc]
      abel
    rw [heq_mat] at h
    exact h
  · have hP_idem : (1 - stiefelProj X) * (1 - stiefelProj X) = 1 - stiefelProj X := by
      have hPP : stiefelProj X * stiefelProj X = stiefelProj X := by
        unfold stiefelProj
        rw [Matrix.mul_assoc, ← Matrix.mul_assoc Xᴴ, hX, Matrix.one_mul]
      rw [Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub, Matrix.one_mul, Matrix.mul_one,
        Matrix.one_mul, hPP]
      abel
    have hkillX : (1 - stiefelProj X) * X = 0 := by
      unfold stiefelProj
      rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_assoc, hX, Matrix.mul_one, sub_self]
    have hfixD : (1 - stiefelProj X) * D = D := by
      unfold stiefelProj
      rw [Matrix.sub_mul, Matrix.one_mul, Matrix.mul_assoc, hD, Matrix.mul_zero, sub_zero]
    dsimp [dG₀]
    unfold grassmannHess
    rw [Matrix.mul_sub, Matrix.mul_sub,
      ← Matrix.mul_assoc (1 - stiefelProj X) (1 - stiefelProj X) DY_D, hP_idem,
      ← Matrix.mul_assoc (1 - stiefelProj X) D (Xᴴ * YX), hfixD,
      ← Matrix.mul_assoc (1 - stiefelProj X) X (Dᴴ * YX), hkillX, Matrix.zero_mul, sub_zero]

/-- **Inexact Newton Descent Theorem:**
if `H_p = -G + r`, `m * ‖p‖² ≤ ⟨p, H_p⟩`, and `‖r‖² ≤ (θ m)² ‖p‖²` with `m > 0, 0 ≤ θ < 1`, then
`⟨G, p⟩ ≤ -(1 - θ) m ‖p‖²` (strictly `< 0` whenever `p ≠ 0`). -/
theorem inexact_newton_descent {M N : ℕ}
    (G p H_p r : Matrix (Fin M) (Fin N) ℂ) {m θ : ℝ}
    (hm : 0 < m) (hθ0 : 0 ≤ θ) (hθ1 : θ < 1)
    (heq : H_p = -G + r)
    (hcurv : m * frobNormSq p ≤ realFrob p H_p)
    (hres : frobNormSq r ≤ (θ * m) ^ 2 * frobNormSq p) :
    realFrob G p ≤ -((1 - θ) * m) * frobNormSq p ∧
    (p ≠ 0 → realFrob G p < 0) := by
  have hG_eq : G = -H_p + r := by rw [heq]; abel
  have hGp : realFrob G p = -realFrob p H_p + realFrob r p := by
    rw [hG_eq, realFrob_add_left, realFrob_comm (-H_p) p, realFrob_neg_right, realFrob_comm]
  have hcs := realFrob_cauchy_schwarz r p
  have hsqrt_r : Real.sqrt (frobNormSq r) ≤ θ * m * Real.sqrt (frobNormSq p) := by
    calc Real.sqrt (frobNormSq r)
        ≤ Real.sqrt ((θ * m) ^ 2 * frobNormSq p) := Real.sqrt_le_sqrt hres
      _ = Real.sqrt ((θ * m) ^ 2) * Real.sqrt (frobNormSq p) := Real.sqrt_mul (sq_nonneg _) _
      _ = θ * m * Real.sqrt (frobNormSq p) := by rw [Real.sqrt_sq (by positivity)]
  have hrp : realFrob r p ≤ θ * m * frobNormSq p := by
    calc realFrob r p ≤ |realFrob r p| := le_abs_self _
      _ ≤ Real.sqrt (frobNormSq r) * Real.sqrt (frobNormSq p) := hcs
      _ ≤ (θ * m * Real.sqrt (frobNormSq p)) * Real.sqrt (frobNormSq p) :=
          mul_le_mul_of_nonneg_right hsqrt_r (Real.sqrt_nonneg _)
      _ = θ * m * (Real.sqrt (frobNormSq p) * Real.sqrt (frobNormSq p)) := by ring
      _ = θ * m * frobNormSq p := by rw [Real.mul_self_sqrt (frobNormSq_nonneg p)]
  have hbound : realFrob G p ≤ -((1 - θ) * m) * frobNormSq p := by linarith
  refine ⟨hbound, fun hpne => ?_⟩
  have hp_pos : 0 < frobNormSq p :=
    lt_of_le_of_ne (frobNormSq_nonneg p) (Ne.symm (mt (frobNormSq_eq_zero_iff p).mp hpne))
  have hcoeff : 0 < (1 - θ) * m := by nlinarith
  nlinarith

/-- **Steihaug–Toint Negative-Curvature Trust-Region Boundary Lemma:**
from an interior iterate `‖p_k‖² < Δ²` (`Δ > 0`) along a nonzero direction `d ≠ 0` with
nonpositive curvature `⟨d, H_d⟩ ≤ 0` and descent `⟨G + H_{p_k}, d⟩ ≤ 0` (and symmetric cross-term
`⟨p_k, H_d⟩ = ⟨d, H_{p_k}⟩`), there is a unique positive boundary step `τ_* > 0` satisfying
`‖p_k + τ_* d‖² = Δ²`, and `τ_*` globally minimizes the quadratic model `q(τ)` over `[0, τ_*]`
with `q(τ_*) < q(0)` whenever either `⟨G + H_{p_k}, d⟩ < 0` or `⟨d, H_d⟩ < 0`. -/
theorem steihaug_negative_curvature_trust_region_boundary {M N : ℕ}
    (G p_k d H_pk H_d : Matrix (Fin M) (Fin N) ℂ) {Δ : ℝ}
    (_hΔ : 0 < Δ) (hin : frobNormSq p_k < Δ ^ 2) (hd : d ≠ 0)
    (hsym : realFrob p_k H_d = realFrob d H_pk)
    (hcurv : realFrob d H_d ≤ 0)
    (hdesc : realFrob (G + H_pk) d ≤ 0) :
    ∃! τ_star : ℝ, 0 < τ_star ∧
      frobNormSq (p_k + (τ_star : ℂ) • d) = Δ ^ 2 ∧
      (∀ τ : ℝ, 0 ≤ τ → τ ≤ τ_star →
        grassmannQuadModel G (p_k + (τ_star : ℂ) • d) (H_pk + (τ_star : ℂ) • H_d) ≤
          grassmannQuadModel G (p_k + (τ : ℂ) • d) (H_pk + (τ : ℂ) • H_d) ∧
        grassmannQuadModel G (p_k + (τ : ℂ) • d) (H_pk + (τ : ℂ) • H_d) ≤
          grassmannQuadModel G p_k H_pk) ∧
      ((realFrob (G + H_pk) d < 0 ∨ realFrob d H_d < 0) →
        grassmannQuadModel G (p_k + (τ_star : ℂ) • d) (H_pk + (τ_star : ℂ) • H_d) <
          grassmannQuadModel G p_k H_pk) := by
  have hd_pos : 0 < frobNormSq d :=
    lt_of_le_of_ne (frobNormSq_nonneg d) (Ne.symm (mt (frobNormSq_eq_zero_iff d).mp hd))
  set a := frobNormSq d
  set b := realFrob p_k d
  set disc := b ^ 2 + a * (Δ ^ 2 - frobNormSq p_k)
  have hdisc_pos : 0 < disc := by
    have : 0 < a * (Δ ^ 2 - frobNormSq p_k) := mul_pos hd_pos (by linarith)
    nlinarith [sq_nonneg b]
  set τ₀ := (-b + Real.sqrt disc) / a
  have hsqrt_gt : |b| < Real.sqrt disc := by
    rw [← Real.sqrt_sq_eq_abs b]
    exact Real.sqrt_lt_sqrt (sq_nonneg b) (by nlinarith [mul_pos hd_pos (by linarith : 0 < Δ ^ 2 - frobNormSq p_k)])
  have hτ₀_pos : 0 < τ₀ := by
    have hnum : 0 < -b + Real.sqrt disc := by linarith [le_abs_self b, hsqrt_gt]
    exact div_pos hnum hd_pos
  have hbdry : frobNormSq (p_k + (τ₀ : ℂ) • d) = Δ ^ 2 := by
    rw [frobNormSq_add_smul]
    have hsq : Real.sqrt disc ^ 2 = disc := Real.sq_sqrt hdisc_pos.le
    have ha_ne : a ≠ 0 := hd_pos.ne'
    change frobNormSq p_k + 2 * τ₀ * b + τ₀ ^ 2 * a = Δ ^ 2
    dsimp [τ₀]
    field_simp [ha_ne]
    nlinarith [hsq]
  have hq_exp : ∀ τ : ℝ,
      grassmannQuadModel G (p_k + (τ : ℂ) • d) (H_pk + (τ : ℂ) • H_d) =
        grassmannQuadModel G p_k H_pk +
          τ * realFrob (G + H_pk) d + (1 / 2 : ℝ) * τ ^ 2 * realFrob d H_d := by
    intro τ
    unfold grassmannQuadModel
    rw [realFrob_add_right, realFrob_smul_right,
      realFrob_add_left, realFrob_add_right, realFrob_add_right,
      realFrob_smul_left, realFrob_smul_right, realFrob_smul_left, realFrob_smul_right,
      realFrob_add_left, hsym, realFrob_comm H_pk d]
    ring
  refine ⟨τ₀, ⟨hτ₀_pos, hbdry, ?_, ?_⟩, ?_⟩
  · intro τ hτ0 hτle
    rw [hq_exp τ₀, hq_exp τ]
    have hsq_le : τ ^ 2 ≤ τ₀ ^ 2 := sq_le_sq' (by linarith) hτle
    exact ⟨by nlinarith, by nlinarith [sq_nonneg τ]⟩
  · intro hor
    rw [hq_exp τ₀]
    rcases hor with h1 | h2
    · nlinarith [sq_pos_of_pos hτ₀_pos]
    · nlinarith [sq_pos_of_pos hτ₀_pos]
  · intro τ ⟨hτpos, hτbdry, _, _⟩
    rw [frobNormSq_add_smul] at hτbdry
    change frobNormSq p_k + 2 * τ * b + τ ^ 2 * a = Δ ^ 2 at hτbdry
    have hquad : (a * τ + b) ^ 2 = disc := by
      dsimp [disc]; nlinarith
    have hlin : a * τ + b = Real.sqrt disc := by
      have hpos_lhs : 0 ≤ a * τ + b := by
        by_contra hlt; push Not at hlt
        have h1 : (a * τ + b) ^ 2 ≤ b ^ 2 := by nlinarith
        nlinarith [mul_pos hd_pos (by linarith : 0 < Δ ^ 2 - frobNormSq p_k)]
      rw [← hquad, Real.sqrt_sq hpos_lhs]
    dsimp [τ₀]
    have ha_ne : a ≠ 0 := hd_pos.ne'
    field_simp [ha_ne]
    linarith

/-- **HEADLINE PART 4 (`.mathematics`) — COMPLEX GRASSMANN HESSIAN, `U(N)` COVARIANCE, INEXACT
NEWTON DESCENT & STEIHAUG–TOINT NEGATIVE-CURVATURE TRUST-REGION BOUNDARY LEMMA:** -/
theorem complex_grassmann_hessian_inexact_newton_and_steihaug_boundary_law :
    (∀ {M N : ℕ} (X YX DY_D D : Matrix (Fin M) (Fin N) ℂ),
      Xᴴ * X = 1 → Xᴴ * D = 0 → Xᴴ * grassmannHess X YX DY_D D = 0) ∧
    (∀ {M N : ℕ} (X YX DY_D D : Matrix (Fin M) (Fin N) ℂ) (Q : Matrix (Fin N) (Fin N) ℂ),
      Q * Qᴴ = 1 →
      grassmannHess (X * Q) (YX * Q) (DY_D * Q) (D * Q) = grassmannHess X YX DY_D D * Q) ∧
    (∀ {M N : ℕ} (X_t Y_t : ℝ → Matrix (Fin M) (Fin N) ℂ) (X YX DY_D D : Matrix (Fin M) (Fin N) ℂ),
      X_t 0 = X → Y_t 0 = YX → Xᴴ * X = 1 → Xᴴ * D = 0 →
      (∀ i j, HasDerivAt (fun t => X_t t i j) (D i j) 0) →
      (∀ i j, HasDerivAt (fun t => Y_t t i j) (DY_D i j) 0) →
      let dG₀ : Matrix (Fin M) (Fin N) ℂ :=
        (1 - stiefelProj X) * DY_D - D * (Xᴴ * YX) - X * (Dᴴ * YX)
      (∀ i j, HasDerivAt (fun t => horizGrad (X_t t) (Y_t t) i j) (dG₀ i j) 0) ∧
      (1 - stiefelProj X) * dG₀ = grassmannHess X YX DY_D D) ∧
    (∀ {M N : ℕ} (G p H_p r : Matrix (Fin M) (Fin N) ℂ) (m θ : ℝ),
      0 < m → 0 ≤ θ → θ < 1 → H_p = -G + r →
      m * frobNormSq p ≤ realFrob p H_p →
      frobNormSq r ≤ (θ * m) ^ 2 * frobNormSq p →
      realFrob G p ≤ -((1 - θ) * m) * frobNormSq p ∧ (p ≠ 0 → realFrob G p < 0)) ∧
    (∀ {M N : ℕ} (G p_k d H_pk H_d : Matrix (Fin M) (Fin N) ℂ) (Δ : ℝ),
      0 < Δ → frobNormSq p_k < Δ ^ 2 → d ≠ 0 →
      realFrob p_k H_d = realFrob d H_pk →
      realFrob d H_d ≤ 0 → realFrob (G + H_pk) d ≤ 0 →
      ∃! τ_star : ℝ, 0 < τ_star ∧
        frobNormSq (p_k + (τ_star : ℂ) • d) = Δ ^ 2 ∧
        (∀ τ : ℝ, 0 ≤ τ → τ ≤ τ_star →
          grassmannQuadModel G (p_k + (τ_star : ℂ) • d) (H_pk + (τ_star : ℂ) • H_d) ≤
            grassmannQuadModel G (p_k + (τ : ℂ) • d) (H_pk + (τ : ℂ) • H_d) ∧
          grassmannQuadModel G (p_k + (τ : ℂ) • d) (H_pk + (τ : ℂ) • H_d) ≤
            grassmannQuadModel G p_k H_pk) ∧
        ((realFrob (G + H_pk) d < 0 ∨ realFrob d H_d < 0) →
          grassmannQuadModel G (p_k + (τ_star : ℂ) • d) (H_pk + (τ_star : ℂ) • H_d) <
            grassmannQuadModel G p_k H_pk)) :=
  ⟨fun _ YX DY_D _ hX hD => grassmannHess_horizontal hX hD YX DY_D,
   fun X YX DY_D D Q hQ => grassmannHess_unitary_covariant X YX DY_D D Q hQ,
   fun X_t Y_t X YX DY_D D hX0 hY0 hX hD hdX hdY =>
     grassmannGrad_hasDerivAt_and_projection X_t Y_t X YX DY_D D hX0 hY0 hX hD hdX hdY,
   fun G p H_p r _ _ hm hθ0 hθ1 heq hcurv hres =>
     inexact_newton_descent G p H_p r hm hθ0 hθ1 heq hcurv hres,
   fun G p_k d H_pk H_d _ hΔ hin hd hsym hcurv hdesc =>
     steihaug_negative_curvature_trust_region_boundary G p_k d H_pk H_d hΔ hin hd hsym hcurv hdesc⟩

end ComplexGrassmannHessianAndNewton

/-! ##########################################################################################
    PART 5 — STRICTLY IRREDUCIBLE `LivingConditionalAlphaPlateauBridgePackage` SUBSTRATE
    BRIDGE & CONSTRUCTIVE NON-VACUOUS WITNESS (`.rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section RootedLivingConditionalAlphaPlateauBridge

/-- Strictly irreducible (2 own data fields, 2 own proof fields: `0 < u_lo < u_hi`) bridge package
wiring Rung-0 `SubstrateSpec S` and Rung-2.2 `LivingSolitonEmergencePackage S` into the shared
`u_*`-plateau corridor `[u_lo, u_hi]`. -/
structure LivingConditionalAlphaPlateauBridgePackage
    (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S) where
  u_lo : ℝ
  u_hi : ℝ
  h_u_lo_pos : 0 < u_lo
  h_u_lt : u_lo < u_hi

/-- **HEADLINE PART 5 (`.rooted`, `eft_interface_bridged`) — STRICTLY IRREDUCIBLE
`LivingConditionalAlphaPlateauBridgePackage` MASTER BRIDGE (`7/7` SPINE-REACHING CONJUNCTS):**
Wires shared `(S, P, B)` parameters across all seven top-level conjuncts (zero dead fields, zero
piggybacking, zero positivity echoes):
1. **Living `CliffordCLR` Substrate Drift Ordering + Sharper KS Response Lipschitz & Pairwise
   Nuclear Softening Continuity across `B.u_lo < B.u_hi`:** derives `0 < ksGamma P.r_lat < 1`,
   strictly positive ordered initial living `CliffordCLR` drifts
   `0 < ksClrDrift S.η P.r_lat s_hi (K_vac P.r_lat) < ksClrDrift S.η P.r_lat s_lo (K_vac P.r_lat)`,
   sharper KS response Lipschitz & pairwise field continuity, AND strict infinite-domain nuclear
   softening separation `0 < ΔV_{u_lo}(R) - ΔV_{u_hi}(R) ≤ Z³ / (40π k γ R⁵) * (u_lo⁻¹ - u_hi⁻¹)`;
2. **Actual Finite-Mesh Many-Electron Variational `u_*`-Plateau Across `B.u_lo < B.u_hi`:**
   covers X2C + `u`-independent `E_2e` + nonlinear KS `U_corr` + optional point-mode discrete
   bare-linearization subtraction (`subBare : Bool`), deriving from the constituent terms
   `|sInf E_tot2 - sInf E_tot1| ≤ N (δ_h + δ_pol)`, `|E_tot2 x₂ - E_tot1 x₁| ≤ N (δ_h + δ_pol)`,
   and `|IE₂ - IE₁| ≤ (2 N - 1) (δ_h + δ_pol)`;
3. **Buckingham-Π Invariance Anchored to `B.u_hi` + Top-Down `Sp(4)`/`S_3c` Coupling Transfer into
   `uStarAU`:** proves simultaneous rescaling preserves `uStarAU = B.u_hi`, scales SI atomic
   energy homogeneously by `λ`, and leaves dimensionless `IE_Z / IE_H` invariant, AND proves that
   increasing the `Sp(4)` ladder multiplicity `n_W` (`n1 ≤ n2 ≤ 16`) and/or the IR misalignment
   `t_3` (`t_3a ≤ t_3b`, with `n1 < n2 ∨ t_3a < t_3b`) strictly increases `alphaOSInvFullSM`,
   strictly decreases `s3cDownwardA3`, and strictly pushes `uStarAU` above `B.u_hi`;
4. **Living KS-Potential-Shifted Stiefel Trace Stability + Complex Grassmann Hessian Descent:**
   for any base Hermitian matrix `h_base` shifted by the living KS nuclear softening diagonal
   `V_KS(u) = diag(ksSofteningPot P.r_lat u Z (R_orb a))` on `R_orb a ≥ R_min > 0`, proves
   directly from `(P, B)` (with ZERO free `δ_h` hypothesis!) that the 1-electron Stiefel trace
   difference across `B.u_lo < B.u_hi` is bounded by `N * δ_KS(P, B, Z, R_min)`, AND proves exact
   horizontal tangency and inexact Newton descent `< 0` for the living-KS-shifted Hamiltonian
   `h_KS B.u_hi` on `X ∈ St(N, M)`. -/
theorem canonical_living_conditional_alpha_plateau_substrate_bridge
    (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
    (B : LivingConditionalAlphaPlateauBridgePackage S P) :
    -- Conjuncts 1-4 (nested): Living CliffordCLR drift ordering + sharper KS Lipschitz & pairwise potential continuity
    (0 < ksGamma P.r_lat ∧ ksGamma P.r_lat < 1 ∧
      (∀ D : ℝ, D ≠ 0 →
        let s_lo := D ^ 2 / (8 * Real.pi * B.u_lo * K_vac P.r_lat)
        let s_hi := D ^ 2 / (8 * Real.pi * B.u_hi * K_vac P.r_lat)
        0 < s_hi ∧ s_hi < s_lo ∧
        0 < ksClrDrift S.η P.r_lat s_hi (K_vac P.r_lat) ∧
        ksClrDrift S.η P.r_lat s_hi (K_vac P.r_lat) < ksClrDrift S.η P.r_lat s_lo (K_vac P.r_lat) ∧
        0 ≤ ksFrac P.r_lat s_lo - ksFrac P.r_lat s_hi ∧
        ksFrac P.r_lat s_lo - ksFrac P.r_lat s_hi ≤ (s_lo - s_hi) / ksGamma P.r_lat ∧
        |E_ks_field P.r_lat B.u_hi D - E_ks_field P.r_lat B.u_lo D| ≤
          |D| ^ 3 / (8 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) * (B.u_lo⁻¹ - B.u_hi⁻¹)) ∧
      (∀ Z R : ℝ, 0 < Z → 0 < R →
        0 < ksSofteningPot P.r_lat B.u_lo Z R - ksSofteningPot P.r_lat B.u_hi Z R ∧
        ksSofteningPot P.r_lat B.u_lo Z R - ksSofteningPot P.r_lat B.u_hi Z R ≤
          Z ^ 3 / (40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat * R ^ 5) *
            (B.u_lo⁻¹ - B.u_hi⁻¹))) ∧
    -- Conjunct 5: Actual finite-mesh many-electron variational u_*-plateau across B.u_lo < B.u_hi (Stiefel-trace X2C specialized)
    (∀ {M N : ℕ} {α β : Type} [Nonempty α] [Nonempty β] {I J : ℕ} (subBare : Bool)
      (h_lo h_hi : Matrix (Fin M) (Fin M) ℂ) (w R Q_n M_N M_cat : Fin J → ℝ)
      (C : Matrix (Fin J) (Fin I) ℝ) (δ_h δ_pol : ℝ)
      (frame_N : α → Matrix (Fin M) (Fin N) ℂ) (ρ_N : α → Fin I → ℝ) (E_2e_N : α → ℝ)
      (frame_cat : β → Matrix (Fin M) (Fin (N - 1)) ℂ) (ρ_cat : β → Fin I → ℝ) (E_2e_cat : β → ℝ),
      1 ≤ N →
      (∀ x, (frame_N x)ᴴ * frame_N x = 1) →
      (∀ y, (frame_cat y)ᴴ * frame_cat y = 1) →
      (∀ v : Fin M → ℂ,
        |(dotProduct (star v) ((h_hi - h_lo) *ᵥ v)).re| ≤ δ_h * ∑ a : Fin M, Complex.normSq (v a)) →
      (∀ j, 0 ≤ w j) → (∀ j, 0 < R j) →
      (∀ x i, 0 ≤ ρ_N x i) → (∀ x, ∑ i : Fin I, ρ_N x i = (N : ℝ)) →
      (∀ j i, |Q_n j| + (N : ℝ) * |C j i| ≤ M_N j) → (∀ j, |Q_n j| ≤ M_N j) →
      (∀ y i, 0 ≤ ρ_cat y i) → (∀ y, ∑ i : Fin I, ρ_cat y i = ((N : ℝ) - 1)) →
      (∀ j i, |Q_n j| + ((N : ℝ) - 1) * |C j i| ≤ M_cat j) → (∀ j, |Q_n j| ≤ M_cat j) →
      (∀ i : Fin I,
        (B.u_lo⁻¹ - B.u_hi⁻¹) / (8 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_N j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      (∀ i : Fin I,
        (B.u_lo⁻¹ - B.u_hi⁻¹) / (8 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_cat j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol) →
      let E_tot1 := fun x => (((frame_N x)ᴴ * h_lo * frame_N x).trace).re + E_2e_N x +
        ksFiniteMeshPolEnergy P.r_lat B.u_lo subBare w R Q_n C (ρ_N x)
      let E_tot2 := fun x => (((frame_N x)ᴴ * h_hi * frame_N x).trace).re + E_2e_N x +
        ksFiniteMeshPolEnergy P.r_lat B.u_hi subBare w R Q_n C (ρ_N x)
      let E_cat1 := fun y => (((frame_cat y)ᴴ * h_lo * frame_cat y).trace).re + E_2e_cat y +
        ksFiniteMeshPolEnergy P.r_lat B.u_lo subBare w R Q_n C (ρ_cat y)
      let E_cat2 := fun y => (((frame_cat y)ᴴ * h_hi * frame_cat y).trace).re + E_2e_cat y +
        ksFiniteMeshPolEnergy P.r_lat B.u_hi subBare w R Q_n C (ρ_cat y)
      (BddBelow (Set.range E_tot1) → BddBelow (Set.range E_tot2) →
        |sInf (Set.range E_tot2) - sInf (Set.range E_tot1)| ≤ (N : ℝ) * (δ_h + δ_pol)) ∧
      (∀ x₁ x₂ y₁ y₂,
        (∀ x, E_tot1 x₁ ≤ E_tot1 x) → (∀ x, E_tot2 x₂ ≤ E_tot2 x) →
        (∀ y, E_cat1 y₁ ≤ E_cat1 y) → (∀ y, E_cat2 y₂ ≤ E_cat2 y) →
        |E_tot2 x₂ - E_tot1 x₁| ≤ (N : ℝ) * (δ_h + δ_pol) ∧
        |(E_cat2 y₂ - E_tot2 x₂) - (E_cat1 y₁ - E_tot1 x₁)| ≤ (2 * (N : ℝ) - 1) * (δ_h + δ_pol))) ∧
    -- Conjunct 6: Buckingham-Pi invariance anchored to B.u_hi + top-down Sp(4)/S_3c transfer into uStarAU
    (∀ {C_QCD Lam_QCD m_phys alpha lam : ℝ} (IE_Z IE_H : ℝ → ℝ → ℝ),
      0 < C_QCD → 0 < Lam_QCD → 0 < lam → 0 < m_phys → 0 < alpha →
      uStarAU C_QCD Lam_QCD m_phys alpha = B.u_hi →
      uStarAU C_QCD (lam * Lam_QCD) (lam * m_phys) alpha = B.u_hi ∧
      atomicEnergySI (lam * m_phys) alpha C_QCD (lam * Lam_QCD) IE_Z =
        lam * atomicEnergySI m_phys alpha C_QCD Lam_QCD IE_Z ∧
      (IE_H alpha B.u_hi ≠ 0 →
        atomicEnergySI (lam * m_phys) alpha C_QCD (lam * Lam_QCD) IE_Z /
          atomicEnergySI (lam * m_phys) alpha C_QCD (lam * Lam_QCD) IE_H =
        IE_Z alpha B.u_hi / IE_H alpha B.u_hi) ∧
      (∀ (x1U x2U x3U t_1 n1 n2 x_U x_IR t_3a t_3b L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W : ℝ),
        n1 ≤ n2 → n2 ≤ 16 → 0 < x_IR → x_IR < x_U → t_3a ≤ t_3b → (n1 < n2 ∨ t_3a < t_3b) →
        let t_hc1 := twoLoopConfLog (sp4B0 n1) (sp4B1 n1) x_U x_IR
        let t_hc2 := twoLoopConfLog (sp4B0 n2) (sp4B1 n2) x_U x_IR
        let A_a := alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc1 t_3a)
          L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W
        let A_b := alphaOSInvFullSM (s3cDownwardAEM x1U x2U t_1 t_hc2 t_3b)
          L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W
        A_a = alpha⁻¹ →
        A_a < A_b ∧
        s3cDownwardA3 x3U t_1 t_hc2 t_3b < s3cDownwardA3 x3U t_1 t_hc1 t_3a ∧
        B.u_hi < uStarAU C_QCD Lam_QCD m_phys A_b⁻¹)) ∧
    -- Conjunct 7: Living KS-potential-shifted Stiefel trace stability + Complex Grassmann Hessian descent
    (∀ {M N : ℕ} (h_base : Matrix (Fin M) (Fin M) ℂ) (R_orb : Fin M → ℝ) (Z R_min : ℝ)
      (X D : Matrix (Fin M) (Fin N) ℂ),
      0 < Z → 0 < R_min → (∀ a : Fin M, R_min ≤ R_orb a) →
      Xᴴ * X = 1 → Xᴴ * D = 0 →
      let h_KS := fun u : ℝ => h_base +
        Matrix.diagonal (fun a : Fin M => (ksSofteningPot P.r_lat u Z (R_orb a) : ℂ))
      let δ_KS : ℝ :=
        Z ^ 3 / (40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat * R_min ^ 5) * (B.u_lo⁻¹ - B.u_hi⁻¹)
      |((Xᴴ * h_KS B.u_hi * X).trace).re - ((Xᴴ * h_KS B.u_lo * X).trace).re| ≤ (N : ℝ) * δ_KS ∧
      Xᴴ * grassmannHess X (h_KS B.u_hi * X) (h_KS B.u_hi * D) D = 0 ∧
      (∀ (p r_res : Matrix (Fin M) (Fin N) ℂ) (m θ : ℝ),
        let G_hi := horizGrad X (h_KS B.u_hi * X)
        let H_p := grassmannHess X (h_KS B.u_hi * X) (h_KS B.u_hi * p) p
        0 < m → 0 ≤ θ → θ < 1 → H_p = -G_hi + r_res →
        m * frobNormSq p ≤ realFrob p H_p →
        frobNormSq r_res ≤ (θ * m) ^ 2 * frobNormSq p →
        realFrob G_hi p ≤ -((1 - θ) * m) * frobNormSq p ∧ (p ≠ 0 → realFrob G_hi p < 0))) := by
  have hr4 : 4 < P.r_lat := P.h_r_gt_four
  have hk : 0 < K_vac P.r_lat := K_vac_pos hr4
  have hu_hi_pos : 0 < B.u_hi := lt_trans B.h_u_lo_pos B.h_u_lt
  have hinv_pos : 0 < B.u_lo⁻¹ - B.u_hi⁻¹ := by
    have : B.u_hi⁻¹ < B.u_lo⁻¹ := inv_strictAnti₀ B.h_u_lo_pos B.h_u_lt
    linarith
  have hpart2 := ks_sharper_lipschitz_pairwise_potential_and_finite_mesh_plateau_law hr4
  have hpart1 := conditional_top_down_sp4_confinement_s3c_qed_matching_and_underdetermination_law
  have hpart3 := buckingham_pi_uStar_invariance_and_dimensional_anchor_nogo_law
  have hpart4 := complex_grassmann_hessian_inexact_newton_and_steihaug_boundary_law
  have hlyap_lo := (ks_point_charge_finiteness_and_living_clr_lyapunov hr4 B.h_u_lo_pos S.h_η_pos).2.2.2.2.2.1
  have hRp : 0 < R_plus (K_vac P.r_lat) := (R_plus_bounds hk).1
  refine ⟨?_, ?_, ?_, ?_⟩
  · refine ⟨hpart2.1.1, hpart2.1.2.1, ?_, ?_⟩
    · intro D hD s_lo s_hi
      have hD2 : 0 < D ^ 2 := sq_pos_of_ne_zero hD
      have hs_hi_pos : 0 < s_hi := by dsimp [s_hi]; positivity [Real.pi_pos]
      have hs_lt : s_hi < s_lo := by
        dsimp [s_lo, s_hi]
        have hden_lo : 0 < 8 * Real.pi * B.u_lo * K_vac P.r_lat := by
          have := B.h_u_lo_pos; positivity [Real.pi_pos]
        have h8pk : 0 < 8 * Real.pi * K_vac P.r_lat := by positivity [Real.pi_pos]
        have hden_lt : 8 * Real.pi * B.u_lo * K_vac P.r_lat <
            8 * Real.pi * B.u_hi * K_vac P.r_lat := by
          have := B.h_u_lt; nlinarith
        exact div_lt_div_of_pos_left hD2 hden_lo hden_lt
      have hd_hi := (hlyap_lo s_hi).1
      have hd_lo := (hlyap_lo s_lo).1
      have hd_hi_pos : 0 < ksClrDrift S.η P.r_lat s_hi (K_vac P.r_lat) := (hlyap_lo s_hi).2 hs_hi_pos
      have hd_lt : ksClrDrift S.η P.r_lat s_hi (K_vac P.r_lat) <
          ksClrDrift S.η P.r_lat s_lo (K_vac P.r_lat) := by
        rw [hd_hi, hd_lo]
        exact mul_lt_mul_of_pos_left hs_lt (mul_pos S.h_η_pos hRp)
      have hlip := hpart2.1.2.2.2 s_hi s_lo hs_hi_pos.le hs_lt.le
      have hpf := hpart2.2.1.1 B.u_lo B.u_hi D B.h_u_lo_pos hu_hi_pos
      rw [abs_of_pos hinv_pos] at hpf
      exact ⟨hs_hi_pos, hs_lt, hd_hi_pos, hd_lt, hlip.1, hlip.2, hpf⟩
    · intro Z R hZ hR
      exact hpart2.2.1.2.2 B.u_lo B.u_hi Z R B.h_u_lo_pos B.h_u_lt hZ hR
  · intro M N α β _ _ I J subBare h_lo h_hi w R Q_n M_N M_cat C δ_h δ_pol
      frame_N ρ_N E_2e_N frame_cat ρ_cat E_2e_cat hN1 hfrN hfrCat hop hw hR
      hρN hρNsum hMN hMN0 hρcat hρcatsum hMcat hMcat0 hδN hδcat
    have hδN' : ∀ i : Fin I,
        |B.u_lo⁻¹ - B.u_hi⁻¹| / (8 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_N j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol := by
      intro i; rw [abs_of_pos hinv_pos]; exact hδN i
    have hδcat' : ∀ i : Fin I,
        |B.u_lo⁻¹ - B.u_hi⁻¹| / (8 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) *
          ∑ j : Fin J, w j * |C j i| / (R j) ^ 6 * ((M_cat j) ^ 3 + |Q_n j| ^ 3) ≤ δ_pol := by
      intro i; rw [abs_of_pos hinv_pos]; exact hδcat i
    exact hpart2.2.2.2.2 subBare h_lo h_hi w R Q_n M_N M_cat C δ_h δ_pol
      frame_N ρ_N E_2e_N frame_cat ρ_cat E_2e_cat hN1 B.h_u_lo_pos hu_hi_pos hfrN hfrCat hop
      hw hR hρN hρNsum hMN hMN0 hρcat hρcatsum hMcat hMcat0 hδN' hδcat'
  · intro C_QCD Lam_QCD m_phys alpha lam IE_Z IE_H hC hLam hlam hm halpha hu_eq
    have hinv := hpart3.1 hlam hm.ne' (C_QCD := C_QCD) (Lam_QCD := Lam_QCD) (alpha := alpha)
    have hscale_rat := hpart3.2.2.1 IE_Z IE_Z IE_H hlam hm halpha (C_QCD := C_QCD) (Lam_QCD := Lam_QCD)
    have hscale := hscale_rat.1
    have hrat := hscale_rat.2
    rw [hu_eq] at hinv hrat
    refine ⟨hinv, hscale, hrat, ?_⟩
    intro x1U x2U x3U t_1 n1 n2 x_U x_IR t_3a t_3b L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W
      hn12 hn2 hxIR hx ht3 hstrict t_hc1 t_hc2 A_a A_b hAa_eq
    have hA_A3 : A_a < A_b ∧
        s3cDownwardA3 x3U t_1 t_hc2 t_3b < s3cDownwardA3 x3U t_1 t_hc1 t_3a := by
      rcases hstrict with hn_lt | ht3_lt
      · have hthc_lt : t_hc1 < t_hc2 := hpart1.2.2.2.1 hn_lt hn2 hxIR hx
        have hstep1 := (hpart1.2.2.2.2.2.2 x1U x2U x3U t_1 L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W).1
          t_hc1 t_hc2 t_3a hthc_lt
        rcases ht3.eq_or_lt with rfl | ht3_lt'
        · exact hstep1
        · have hstep2 := (hpart1.2.2.2.2.2.2 x1U x2U x3U t_1 L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W).2.1
            t_hc2 t_3a t_3b ht3_lt'
          exact ⟨lt_trans hstep1.1 hstep2.1, lt_trans hstep2.2 hstep1.2⟩
      · have hstep2 := (hpart1.2.2.2.2.2.2 x1U x2U x3U t_1 L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W).2.1
          t_hc2 t_3a t_3b ht3_lt
        rcases hn12.eq_or_lt with rfl | hn_lt
        · exact hstep2
        · have hthc_lt : t_hc1 < t_hc2 := hpart1.2.2.2.1 hn_lt hn2 hxIR hx
          have hstep1 := (hpart1.2.2.2.2.2.2 x1U x2U x3U t_1 L_e L_mu L_tau L_u L_d L_s L_c L_b L_t L_W).1
            t_hc1 t_hc2 t_3a hthc_lt
          exact ⟨lt_trans hstep1.1 hstep2.1, lt_trans hstep2.2 hstep1.2⟩
    have hAa_pos : 0 < A_a := by rw [hAa_eq]; exact inv_pos.mpr halpha
    have hpow5 : A_a ^ 5 < A_b ^ 5 := pow_lt_pow_left₀ hA_A3.1 hAa_pos.le (by norm_num)
    have hfac_pos : 0 < C_QCD * (Lam_QCD / m_phys) ^ 4 := by positivity
    have hu_lt : B.u_hi < uStarAU C_QCD Lam_QCD m_phys A_b⁻¹ := by
      rw [← hu_eq]
      unfold uStarAU
      have h1 : C_QCD * (Lam_QCD / m_phys) ^ 4 / alpha ^ 5 =
          C_QCD * (Lam_QCD / m_phys) ^ 4 * A_a ^ 5 := by
        rw [hAa_eq, inv_pow, div_eq_mul_inv]
      have h2 : C_QCD * (Lam_QCD / m_phys) ^ 4 / (A_b⁻¹) ^ 5 =
          C_QCD * (Lam_QCD / m_phys) ^ 4 * A_b ^ 5 := by
        rw [inv_pow, div_inv_eq_mul]
      rw [h1, h2]
      exact mul_lt_mul_of_pos_left hpow5 hfac_pos
    exact ⟨hA_A3.1, hA_A3.2, hu_lt⟩
  · intro M N h_base R_orb Z R_min X D hZ hRmin hRge hX hD h_KS δ_KS
    have hop_KS : ∀ v : Fin M → ℂ,
        |(dotProduct (star v) ((h_KS B.u_hi - h_KS B.u_lo) *ᵥ v)).re| ≤
          δ_KS * ∑ a : Fin M, Complex.normSq (v a) := by
      intro v
      have hdiff_mat : h_KS B.u_hi - h_KS B.u_lo =
          Matrix.diagonal (fun a : Fin M =>
            ((ksSofteningPot P.r_lat B.u_hi Z (R_orb a) -
              ksSofteningPot P.r_lat B.u_lo Z (R_orb a)) : ℂ)) := by
        dsimp [h_KS]
        ext a b
        by_cases hab : a = b
        · subst hab; simp
        · simp [hab]
      rw [hdiff_mat]
      have hsum_eq : (dotProduct (star v)
            (Matrix.diagonal (fun a : Fin M =>
              ((ksSofteningPot P.r_lat B.u_hi Z (R_orb a) -
                ksSofteningPot P.r_lat B.u_lo Z (R_orb a)) : ℂ)) *ᵥ v)).re =
          ∑ a : Fin M, (ksSofteningPot P.r_lat B.u_hi Z (R_orb a) -
              ksSofteningPot P.r_lat B.u_lo Z (R_orb a)) * Complex.normSq (v a) := by
        simp only [dotProduct, Matrix.mulVec_diagonal, Pi.star_apply, Complex.re_sum]
        refine Finset.sum_congr rfl fun a _ => ?_
        have hmul : star (v a) * ((((ksSofteningPot P.r_lat B.u_hi Z (R_orb a) : ℝ) : ℂ) -
              ((ksSofteningPot P.r_lat B.u_lo Z (R_orb a) : ℝ) : ℂ)) * v a) =
            (((ksSofteningPot P.r_lat B.u_hi Z (R_orb a) -
              ksSofteningPot P.r_lat B.u_lo Z (R_orb a)) : ℝ) : ℂ) * (star (v a) * v a) := by
          push_cast; ring
        rw [hmul, Complex.re_ofReal_mul]
        congr 1
        simp only [Complex.normSq_apply, Complex.mul_re, Complex.star_def, Complex.conj_re, Complex.conj_im]
        ring
      rw [hsum_eq, Finset.mul_sum]
      calc |∑ a : Fin M, (ksSofteningPot P.r_lat B.u_hi Z (R_orb a) -
              ksSofteningPot P.r_lat B.u_lo Z (R_orb a)) * Complex.normSq (v a)|
          ≤ ∑ a : Fin M, |(ksSofteningPot P.r_lat B.u_hi Z (R_orb a) -
              ksSofteningPot P.r_lat B.u_lo Z (R_orb a)) * Complex.normSq (v a)| :=
            Finset.abs_sum_le_sum_abs _ _
        _ ≤ ∑ a : Fin M, δ_KS * Complex.normSq (v a) := by
            refine Finset.sum_le_sum fun a _ => ?_
            rw [abs_mul, abs_of_nonneg (Complex.normSq_nonneg _), abs_sub_comm]
            have hRa : 0 < R_orb a := lt_of_lt_of_le hRmin (hRge a)
            have hpb := hpart2.2.1.2.2 B.u_lo B.u_hi Z (R_orb a) B.h_u_lo_pos B.h_u_lt hZ hRa
            rw [abs_of_pos hpb.1]
            have hpow5 : R_min ^ 5 ≤ (R_orb a) ^ 5 := pow_le_pow_left₀ hRmin.le (hRge a) 5
            have hgam_pos : 0 < ksGamma P.r_lat := hpart2.1.1
            have hden_le : 40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat * R_min ^ 5 ≤
                40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat * (R_orb a) ^ 5 := by
              have hfac : 0 < 40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat := by
                positivity [Real.pi_pos]
              nlinarith
            have hcoef_le : Z ^ 3 / (40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat * (R_orb a) ^ 5) ≤
                Z ^ 3 / (40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat * R_min ^ 5) :=
              div_le_div_of_nonneg_left (by positivity) (by positivity [Real.pi_pos]) hden_le
            have hbound_a : ksSofteningPot P.r_lat B.u_lo Z (R_orb a) -
                ksSofteningPot P.r_lat B.u_hi Z (R_orb a) ≤ δ_KS := by
              dsimp [δ_KS]
              exact le_trans hpb.2 (mul_le_mul_of_nonneg_right hcoef_le hinv_pos.le)
            exact mul_le_mul_of_nonneg_right hbound_a (Complex.normSq_nonneg _)
    have htr := hpart2.2.2.1 (h_KS B.u_lo) (h_KS B.u_hi) X δ_KS hX hop_KS
    refine ⟨htr, hpart4.1 X (h_KS B.u_hi * X) (h_KS B.u_hi * D) D hX hD,
      fun p r_res m θ hm hθ0 hθ1 heq hcurv hres =>
        hpart4.2.2.2.1 (horizGrad X (h_KS B.u_hi * X)) p
          (grassmannHess X (h_KS B.u_hi * X) (h_KS B.u_hi * p) p) r_res m θ hm hθ0 hθ1 heq hcurv hres⟩

/-- **Concrete Non-Vacuous Constructive Witness (`r_lat = 6, u_lo = 1, u_hi = 2, Z = 1, R = 1,
`Sp(4)` `n_W = 8 < 10`, and two cleanly separated `2 × 1` Complex Grassmann Hermitian models):**
Simultaneously exercises:
1. Shared living substrate `(S, P, B)` with `P.r_lat = 6, B.u_lo = 1, B.u_hi = 2`, `0 < ksGamma 6 < 1`,
   strictly positive ordered living `CliffordCLR` drifts `0 < K̇(u_hi) < K̇(u_lo)`, and strictly
   positive pairwise infinite-domain nuclear softening separation
   `0 < ΔV_1(1) - ΔV_2(1) ≤ 1 / (80π K_vac(6) ksGamma(6))`;
2. Positive `Sp(4)` `n_W = 10` 2-loop confinement log `0 < t_hc(10)` and strict ladder ordering
   `t_hc(8) < t_hc(10)` at `(x_U, x_IR) = (34, 1)`;
3. **Model A (SPD Newton witness at `X = !![1; 0]` with `h_pos = !![1, 1; 1, 3]`):**
   certifies `grassmannHess X (h_pos * X) (h_pos * D) D = !![0; 2]` (non-vanishing curvature
   shift `3 - 1 = 2`), exact Newton equation `H_A(p) = -G_A` (`r = 0, θ = 0, m = 2`) with
   `2 * frobNormSq p ≤ realFrob p (H_A p)`, and strict descent `realFrob G_A p = -1/2 < 0`;
4. **Model B (Indefinite / saddle Steihaug–Toint witness at `X = !![1; 0]` with
   `h_neg = !![2, 1; 1, 1]`):** certifies `H_B(d_neg) = grassmannHess X (h_neg * X) (h_neg * d_neg) d_neg = !![0; 1]`
   (negative curvature `realFrob d_neg (H_B d_neg) = -1 < 0` created by the Grassmann curvature
   shift `-d_neg (Xᴴ h_neg X)`!), descent `realFrob G_B d_neg = -1 < 0`, boundary achievement
   `frobNormSq (0 + 1 • d_neg) = 1²`, and strict decrease `q_B(1) = -3/2 < 0 = q_B(0)`! -/
theorem canonical_living_conditional_alpha_plateau_instantiation :
    ∃ (S : SubstrateSpec) (P : LivingSolitonEmergencePackage S)
      (B : LivingConditionalAlphaPlateauBridgePackage S P),
      P.r_lat = 6 ∧ B.u_lo = 1 ∧ B.u_hi = 2 ∧
      0 < ksGamma P.r_lat ∧ ksGamma P.r_lat < 1 ∧
      0 < ksClrDrift S.η P.r_lat (1 / (8 * Real.pi * B.u_hi * K_vac P.r_lat)) (K_vac P.r_lat) ∧
      ksClrDrift S.η P.r_lat (1 / (8 * Real.pi * B.u_hi * K_vac P.r_lat)) (K_vac P.r_lat) <
        ksClrDrift S.η P.r_lat (1 / (8 * Real.pi * B.u_lo * K_vac P.r_lat)) (K_vac P.r_lat) ∧
      0 < ksSofteningPot P.r_lat B.u_lo 1 1 - ksSofteningPot P.r_lat B.u_hi 1 1 ∧
      ksSofteningPot P.r_lat B.u_lo 1 1 - ksSofteningPot P.r_lat B.u_hi 1 1 ≤
        1 / (80 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) ∧
      0 < twoLoopConfLog (sp4B0 10) (sp4B1 10) 34 1 ∧
      twoLoopConfLog (sp4B0 8) (sp4B1 8) 34 1 < twoLoopConfLog (sp4B0 10) (sp4B1 10) 34 1 ∧
      (let X : Matrix (Fin 2) (Fin 1) ℂ := !![1; 0]
       let D : Matrix (Fin 2) (Fin 1) ℂ := !![0; 1]
       let h_pos : Matrix (Fin 2) (Fin 2) ℂ := !![1, 1; 1, 3]
       let p : Matrix (Fin 2) (Fin 1) ℂ := !![0; (-(1 / 2 : ℝ) : ℂ)]
       let G_A := horizGrad X (h_pos * X)
       let H_A_D := grassmannHess X (h_pos * X) (h_pos * D) D
       let H_A_p := grassmannHess X (h_pos * X) (h_pos * p) p
       let h_neg : Matrix (Fin 2) (Fin 2) ℂ := !![2, 1; 1, 1]
       let d_neg : Matrix (Fin 2) (Fin 1) ℂ := !![0; -1]
       let G_B := horizGrad X (h_neg * X)
       let H_B_d := grassmannHess X (h_neg * X) (h_neg * d_neg) d_neg
       Xᴴ * X = 1 ∧ Xᴴ * D = 0 ∧
       H_A_D = !![0; 2] ∧
       H_A_p = -G_A + 0 ∧
       (2 : ℝ) * frobNormSq p ≤ realFrob p H_A_p ∧
       realFrob G_A p = -(1 / 2 : ℝ) ∧
       realFrob G_A p < 0 ∧
       H_B_d = !![0; 1] ∧
       realFrob d_neg H_B_d < 0 ∧
       realFrob (G_B + 0) d_neg < 0 ∧
       frobNormSq ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) • d_neg) = (1 : ℝ) ^ 2 ∧
       grassmannQuadModel G_B ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) • d_neg)
         ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) • H_B_d) <
         grassmannQuadModel G_B 0 0) := by
  obtain ⟨S, P, hr6, _, _, _, _⟩ := canonical_living_soliton_instantiation
  let B : LivingConditionalAlphaPlateauBridgePackage S P :=
    { u_lo := 1
      u_hi := 2
      h_u_lo_pos := by norm_num
      h_u_lt := by norm_num }
  have hbr := canonical_living_conditional_alpha_plateau_substrate_bridge S P B
  have hD1 := hbr.1.2.2.1 1 one_ne_zero
  have hpot := hbr.1.2.2.2 1 1 zero_lt_one zero_lt_one
  have hpot_ub : ksSofteningPot P.r_lat B.u_lo 1 1 - ksSofteningPot P.r_lat B.u_hi 1 1 ≤
      1 / (80 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) := by
    have h1 := hpot.2
    have hrew : (1 : ℝ) ^ 3 / (40 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat * (1 : ℝ) ^ 5) *
        (B.u_lo⁻¹ - B.u_hi⁻¹) = 1 / (80 * Real.pi * K_vac P.r_lat * ksGamma P.r_lat) := by
      dsimp [B]; ring
    linarith
  have hpart1 := conditional_top_down_sp4_confinement_s3c_qed_matching_and_underdetermination_law
  have hsp4_pos : 0 < twoLoopConfLog (sp4B0 10) (sp4B1 10) 34 1 := by
    have hb0 : 0 < sp4B0 10 := by unfold sp4B0; norm_num
    have hb1 : 0 < sp4B1 10 := by unfold sp4B1; norm_num
    have ha : 0 < twoLoopRatioParam (sp4B0 10) (sp4B1 10) := by
      unfold twoLoopRatioParam; positivity [Real.pi_pos]
    exact (hpart1.1 hb0 (by norm_num) (by norm_num) (by linarith) (by linarith)).2.2.2.2.2.1
      (by norm_num)
  have hsp4_lt : twoLoopConfLog (sp4B0 8) (sp4B1 8) 34 1 <
      twoLoopConfLog (sp4B0 10) (sp4B1 10) 34 1 :=
    hpart1.2.2.2.1 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  let X : Matrix (Fin 2) (Fin 1) ℂ := !![1; 0]
  let D : Matrix (Fin 2) (Fin 1) ℂ := !![0; 1]
  let h_pos : Matrix (Fin 2) (Fin 2) ℂ := !![1, 1; 1, 3]
  let p : Matrix (Fin 2) (Fin 1) ℂ := !![0; (-(1 / 2 : ℝ) : ℂ)]
  let h_neg : Matrix (Fin 2) (Fin 2) ℂ := !![2, 1; 1, 1]
  let d_neg : Matrix (Fin 2) (Fin 1) ℂ := !![0; -1]
  have hX : Xᴴ * X = 1 := by
    ext i j; fin_cases i; fin_cases j
    simp [X, Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_two]
  have hD : Xᴴ * D = 0 := by
    ext i j; fin_cases i; fin_cases j
    simp [X, D, Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_two]
  have hP_val : stiefelProj X = !![1, 0; 0, 0] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [stiefelProj, X, Matrix.mul_apply, Matrix.conjTranspose_apply]
  -- Model A (SPD): h_pos = !![1, 1; 1, 3]
  have hposX : h_pos * X = !![1; 1] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [h_pos, X, Matrix.mul_apply, Fin.sum_univ_two]
  have hposD : h_pos * D = !![1; 3] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [h_pos, D, Matrix.mul_apply, Fin.sum_univ_two]
  have hposp : h_pos * p = !![(-(1 / 2 : ℝ) : ℂ); (-(3 / 2 : ℝ) : ℂ)] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [h_pos, p, Matrix.mul_apply, Fin.sum_univ_two]
    norm_num
  have hXY_A : Xᴴ * (h_pos * X) = !![1] := by
    rw [hposX]; ext i j; fin_cases i; fin_cases j
    simp [X, Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_two]
  have hG_A : horizGrad X (h_pos * X) = !![0; 1] := by
    unfold horizGrad; rw [hP_val, hposX]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two]
  have hH_A_D : grassmannHess X (h_pos * X) (h_pos * D) D = !![0; 2] := by
    unfold grassmannHess; rw [hP_val, hposD, hXY_A]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [D, Matrix.mul_apply, Fin.sum_univ_two]
    norm_num
  have hH_A_p : grassmannHess X (h_pos * X) (h_pos * p) p = !![0; -1] := by
    unfold grassmannHess; rw [hP_val, hposp, hXY_A]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [p, Matrix.mul_apply, Fin.sum_univ_two]
    norm_num
  have hNewton_eq : grassmannHess X (h_pos * X) (h_pos * p) p = -(horizGrad X (h_pos * X)) + 0 := by
    rw [hH_A_p, hG_A]; ext i j; fin_cases i <;> fin_cases j <;> simp
  have hCurv_A : (2 : ℝ) * frobNormSq p ≤ realFrob p (grassmannHess X (h_pos * X) (h_pos * p) p) := by
    rw [hH_A_p]
    unfold frobNormSq realFrob
    simp [p, Fin.sum_univ_two]
  have hGp_A : realFrob (horizGrad X (h_pos * X)) p = -(1 / 2 : ℝ) := by
    rw [hG_A]; simp [realFrob, p, Fin.sum_univ_two]
  have hGp_A_neg : realFrob (horizGrad X (h_pos * X)) p < 0 := by rw [hGp_A]; norm_num
  -- Model B (indefinite / saddle): h_neg = !![2, 1; 1, 1]
  have hnegX : h_neg * X = !![2; 1] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [h_neg, X, Matrix.mul_apply, Fin.sum_univ_two]
  have hnegd : h_neg * d_neg = !![-1; -1] := by
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [h_neg, d_neg, Matrix.mul_apply, Fin.sum_univ_two]
  have hXY_B : Xᴴ * (h_neg * X) = !![2] := by
    rw [hnegX]; ext i j; fin_cases i; fin_cases j
    simp [X, Matrix.mul_apply, Matrix.conjTranspose_apply, Fin.sum_univ_two]
  have hG_B : horizGrad X (h_neg * X) = !![0; 1] := by
    unfold horizGrad; rw [hP_val, hnegX]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two]
  have hH_B_d : grassmannHess X (h_neg * X) (h_neg * d_neg) d_neg = !![0; 1] := by
    unfold grassmannHess; rw [hP_val, hnegd, hXY_B]
    ext i j; fin_cases i <;> fin_cases j <;>
      simp [d_neg, Matrix.mul_apply, Fin.sum_univ_two]
    norm_num
  have hCurv_B : realFrob d_neg (grassmannHess X (h_neg * X) (h_neg * d_neg) d_neg) < 0 := by
    rw [hH_B_d]; unfold realFrob; simp [d_neg, Fin.sum_univ_two]
  have hDesc_B : realFrob (horizGrad X (h_neg * X) + 0) d_neg < 0 := by
    rw [add_zero, hG_B]; unfold realFrob; simp [d_neg, Fin.sum_univ_two]
  have hbdry : frobNormSq ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) • d_neg) = (1 : ℝ) ^ 2 := by
    simp [frobNormSq, realFrob, d_neg, Fin.sum_univ_two]
  have hq_dec : grassmannQuadModel (horizGrad X (h_neg * X))
      ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) • d_neg)
      ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) •
        grassmannHess X (h_neg * X) (h_neg * d_neg) d_neg) <
      grassmannQuadModel (horizGrad X (h_neg * X)) 0 0 := by
    rw [hG_B, hH_B_d]
    have hval1 : grassmannQuadModel (!![0; 1] : Matrix (Fin 2) (Fin 1) ℂ)
        ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) • d_neg)
        ((0 : Matrix (Fin 2) (Fin 1) ℂ) + ((1 : ℝ) : ℂ) • (!![0; 1] : Matrix (Fin 2) (Fin 1) ℂ)) =
        -(3 / 2 : ℝ) := by
      unfold grassmannQuadModel realFrob
      simp [d_neg, Fin.sum_univ_two]
      norm_num
    have hval0 : grassmannQuadModel (!![0; 1] : Matrix (Fin 2) (Fin 1) ℂ) 0 0 = 0 := by
      unfold grassmannQuadModel realFrob; simp
    rw [hval1, hval0]; norm_num
  refine ⟨S, P, B, hr6, rfl, rfl, hbr.1.1, hbr.1.2.1, ?_, ?_, hpot.1, hpot_ub,
    hsp4_pos, hsp4_lt, hX, hD, hH_A_D, hNewton_eq, hCurv_A, hGp_A, hGp_A_neg,
    hH_B_d, hCurv_B, hDesc_B, hbdry, hq_dec⟩
  · simpa using hD1.2.2.1
  · simpa using hD1.2.2.2.1

end RootedLivingConditionalAlphaPlateauBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 99)
    ########################################################################################## -/

section RegisteredNodes

def node_conditional_top_down_sp4_confinement_s3c_qed_matching_and_underdetermination_law : NodeMeta :=
  { decl := ``conditional_top_down_sp4_confinement_s3c_qed_matching_and_underdetermination_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod91.{b1_SM, b2_SM, b3_SM, db1_QD, db2_QD, db3_QD, db1_L, db2_L, db3_L}, Mathlib.{HasDerivAt.log, strictMonoOn_of_deriv_pos, strictAntiOn_of_deriv_neg}",
      "MODEL: integrated 2-loop isolated gauge confinement log twoLoopConfLog b_0 b_1 x_U x_IR, Sp(4) fundamental Weyl betas sp4B0/sp4B1, 3-stage S_3c 1-loop downward couplings s3cDownwardA1/A2/A3/AEM, and exact 1-loop MSbar(M_Z) -> OS(0) QED matching alphaOSInvFullSM / alphaOSInvTopDecoupled",
      "SCOPE: proves directly in the registered headline (1) exact 2-loop confinement derivative HasDerivAt wrt x_U (> 0) and x_IR (< 0), strict endpoint monotonicity/antitonicity, strict 2-loop shortening for b_1 > 0, and strict monotonicity along the Sp(4) ladder n_W1 < n_W2 <= 16; (2) exact 3-stage S_3c 1-loop downward identities A(M_Z) = (5/3) x_1U + x_2U + (1/(2 pi)) ((4/3) t_1 + (19/3) t_hc + (11/3) t_3) and x_3(M_Z) = x_3U - (5/(2 pi)) t_hc - (7/(2 pi)) t_3; (3) exact equivalence between full-SM non-decoupled and top-decoupled 1-loop QED matching (including finite -1/(6 pi) W term, -(7/(4 pi)) L_W, and +(4/(9 pi)) L_t with zero top double-counting); and (4) the Conditional Underdetermination Theorem: even with fixed UV couplings, t_1, and fermion/W log ratios, varying t_hc or IR misalignment t_3 strictly shifts both alpha_OS^{-1}(0) and alpha_3^{-1}(M_Z), with every shift Delta A uniquely realized by t_3' = t_3 + (6 pi / 11) Delta A. HARD BOUNDARY: isolated 2-loop hypercolor running assumes a UV boundary matching convention alpha_hc(mu_U) and strong-coupling IR marker alpha_hc(Lambda_IR); SM-singlet hyperfermions do not generate a composite EW Higgs doublet; 1-loop S_3c running and 1-loop perturbative QED matching omit 2-loop mixed/Yukawa running and nonperturbative hadronic vacuum polarization, evaluated numerically in planned companion experiment EXP-LP-099A"
    ],
    title := "PART 1 (MOD 99) — CONDITIONAL TOP-DOWN 2-LOOP `Sp(4)` CONFINEMENT, 3-STAGE `S_3c` RUNNING, EXACT 1-LOOP `MS̄(M_Z) → OS(0)` QED MATCHING & THRESHOLD UNDERDETERMINATION",
    paper := "Foundation/Rung2_Matter_3D/LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton.lean (Module 99, Part 1)" }

def node_ks_sharper_lipschitz_pairwise_potential_and_finite_mesh_plateau_law : NodeMeta :=
  { decl := ``ks_sharper_lipschitz_pairwise_potential_and_finite_mesh_plateau_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod93.{R_plus, R_plus_deriv, R_plus_deriv2, R_plus_bounds, R_plus_deriv_and_curvature_bounds, R_plus_div_id_strictAntiOn, phiPlusSlope, phiPlusSlopeDeriv, phiPlusSlope_hasDerivAt, K_eq_spec, K_vac, K_vac_pos}, Mod98.{ksStatFunc, K_ks, F_ks, ksSofteningExcess, E_ks_field, quadPolTerm, K_ks_and_F_ks_spec_and_sandwich, ks_envelope_deriv_concavity_convexity_and_screening}, Mathlib.{monotoneOn_of_deriv_nonneg, integrableOn_Ioi_rpow_of_lt, integral_Ioi_rpow_of_lt, exists_hasDerivAt_eq_slope}",
      "MODEL: vacuum response elasticity ksGamma r = 1 - k R'_+(k) / R_+(k) in (0, 1), softening fraction ksFrac r s = 1 - k / K_ks(r, s), infinite-domain KS nuclear softening potential ksSofteningPot r u Z R, and actual finite-mesh polarization energy ksFiniteMeshPolEnergy (including optional point-mode discrete bare-linearization subtraction subBare)",
      "SCOPE: proves directly in the registered headline (1) Phi''_+(r, K) >= gamma k / K^2 for K >= k and sharper KS response Lipschitz law 0 <= ksFrac r s_2 - ksFrac r s_1 <= (s_2 - s_1) / ksGamma r; (2) exact pairwise field continuity |E_ks(u_2, D) - E_ks(u_1, D)| <= |D|^3 / (8 pi k gamma) * |u_1^{-1} - u_2^{-1}|, certified IntegrableOn nuclear softening potential 0 <= Delta V_u(R) <= min(Z / R, Z^3 / (40 pi k gamma u R^5)), and strict pairwise separation 0 < Delta V_{u_1}(R) - Delta V_{u_2}(R) <= Z^3 / (40 pi k gamma R^5) * (u_1^{-1} - u_2^{-1}); (3) exact Hermitian Stiefel 1-electron X2C trace perturbation bound |Re Tr(X^H h_2 X) - Re Tr(X^H h_1 X)| <= N delta_h; and (4-5) both the general constituent finite-mesh many-electron variational u_*-plateau bound AND its Stiefel-trace-specialized corollary directly discharging the neutral (N) and cation (N - 1) X2C trace bounds from (3), combined with u-independent E_2e, nonlinear KS U_corr, and optional point-mode discrete bare-linearization subtraction, yielding |sInf E_tot2 - sInf E_tot1| <= N (delta_h + delta_pol), attained-minimizer bound <= N (delta_h + delta_pol), and neutral-cation ionization bound |IE_2 - IE_1| <= (2 N - 1) (delta_h + delta_pol). HARD BOUNDARY: pointwise potential convergence for R > 0 does not yield uniform sup-norm convergence through R = 0 (continuum convergence requires near-origin density control); variational bounds apply to global infima/minimizers rather than arbitrary stationary points; finite-mesh resolution across u_* in 10^{12}..10^{27} is audited numerically in planned companion experiment EXP-LP-099B"
    ],
    title := "PART 2 (MOD 99) — SHARPER KS RESPONSE LIPSCHITZ LAW, PAIRWISE NUCLEAR POTENTIAL `u_*`-CONTINUITY & ACTUAL FINITE-MESH MANY-ELECTRON `u_*`-PLATEAU BOUND",
    paper := "Foundation/Rung2_Matter_3D/LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton.lean (Module 99, Part 2)" }

def node_buckingham_pi_uStar_invariance_and_dimensional_anchor_nogo_law : NodeMeta :=
  { decl := ``buckingham_pi_uStar_invariance_and_dimensional_anchor_nogo_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod97.{dirac1sRestFrac, dirac1sHartree, relativistic_dirac1s_alpha_band_and_unit_scaling_law}",
      "MODEL: dimensionless atomic-unit KS vacuum energy density uStarAU C_QCD Lam_QCD m_phys alpha = C_QCD (Lam_QCD / m_phys)^4 / alpha^5, Hartree scale hartreeEnergyUnit m_phys alpha = m_phys alpha^2, and SI atomic energy atomicEnergySI",
      "SCOPE: proves directly in the registered headline (1) exact invariance of uStarAU under simultaneous positive energy rescaling (m_phys, Lam_QCD) -> (lam m_phys, lam Lam_QCD); (2) exact link to Module 97's relativistic Dirac 1s unit-scaling law at alpha = 1 / c; (3) exact homogeneous lam-scaling of atomicEnergySI and exact scale invariance of dimensionless ionization ratios IE_Z / IE_H whenever the denominator is nonzero; and (4) the Dimensional-Anchor No-Go Theorem showing no function F of any scale-invariant dimensionless observable map O can recover any nonzero SI atomic energy m_phys alpha^2 e_0. HARD BOUNDARY: setting C_QCD = 1 is an explicit constitutive hypothesis rather than a derived theorem; the no-go holds within the positive scale-covariance family and leaves open future physical mechanisms that fix an absolute mass scale; planned numerical verification: EXP-LP-099B"
    ],
    title := "PART 3 (MOD 99) — BUCKINGHAM-Π SCALE INVARIANCE OF `u_*^{au}` & DIMENSIONLESS `IE_Z / IE_H` + DIMENSIONAL-ANCHOR NO-GO THEOREM",
    paper := "Foundation/Rung2_Matter_3D/LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton.lean (Module 99, Part 3)" }

def node_complex_grassmann_hessian_inexact_newton_and_steihaug_boundary_law : NodeMeta :=
  { decl := ``complex_grassmann_hessian_inexact_newton_and_steihaug_boundary_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod95.{realFrob, frobNormSq, stiefelProj, horizGrad, realFrob_comm, realFrob_add_left, realFrob_add_right, realFrob_neg_right, frobNormSq_nonneg, frobNormSq_eq_zero_iff, stiefelProj_unitary_invariant}, Mathlib.{Complex.conjCLE, HasDerivAt.fun_sum, HasDerivAt.mul}",
      "MODEL: complex Grassmann Hessian operator grassmannHess X YX DY_D D = (1 - X X^H) DY_D - D (X^H YX) and real-Frobenius quadratic trust-region model grassmannQuadModel G p H_p",
      "SCOPE: proves directly in the registered headline (1) exact horizontal tangency X^H * grassmannHess = 0; (2) exact right-U(N) gauge covariance grassmannHess(X Q, YX Q, DY_D Q, D Q) = grassmannHess * Q; (3) exact HasDerivAt ambient derivative of t -> (1 - X_t X_t^H) Y_t at t = 0 and exact horizontal projection (1 - X X^H) dG_0 = grassmannHess X YX DY_D D (certifying the curvature term -D (X^H YX)); (4) Inexact Newton Descent realFrob G p <= -(1 - theta) m frobNormSq p (< 0 for p != 0) from realFrob Cauchy-Schwarz; and (5) the Steihaug-Toint Negative-Curvature Trust-Region Boundary Lemma (unique positive boundary step tau_* > 0 achieving ||p_k + tau_* d||_F^2 = Delta^2 and globally minimizing the quadratic model along [0, tau_*] with strict decrease under negative slope or curvature). HARD BOUNDARY: certifies the exact analytical Riemannian Hessian and trust-region subproblem geometry; finite-difference Hv truncation/roundoff error and basin selection on open-shell atoms are audited numerically in planned companion experiment EXP-LP-099C"
    ],
    title := "PART 4 (MOD 99) — EXACT COMPLEX GRASSMANN HESSIAN CURVATURE, `U(N)` COVARIANCE, INEXACT NEWTON DESCENT & STEIHAUG–TOINT TRUST-REGION BOUNDARY LEMMA",
    paper := "Foundation/Rung2_Matter_3D/LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton.lean (Module 99, Part 4)" }

def node_canonical_living_conditional_alpha_plateau_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_conditional_alpha_plateau_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod91.{b1_SM..db3_L}, Mod93.{LivingSolitonEmergencePackage, canonical_living_soliton_instantiation, R_plus, K_vac, K_vac_pos}, Mod95.{realFrob, frobNormSq, stiefelProj, horizGrad}, Mod97.{dirac1sRestFrac, dirac1sHartree}, Mod98.{E_ks_field, ksClrDrift, quadPolTerm, ks_point_charge_finiteness_and_living_clr_lyapunov}, Mod99.Parts1-4",
      "MODEL: strictly irreducible (2 own data / 2 own proof fields: 0 < u_lo < u_hi) bridge package LivingConditionalAlphaPlateauBridgePackage S P wiring Rung-0 SubstrateSpec S and Rung-2.2 LivingSolitonEmergencePackage S across 7/7 spine-reaching conjuncts",
      "SCOPE: strictly zero-piggybacking, zero-dead-field rooted bridge (4/4 own fields strictly load-bearing, 7/7 top-level spine-reaching conjuncts in BRIDGE_AUDIT) deriving from shared (S, P, B) parameters: (1-4) vacuum elasticity 0 < ksGamma P.r_lat < 1, strictly positive ordered living CliffordCLR initial restoration drifts 0 < Kdot(u_hi) < Kdot(u_lo), sharper KS response Lipschitz & pairwise field bound, and strict infinite-domain nuclear potential softening separation 0 < Delta V_{u_lo}(R) - Delta V_{u_hi}(R) <= Z^3 / (40 pi k gamma R^5) * (u_lo^{-1} - u_hi^{-1}); (5) Stiefel-trace-specialized finite-mesh many-electron variational u_*-plateau across B.u_lo < B.u_hi directly discharging neutral (N) and cation (N - 1) X2C trace bounds together with u-independent E_2e, nonlinear KS U_corr, and optional point-mode discrete bare-linearization subtraction (|sInf E_tot2 - sInf E_tot1| <= N (delta_h + delta_pol), |Delta E_N| <= N (delta_h + delta_pol), |Delta IE| <= (2 N - 1) (delta_h + delta_pol)); (6) Buckingham-Pi invariance anchored to B.u_hi (preserving uStarAU = B.u_hi, scaling SI atomic energy by lam, and preserving dimensionless IE_Z / IE_H) directly coupled to top-down Sp(4)/S_3c perturbations (increasing n_W and/or t_3 with n1 <= n2 <= 16, t_3a <= t_3b, and n1 < n2 or t_3a < t_3b strictly raises alpha_OS^{-1}(0), lowers alpha_3^{-1}(M_Z), and pushes uStarAU strictly above B.u_hi); and (7) living KS-potential-shifted Stiefel 1-electron trace stability (constructing h_KS(u) = h_base + diag(ksSofteningPot P.r_lat u Z (R_orb a)) directly from (P, B) with zero free delta_h premise!) coupled with exact horizontal complex Grassmann Hessian and inexact Newton descent for the same living Hamiltonian h_KS(B.u_hi). Non-vacuity is constructively witnessed at r_lat = 6, u_lo = 1, u_hi = 2, Z = 1, R = 1, Sp(4) n_W = 8 < 10, and two cleanly separated 2x1 Hermitian Grassmann models (SPD Newton h_pos = !![1,1;1,3] and saddle negative-curvature Steihaug-Toint h_neg = !![2,1;1,1]) by canonical_living_conditional_alpha_plateau_instantiation. HARD BOUNDARY (eft_interface_bridged): explicitly retains (a) UV hypercolor boundary convention alpha_hc(mu_U) = alpha_U, strong-coupling marker alpha_hc(Lambda_IR), SM-singlet vs Higgs-capable representation status, IR misalignment t_3, and nonperturbative hadronic vacuum polarization; (b) constitutive identification C_QCD = 1 linking Lambda_QCD^4 to u_* and the single external dimensional anchor required for SI units; (c) Finkelstein-Rubinstein spin-statistics and X2C/Hartree-Fock electronic reduction; and (d) finite-mesh resolution, centered-FD Hessian truncation, and global multi-start basin selection audited numerically in planned companion experiments EXP-LP-099A/B/C"
    ],
    title := "PART 5 (MOD 99) — STRICTLY IRREDUCIBLE `LivingConditionalAlphaPlateauBridgePackage` SUBSTRATE BRIDGE & CONSTRUCTIVE WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton.lean (Module 99, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingConditionalTopDownAlphaUStarPlateauAndGrassmannNewton

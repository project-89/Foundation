/-
Bottom-Up Living Coherence Chemistry Bridge: Atoms (LP095/LP096) -> Liquid Water,
Peptide Backbone, and All 20 Canonical Amino Acids (Rung 31 Stage A).

Directly imports and connects Foundation Rung 0, Rung 2.4 (LP095 Stiefel periodic
table & living dielectric), Rung 2.5 (LP096 living covalent bonding), Molecular Field
Geometry (E(3) dipole & chirality), and Rung 3 (Living Peptide CliffordCLR).

Certifies seven theorem families with zero `sorryAx` and standard axioms only:
1. Radial electron-cloud moments, Cauchy-Schwarz moment inequality, and Kirkwood
   dipole-polarizability positivity from nonnegative atomic densities.
2. Slater-Kirkwood pairwise dispersion positivity, symmetry, homonuclear identity,
   and exact geometric-mean combining upper bound `C6_AB <= sqrt(C6_AA * C6_BB)`.
3. Tang-Toennies order-6 short-range damping `f6(x)`: zero at origin, exact
   telescoping derivative `e^{-x} x^6 / 720`, strict monotonicity, positivity,
   and strict upper bound `< 1` on `(0, ∞)`.
4. Boys-Bernardi counterpoise (CP) exact linear BSSE cancellation and peptide-water
   4-complex hydrogen-bond exchange zero-point invariance & burial penalty positivity.
5. Exact Lagrange-projected atomic charge conservation, E(3)-invariant center-of-mass
   dipole moment for charged/neutral amino acids, and L/D-chirality inversion under
   improper reflections (directly via `MolecularFieldGeometry`).
6. Two-harmonic amide planarity barrier properties and living `CliffordCLR` water
   network cavity surface tension positivity (`γ_chem > 0`) & exact continuous-time
   Lyapunov descent (`dF/dt <= 0`).
7. Unified upstream bridge invoking `LP095` living atomic dielectric softening and
   `LP096` covalent supercriticality vs closed-shell Pauli wall directly.

Run with:
  lake env lean -DwarningAsError=true Tools/AminoAcidChemistry.lean
-/
import Foundation.Rung2_Matter_3D.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
import Foundation.Rung2_Matter_3D.LivingCovalentBondingAndReactionPathwayGeometry
import Foundation.Rung2_Matter_3D.MolecularFieldGeometry
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing

set_option autoImplicit false
noncomputable section
namespace AminoAcidChemistry

open Foundation Foundation.Bessel Foundation.Rung0
open scoped Matrix
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung2.LivingStiefelManifoldPeriodicTableAndCouplingAtlas
  (livingDielectricEnergy frozenDielectricEnergy livingEquilDielectricEnergy
   livingDielectricEnergy_softening_excess)
open Foundation.Rung2.LivingCovalentBondingAndReactionPathwayGeometry
  (hlCoherence twoCenterCoherence twoCenterMeasuredCoherence
   two_center_covalency_all_R_guarantees)
open Foundation.Rung2
  (sqNorm3 signedTetVol dipole3 com3 comDipole3
   dipole3_translation_invariant_iff_neutral
   comDipole3_translate_invariant comDipole3_affine_equivariant
   sqNorm3_comDipole3_E3_invariant
   signedTetVol_SO3_invariant signedTetVol_improper_O3_neg)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
  (edgeClrPotential edgeClrPotential_hasDerivAt_K log_I0_zero log_I0_nonneg)

/-! ## Section 1: Radial Electron-Cloud Moments & Kirkwood Polarizability -/

/-- Discrete Gauss-Legendre radial charge norm `Z_int = ∑_k w_k ρ_rad(r_k)`. -/
def radialCharge {N : ℕ} (w rho : Fin N → ℝ) : ℝ :=
  ∑ k : Fin N, w k * rho k

/-- Discrete second radial electron-cloud moment `<r²> = ∑_k w_k ρ_rad(r_k) r_k²`. -/
def radialR2 {N : ℕ} (w rho r : Fin N → ℝ) : ℝ :=
  ∑ k : Fin N, w k * rho k * (r k) ^ 2

/-- Discrete fourth radial electron-cloud moment `<r⁴> = ∑_k w_k ρ_rad(r_k) r_k⁴`. -/
def radialR4 {N : ℕ} (w rho r : Fin N → ℝ) : ℝ :=
  ∑ k : Fin N, w k * rho k * (r k) ^ 4

/-- Zero-parameter Kirkwood atomic dipole polarizability `α = (4 / (9 Z)) <r²>²`. -/
def kirkwoodAlpha (Z r2 : ℝ) : ℝ :=
  (4 / (9 * Z)) * r2 ^ 2

theorem radialCharge_pos {N : ℕ} (w rho : Fin N → ℝ)
    (hw : ∀ k, 0 ≤ w k) (hrho : ∀ k, 0 ≤ rho k)
    (hpos : ∃ k₀, 0 < w k₀ * rho k₀) :
    0 < radialCharge w rho := by
  rcases hpos with ⟨k₀, hk₀⟩
  unfold radialCharge
  exact Finset.sum_pos' (fun k _ => mul_nonneg (hw k) (hrho k)) ⟨k₀, Finset.mem_univ k₀, hk₀⟩

theorem radialR2_pos {N : ℕ} (w rho r : Fin N → ℝ)
    (hw : ∀ k, 0 ≤ w k) (hrho : ∀ k, 0 ≤ rho k)
    (hpos : ∃ k₀, 0 < w k₀ * rho k₀ ∧ r k₀ ≠ 0) :
    0 < radialR2 w rho r := by
  rcases hpos with ⟨k₀, hk₀, hr₀⟩
  unfold radialR2
  refine Finset.sum_pos' (fun k _ => mul_nonneg (mul_nonneg (hw k) (hrho k)) (sq_nonneg (r k))) ?_
  exact ⟨k₀, Finset.mem_univ k₀, mul_pos hk₀ (sq_pos_of_ne_zero hr₀)⟩

theorem radialR4_pos {N : ℕ} (w rho r : Fin N → ℝ)
    (hw : ∀ k, 0 ≤ w k) (hrho : ∀ k, 0 ≤ rho k)
    (hpos : ∃ k₀, 0 < w k₀ * rho k₀ ∧ r k₀ ≠ 0) :
    0 < radialR4 w rho r := by
  rcases hpos with ⟨k₀, hk₀, hr₀⟩
  unfold radialR4
  refine Finset.sum_pos' (fun k _ => by
    have h4 : 0 ≤ (r k) ^ 4 := by positivity
    exact mul_nonneg (mul_nonneg (hw k) (hrho k)) h4) ?_
  have h4pos : 0 < (r k₀) ^ 4 := by
    have h2 : 0 < (r k₀) ^ 2 := sq_pos_of_ne_zero hr₀
    nlinarith
  exact ⟨k₀, Finset.mem_univ k₀, mul_pos hk₀ h4pos⟩

theorem kirkwoodAlpha_pos {Z r2 : ℝ} (hZ : 0 < Z) (hr2 : 0 < r2) :
    0 < kirkwoodAlpha Z r2 := by
  unfold kirkwoodAlpha
  positivity

/-- Exact weighted Cauchy-Schwarz inequality `(<r²>)² ≤ Z_int * <r⁴>` for any nonnegative
radial atomic electron cloud (proved directly via symmetrized double sum). -/
theorem radial_moment_cauchy_schwarz {N : ℕ} (w rho r : Fin N → ℝ)
    (hw : ∀ k, 0 ≤ w k) (hrho : ∀ k, 0 ≤ rho k) :
    (radialR2 w rho r) ^ 2 ≤ radialCharge w rho * radialR4 w rho r := by
  let p : Fin N → ℝ := fun k => w k * rho k
  have hp : ∀ k, 0 ≤ p k := fun k => mul_nonneg (hw k) (hrho k)
  have hdouble :
      0 ≤ ∑ i : Fin N, ∑ j : Fin N, p i * p j * ((r i) ^ 2 - (r j) ^ 2) ^ 2 := by
    refine Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_
    exact mul_nonneg (mul_nonneg (hp i) (hp j)) (sq_nonneg _)
  have hexpand :
      (∑ i : Fin N, ∑ j : Fin N, p i * p j * ((r i) ^ 2 - (r j) ^ 2) ^ 2) =
      2 * (radialCharge w rho * radialR4 w rho r - (radialR2 w rho r) ^ 2) := by
    have hsplit : ∀ i j : Fin N,
        p i * p j * ((r i) ^ 2 - (r j) ^ 2) ^ 2 =
        (p i * (r i) ^ 4) * p j + p i * (p j * (r j) ^ 4) -
        2 * ((p i * (r i) ^ 2) * (p j * (r j) ^ 2)) := by
      intro i j; ring
    simp_rw [hsplit, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
      ← Finset.sum_mul]
    unfold radialCharge radialR2 radialR4
    dsimp only [p]
    ring
  linarith

/-- Exact discrete real-space spherical-shell electron-cloud overlap sum `S_ρ(R) = (2π/R) ∑_k w_k r_k ρ_A(r_k) shellB(r_k)`
is strictly positive for any separation `R > 0`, nonnegative densities, and at least one overlapping positive node. -/
def realSpaceOverlap {N : ℕ} (R : ℝ) (w r rhoA shellB : Fin N → ℝ) : ℝ :=
  (2 * Real.pi / R) * ∑ k : Fin N, w k * r k * rhoA k * shellB k

theorem realSpaceOverlap_pos {N : ℕ} {R : ℝ} (hR : 0 < R)
    (w r rhoA shellB : Fin N → ℝ)
    (hw : ∀ k, 0 ≤ w k) (hr : ∀ k, 0 ≤ r k) (hA : ∀ k, 0 ≤ rhoA k) (hB : ∀ k, 0 ≤ shellB k)
    (hpos : ∃ k₀, 0 < w k₀ * r k₀ * rhoA k₀ * shellB k₀) :
    0 < realSpaceOverlap R w r rhoA shellB := by
  unfold realSpaceOverlap
  have hpref : 0 < 2 * Real.pi / R := div_pos (mul_pos (by norm_num) Real.pi_pos) hR
  rcases hpos with ⟨k₀, hk₀⟩
  have hsum : 0 < ∑ k : Fin N, w k * r k * rhoA k * shellB k :=
    Finset.sum_pos'
      (fun k _ => mul_nonneg (mul_nonneg (mul_nonneg (hw k) (hr k)) (hA k)) (hB k))
      ⟨k₀, Finset.mem_univ k₀, hk₀⟩
  exact mul_pos hpref hsum

/-! ## Section 2: Slater-Kirkwood Pairwise Dispersion Laws -/

/-- Zero-parameter Slater-Kirkwood pairwise dispersion coefficient `C_{6,AB}`. -/
def slaterKirkwoodC6 (αA αB nA nB : ℝ) : ℝ :=
  (3 / 2) * (αA * αB) / (Real.sqrt (αA / nA) + Real.sqrt (αB / nB))

theorem slaterKirkwoodC6_pos {αA αB nA nB : ℝ}
    (hαA : 0 < αA) (hαB : 0 < αB) (hnA : 0 < nA) (hnB : 0 < nB) :
    0 < slaterKirkwoodC6 αA αB nA nB := by
  unfold slaterKirkwoodC6
  have h1 : 0 < Real.sqrt (αA / nA) := Real.sqrt_pos.mpr (div_pos hαA hnA)
  have h2 : 0 < Real.sqrt (αB / nB) := Real.sqrt_pos.mpr (div_pos hαB hnB)
  positivity

theorem slaterKirkwoodC6_symm (αA αB nA nB : ℝ) :
    slaterKirkwoodC6 αA αB nA nB = slaterKirkwoodC6 αB αA nB nA := by
  unfold slaterKirkwoodC6
  ring

theorem slaterKirkwoodC6_diag {α n : ℝ} (hα : 0 < α) (hn : 0 < n) :
    slaterKirkwoodC6 α α n n = (3 / 4) * α * Real.sqrt (α * n) := by
  unfold slaterKirkwoodC6
  have hs : 0 < Real.sqrt (α / n) := Real.sqrt_pos.mpr (div_pos hα hn)
  have hsq : Real.sqrt (α / n) * Real.sqrt (α * n) = α := by
    rw [← Real.sqrt_mul (div_pos hα hn).le]
    have hmul : α / n * (α * n) = α ^ 2 := by field_simp [hn.ne']
    rw [hmul, Real.sqrt_sq hα.le]
  have hden : Real.sqrt (α / n) + Real.sqrt (α / n) = 2 * Real.sqrt (α / n) := by ring
  rw [hden]
  rw [div_eq_iff (by positivity)]
  calc
    (3 / 2) * (α * α) = (3 / 4) * α * (2 * α) := by ring
    _ = (3 / 4) * α * (2 * (Real.sqrt (α / n) * Real.sqrt (α * n))) := by rw [hsq]
    _ = (3 / 4) * α * Real.sqrt (α * n) * (2 * Real.sqrt (α / n)) := by ring

/-- Exact Slater-Kirkwood geometric-mean combining upper bound `C_{6,AB} ≤ √(C_{6,AA} C_{6,BB})`,
proving heterogeneous dispersion combining never exceeds the homonuclear geometric mean. -/
theorem slaterKirkwoodC6_le_geom_mean {αA αB nA nB : ℝ}
    (hαA : 0 < αA) (hαB : 0 < αB) (hnA : 0 < nA) (hnB : 0 < nB) :
    slaterKirkwoodC6 αA αB nA nB ≤
      Real.sqrt (slaterKirkwoodC6 αA αA nA nA * slaterKirkwoodC6 αB αB nB nB) := by
  have hposAB : 0 < slaterKirkwoodC6 αA αB nA nB := slaterKirkwoodC6_pos hαA hαB hnA hnB
  have hposAA : 0 < slaterKirkwoodC6 αA αA nA nA := slaterKirkwoodC6_pos hαA hαA hnA hnA
  have hposBB : 0 < slaterKirkwoodC6 αB αB nB nB := slaterKirkwoodC6_pos hαB hαB hnB hnB
  rw [← Real.sqrt_sq hposAB.le]
  apply Real.sqrt_le_sqrt
  rw [slaterKirkwoodC6_diag hαA hnA, slaterKirkwoodC6_diag hαB hnB]
  unfold slaterKirkwoodC6
  set x := Real.sqrt (αA / nA)
  set y := Real.sqrt (αB / nB)
  have hx : 0 < x := Real.sqrt_pos.mpr (div_pos hαA hnA)
  have hy : 0 < y := Real.sqrt_pos.mpr (div_pos hαB hnB)
  have hxy : 4 * (x * y) ≤ (x + y) ^ 2 := by nlinarith [sq_nonneg (x - y)]
  have hprod : Real.sqrt (αA * nA) * Real.sqrt (αB * nB) * (x * y) = αA * αB := by
    have ha : Real.sqrt (αA * nA) * x = αA := by
      dsimp only [x]
      rw [← Real.sqrt_mul (mul_pos hαA hnA).le]
      have hm : αA * nA * (αA / nA) = αA ^ 2 := by field_simp [hnA.ne']
      rw [hm, Real.sqrt_sq hαA.le]
    have hb : Real.sqrt (αB * nB) * y = αB := by
      dsimp only [y]
      rw [← Real.sqrt_mul (mul_pos hαB hnB).le]
      have hm : αB * nB * (αB / nB) = αB ^ 2 := by field_simp [hnB.ne']
      rw [hm, Real.sqrt_sq hαB.le]
    calc
      Real.sqrt (αA * nA) * Real.sqrt (αB * nB) * (x * y)
          = (Real.sqrt (αA * nA) * x) * (Real.sqrt (αB * nB) * y) := by ring
      _ = αA * αB := by rw [ha, hb]
  rw [div_pow, div_le_iff₀ (by positivity)]
  have hfac :
      (3 / 4 * αA * Real.sqrt (αA * nA)) * (3 / 4 * αB * Real.sqrt (αB * nB)) * (x + y) ^ 2 ≥
      (3 / 4 * αA * Real.sqrt (αA * nA)) * (3 / 4 * αB * Real.sqrt (αB * nB)) * (4 * (x * y)) := by
    have hcoeff : 0 ≤ (3 / 4 * αA * Real.sqrt (αA * nA)) * (3 / 4 * αB * Real.sqrt (αB * nB)) := by
      positivity
    exact mul_le_mul_of_nonneg_left hxy hcoeff
  have hrew :
      (3 / 4 * αA * Real.sqrt (αA * nA)) * (3 / 4 * αB * Real.sqrt (αB * nB)) * (4 * (x * y)) =
      ((3 / 2) * (αA * αB)) ^ 2 := by
    calc
      (3 / 4 * αA * Real.sqrt (αA * nA)) * (3 / 4 * αB * Real.sqrt (αB * nB)) * (4 * (x * y))
          = (9 / 4) * (αA * αB) * (Real.sqrt (αA * nA) * Real.sqrt (αB * nB) * (x * y)) := by ring
      _ = (9 / 4) * (αA * αB) * (αA * αB) := by rw [hprod]
      _ = ((3 / 2) * (αA * αB)) ^ 2 := by ring
  linarith

/-! ## Section 3: Tang-Toennies Order-6 Short-Range Dispersion Damping -/

/-- Tang-Toennies order-6 incomplete gamma damping function `f₆(x) = 1 - e^{-x} ∑_{k=0}^6 x^k / k!`. -/
def ttDamp6 (x : ℝ) : ℝ :=
  1 - Real.exp (-x) * (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720)

theorem ttDamp6_zero : ttDamp6 0 = 0 := by
  unfold ttDamp6; norm_num

/-- Exact telescoping derivative `d/dx f₆(x) = e^{-x} x⁶ / 720`. -/
theorem ttDamp6_hasDerivAt (x : ℝ) :
    HasDerivAt ttDamp6 (Real.exp (-x) * (x ^ 6 / 720)) x := by
  unfold ttDamp6
  have hexp : HasDerivAt (fun t => Real.exp (-t)) (-Real.exp (-x)) x := by
    have h := (hasDerivAt_id x).neg.exp
    simpa [id] using h.congr_deriv (by ring : Real.exp (-x) * -1 = -Real.exp (-x))
  have hpoly : HasDerivAt
      (fun t => 1 + t + t ^ 2 / 2 + t ^ 3 / 6 + t ^ 4 / 24 + t ^ 5 / 120 + t ^ 6 / 720)
      (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120) x := by
    have h1 := hasDerivAt_const x (1 : ℝ)
    have h2 := hasDerivAt_id x
    have h3 := (hasDerivAt_pow 2 x).div_const 2
    have h4 := (hasDerivAt_pow 3 x).div_const 6
    have h5 := (hasDerivAt_pow 4 x).div_const 24
    have h6 := (hasDerivAt_pow 5 x).div_const 120
    have h7 := (hasDerivAt_pow 6 x).div_const 720
    convert (((((h1.add h2).add h3).add h4).add h5).add h6).add h7 using 1
    ring
  have hmul := hexp.mul hpoly
  have hsub := (hasDerivAt_const x (1 : ℝ)).sub hmul
  convert hsub using 1
  ring

theorem ttDamp6_strictMonoOn : StrictMonoOn ttDamp6 (Set.Ici (0 : ℝ)) := by
  refine strictMonoOn_of_deriv_pos (convex_Ici 0) ?_ ?_
  · exact fun x _ => (ttDamp6_hasDerivAt x).continuousAt.continuousWithinAt
  · intro x hx
    rw [interior_Ici] at hx
    have hxpos : 0 < x := hx
    rw [(ttDamp6_hasDerivAt x).deriv]
    positivity

theorem ttDamp6_pos {x : ℝ} (hx : 0 < x) : 0 < ttDamp6 x := by
  rw [← ttDamp6_zero]
  exact ttDamp6_strictMonoOn (Set.self_mem_Ici) hx.le hx

theorem ttDamp6_lt_one {x : ℝ} (hx : 0 ≤ x) : ttDamp6 x < 1 := by
  unfold ttDamp6
  have hpoly : 0 < 1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720 := by
    positivity
  have hprod : 0 < Real.exp (-x) * (1 + x + x ^ 2 / 2 + x ^ 3 / 6 + x ^ 4 / 24 + x ^ 5 / 120 + x ^ 6 / 720) :=
    mul_pos (Real.exp_pos _) hpoly
  linarith

/-- Damped dispersion energy `-f₆(b R) C₆ / R⁶` is strictly negative for positive parameters. -/
def dampedDispersion (b C6 R : ℝ) : ℝ :=
  -(ttDamp6 (b * R) * C6 / R ^ 6)

theorem dampedDispersion_neg {b C6 R : ℝ} (hb : 0 < b) (hC6 : 0 < C6) (hR : 0 < R) :
    dampedDispersion b C6 R < 0 := by
  unfold dampedDispersion
  have hf : 0 < ttDamp6 (b * R) := ttDamp6_pos (mul_pos hb hR)
  have hq : 0 < ttDamp6 (b * R) * C6 / R ^ 6 := by positivity
  linarith

/-! ## Section 4: Boys-Bernardi Counterpoise & Peptide-Water H-Bond Exchange Cycle -/

/-- Boys-Bernardi counterpoise BSSE-corrected dimer interaction energy. -/
def cpInteraction (E_AB E_A_gh E_B_gh : ℝ) : ℝ :=
  E_AB - E_A_gh - E_B_gh

/-- Exact linear ghost-basis BSSE cancellation identity. -/
theorem cpInteraction_cancels_linear_bsse (E_AB E_A E_B δA δB : ℝ) :
    cpInteraction (E_AB + δA + δB) (E_A + δA) (E_B + δB) = cpInteraction E_AB E_A E_B := by
  unfold cpInteraction; ring

/-- Net thermodynamic H-bond exchange cycle `(NMA-H₂O + H₂O-NMA) → (NMA-NMA + H₂O-H₂O)`. -/
def hbondExchangeCycle (dE_PP dE_WW dE_PW_don dE_PW_acc : ℝ) : ℝ :=
  dE_PP + dE_WW - dE_PW_don - dE_PW_acc

/-- Exact monomer zero-point shift invariance of the 4-complex H-bond exchange cycle. -/
theorem hbondExchangeCycle_zero_point_invariant
    (E_PP E_WW E_PW_don E_PW_acc E_P E_W cP cW : ℝ) :
    hbondExchangeCycle
      ((E_PP + 2 * cP) - 2 * (E_P + cP))
      ((E_WW + 2 * cW) - 2 * (E_W + cW))
      ((E_PW_don + cP + cW) - (E_P + cP) - (E_W + cW))
      ((E_PW_acc + cP + cW) - (E_P + cP) - (E_W + cW)) =
    hbondExchangeCycle
      (E_PP - 2 * E_P) (E_WW - 2 * E_W) (E_PW_don - E_P - E_W) (E_PW_acc - E_P - E_W) := by
  unfold hbondExchangeCycle; ring

/-- Unbonded burial vs internal H-bond dominance: when two peptide-water H-bonds exceed
a single internal peptide H-bond in magnitude, burying an unpaired backbone costs strictly
more than forming an internal H-bond (`ρ_desolv > 1`). -/
theorem unbonded_burial_penalty_exceeds_single_hb
    {b_don b_acc b_pp : ℝ} (hpp : 0 < b_pp) (hgt : b_pp < b_don + b_acc) :
    1 < (b_don + b_acc) / b_pp := by
  exact (one_lt_div hpp).mpr hgt

/-! ## Section 5: Charge Conservation, E(3) COM Dipole & L-Chirality Bridge -/

/-- Exact uniform Lagrange-multiplier charge projection enforcing `∑ q'_i = Q_target`. -/
def projectCharges {N : ℕ} (q : Fin N → ℝ) (Q_target : ℝ) : Fin N → ℝ :=
  fun i => q i + (Q_target - ∑ j : Fin N, q j) / (N : ℝ)

theorem projectCharges_sum {N : ℕ} (hN : 0 < N) (q : Fin N → ℝ) (Q_target : ℝ) :
    ∑ i : Fin N, projectCharges q Q_target i = Q_target := by
  unfold projectCharges
  rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hNr : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hN.ne'
  rw [mul_div_cancel₀ _ hNr]
  ring

/-- Every charged or neutral amino-acid geometry with conserved positive total mass has a
strictly `E(3)`-invariant COM electrostatic dipole magnitude (wrapping `MolecularFieldGeometry`). -/
theorem amino_acid_comDipole_E3_invariant {N : ℕ}
    {R : Matrix (Fin 3) (Fin 3) ℝ} (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (t : Fin 3 → ℝ) (x : Fin N → (Fin 3 → ℝ)) (m q : Fin N → ℝ)
    (hm : ∑ i : Fin N, m i ≠ 0) :
    sqNorm3 (comDipole3 (fun i => R *ᵥ x i + t) m q) = sqNorm3 (comDipole3 x m q) :=
  sqNorm3_comDipole3_E3_invariant hR t x m q hm

/-- Proper rotations `SO(3)` preserve the signed chiral volume of the `Cα(N, C, Cβ, Hα)`
tetrahedron, whereas improper reflections (`det R = -1`) strictly invert `L ↔ D` chirality. -/
theorem amino_acid_L_vs_D_chirality_bridge
    (x : Fin 4 → (Fin 3 → ℝ))
    {R_rot R_ref : Matrix (Fin 3) (Fin 3) ℝ}
    (hrot : R_rot.det = 1) (href : R_ref.det = -1) :
    signedTetVol (fun i => R_rot *ᵥ x i) = signedTetVol x ∧
    signedTetVol (fun i => R_ref *ᵥ x i) = -signedTetVol x :=
  ⟨signedTetVol_SO3_invariant hrot x, signedTetVol_improper_O3_neg href x⟩

/-! ## Section 6: Two-Harmonic Amide Barrier & Living `CliffordCLR` Water Cavity Tension -/

/-- Two-harmonic periodic peptide amide rotation barrier `V(δ) = c₁ sin²(δ/2) + c₂ sin²(δ)`. -/
def amideBarrier2H (c1 c2 δ : ℝ) : ℝ :=
  c1 * (Real.sin (δ / 2)) ^ 2 + c2 * (Real.sin δ) ^ 2

theorem amideBarrier2H_properties (c1 c2 δ : ℝ) (hc1 : 0 ≤ c1) (hc2 : 0 ≤ c2) :
    amideBarrier2H c1 c2 0 = 0 ∧
    amideBarrier2H c1 c2 (-δ) = amideBarrier2H c1 c2 δ ∧
    0 ≤ amideBarrier2H c1 c2 δ ∧
    amideBarrier2H c1 c2 (Real.pi / 2) = c1 / 2 + c2 := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · unfold amideBarrier2H; simp
  · unfold amideBarrier2H
    rw [neg_div, Real.sin_neg, Real.sin_neg, neg_sq, neg_sq]
  · unfold amideBarrier2H; positivity
  · unfold amideBarrier2H
    have hpi4 : Real.sin (Real.pi / 2 / 2) ^ 2 = 1 / 2 := by
      have harg : Real.pi / 2 / 2 = Real.pi / 4 := by ring
      rw [harg, Real.sin_pi_div_four]
      rw [div_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
      norm_num
    rw [hpi4, Real.sin_pi_div_two]
    ring

/-- Living `CliffordCLR` water-network cavity surface tension `γ_chem` per unit exposed area. -/
def waterCavityTension (Λ_w a_w c_bulk c_surf K_bulk K_surf : ℝ) : ℝ :=
  Λ_w * (edgeClrPotential 6 c_surf K_surf - edgeClrPotential 6 c_bulk K_bulk) / a_w

/-- Strict monotonicity of the `r = 6` `CliffordCLR` potential in coordination alignment `c`
at any positive living coupling `K > 0`. -/
theorem edgeClrPotential_strict_antitone_c {c1 c2 K : ℝ} (hK : 0 < K) (hc : c1 < c2) :
    edgeClrPotential 6 c2 K < edgeClrPotential 6 c1 K := by
  unfold edgeClrPotential
  have hI0 : 1 < I0 K := by
    have hderiv : ∀ t : ℝ, HasDerivAt (fun x => Real.log (I0 x)) (R0 t) t :=
      fun t => Foundation.Bessel.hasDerivAt_log_I0 t
    have hmono : StrictMonoOn (fun x => Real.log (I0 x)) (Set.Ici (0 : ℝ)) := by
      refine strictMonoOn_of_deriv_pos (convex_Ici 0) ?_ ?_
      · exact fun t _ => (hderiv t).continuousAt.continuousWithinAt
      · intro t ht
        rw [interior_Ici] at ht
        rw [(hderiv t).deriv]
        exact div_pos (Foundation.Bessel.I1_pos t ht) (Foundation.Bessel.I0_pos t)
    have hlogpos : 0 < Real.log (I0 K) := by
      rw [← log_I0_zero]
      exact hmono Set.self_mem_Ici hK.le hK
    have hI0pos : 0 < I0 K := Foundation.Bessel.I0_pos K
    exact (Real.log_pos_iff hI0pos.le).mp hlogpos
  have hlog : 0 < Real.log (I0 K) := Real.log_pos hI0
  nlinarith

/-- Whenever bulk liquid water resides in a strictly stabilizing living equilibrium
`edgeClrPotential 6 c_bulk K_bulk < 0` and a hydrophobic cavity wall drops interfacial water
to subcritical equilibrium (`K_surf = 0`), the derived cavity surface tension `γ_chem` is
strictly positive. -/
theorem waterCavityTension_pos_of_subcritical_surface
    {Λ_w a_w c_bulk c_surf K_bulk : ℝ}
    (hΛ : 0 < Λ_w) (ha : 0 < a_w)
    (hbulk : edgeClrPotential 6 c_bulk K_bulk < 0) :
    0 < waterCavityTension Λ_w a_w c_bulk c_surf K_bulk 0 := by
  unfold waterCavityTension
  have hsurf : edgeClrPotential 6 c_surf 0 = 0 := by
    unfold edgeClrPotential
    rw [log_I0_zero]; ring
  rw [hsurf]
  have hnum : 0 < Λ_w * (0 - edgeClrPotential 6 c_bulk K_bulk) := by nlinarith
  exact div_pos hnum ha

/-- Exact continuous-time Lyapunov descent of the living water-interface `CliffordCLR`
potential along `dK_w/dt = η_w [c_w R_U1(K_w) - 2 K_w / 6]`. -/
theorem water_clr_continuous_lyapunov {Λ_w η_w c_w t : ℝ} (hΛ : 0 < Λ_w) (hη : 0 < η_w)
    (K : ℝ → ℝ) (hode : HasDerivAt K (alignedCliffordCLR_U1 η_w 6 c_w (K t)) t) :
    HasDerivAt (fun τ => Λ_w * edgeClrPotential 6 c_w (K τ))
      (-(Λ_w / η_w) * (alignedCliffordCLR_U1 η_w 6 c_w (K t)) ^ 2) t ∧
    -(Λ_w / η_w) * (alignedCliffordCLR_U1 η_w 6 c_w (K t)) ^ 2 ≤ 0 := by
  have hpot : HasDerivAt (edgeClrPotential 6 c_w)
      (-(alignedCliffordCLR_U1 η_w 6 c_w (K t)) / η_w) (K t) :=
    edgeClrPotential_hasDerivAt_K hη.ne' 6 c_w (K t)
  have hcomp := (hpot.comp t hode).const_mul Λ_w
  have heq :
      Λ_w * (-(alignedCliffordCLR_U1 η_w 6 c_w (K t)) / η_w *
        alignedCliffordCLR_U1 η_w 6 c_w (K t)) =
      -(Λ_w / η_w) * (alignedCliffordCLR_U1 η_w 6 c_w (K t)) ^ 2 := by
    field_simp [hη.ne']
  rw [heq] at hcomp
  refine ⟨hcomp, ?_⟩
  have hsq : 0 ≤ (Λ_w / η_w) * (alignedCliffordCLR_U1 η_w 6 c_w (K t)) ^ 2 := by positivity
  linarith

/-! ## Section 7: Unified Upstream Bridge (`LP095` Living Atoms + `LP096` Living Covalence) -/

/-- Unified Stage A upstream anchor combining:
(1) `LP095` living-dielectric atomic softening excess (`≥ 0`), and
(2) `LP096` two-center covalent supercriticality (`576/625 > 2/3` at `s = 3/4`) vs
    closed-shell 4-electron Pauli exclusion ceiling (`c_AB < 1/2` at all separations). -/
theorem stageA_upstream_atom_to_covalent_anchor
    {ι : Type*} [Fintype ι] {r uStar : ℝ} (hr : 4 < r) (hu : 0 < uStar)
    (w s : ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hs : ∀ i, 0 ≤ s i) :
    (0 ≤ frozenDielectricEnergy r uStar w s - livingEquilDielectricEnergy r uStar w s) ∧
    ((2 / 3 : ℝ) < twoCenterCoherence (3 / 4) (hlCoherence (3 / 4))) ∧
    (∀ {ov n_g n_u : ℝ}, 0 ≤ ov → ov < 1 → 0 ≤ n_g → n_g ≤ 2 → 0 ≤ n_u →
      twoCenterMeasuredCoherence ov n_g n_u 4 < 1 / 2) := by
  have h95 := (livingDielectricEnergy_softening_excess hr hu w s hw hs).2
  have h96 := two_center_covalency_all_R_guarantees
  exact ⟨h95, h96.2.2.2.2.2.2, h96.2.2.1⟩

#print axioms radialCharge_pos
#print axioms radialR2_pos
#print axioms radialR4_pos
#print axioms kirkwoodAlpha_pos
#print axioms radial_moment_cauchy_schwarz
#print axioms realSpaceOverlap_pos
#print axioms slaterKirkwoodC6_pos
#print axioms slaterKirkwoodC6_symm
#print axioms slaterKirkwoodC6_diag
#print axioms slaterKirkwoodC6_le_geom_mean
#print axioms ttDamp6_zero
#print axioms ttDamp6_hasDerivAt
#print axioms ttDamp6_strictMonoOn
#print axioms ttDamp6_pos
#print axioms ttDamp6_lt_one
#print axioms dampedDispersion_neg
#print axioms cpInteraction_cancels_linear_bsse
#print axioms hbondExchangeCycle_zero_point_invariant
#print axioms unbonded_burial_penalty_exceeds_single_hb
#print axioms projectCharges_sum
#print axioms amino_acid_comDipole_E3_invariant
#print axioms amino_acid_L_vs_D_chirality_bridge
#print axioms amideBarrier2H_properties
#print axioms edgeClrPotential_strict_antitone_c
#print axioms waterCavityTension_pos_of_subcritical_surface
#print axioms water_clr_continuous_lyapunov
#print axioms stageA_upstream_atom_to_covalent_anchor

end AminoAcidChemistry
